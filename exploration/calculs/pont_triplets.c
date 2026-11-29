// pont_triplets.c : le coin du cube des triplets, et la somme de ses carrés (section « Le pont » du README).
//
// Même crible et mêmes tables que cube_triplets.c (dont ce programme est tiré : seuls les accumulateurs changent). Pour chaque
// seuil Q_k et chaque membre m d'un triplet (n, n + a, n + b), le reste est R_k(m) = Λ(m) − S(H)/S(h) · L_{Q_k}(m), h étant
// l'écart des deux autres membres : ce que les conducteurs q ≤ Q_k ne disent pas de m. Le programme relève, sur une grille de
// points x, pour chaque motif et chaque seuil :
//     C_k(x)  = Σ_{n ≤ x} R_k(n) R_k(n + a) R_k(n + b)                      le coin du cube (les trois conducteurs au-delà de Q_k)
//     C2_k(x) = Σ_{n ≤ x} [R_k(n) R_k(n + a) R_k(n + b)]²                   la somme des carrés de ses termes
//     CJ_k(x) = Σ_{n ≤ x} R_k(n) R_k(n + a) R_k(n + b) Λ(n) Λ(n + a) Λ(n + b)   le coin, lu sur les triplets de nombres premiers
//     Cg_k(x), C2g_k(x) : les deux premières sommes, restreintes aux n « admissibles »
// puis V(x) = Σ Λ(n) Λ(n + a) Λ(n + b) et V2(x) = Σ [Λ(n) Λ(n + a) Λ(n + b)]².
// Les sommes portent sur tous les n impairs, comme dans cube_triplets.c. Mais les poids d'un membre ignorent les petits nombres
// premiers p qui ne peuvent pas le diviser quand les deux autres membres sont premiers (ceux modulo lesquels il a la classe
// d'un autre membre). Si un tel p divise pourtant ce membre, le triplet ne peut pas être fait de trois nombres premiers, et le
// poids ne le sait pas : le reste y est grand, sans rapport avec la musique. Un n est dit admissible si cela n'arrive pour
// aucun membre (c'est l'analogue de « n premier à h » pour les paires). Le produit Λ Λ Λ est nul hors de ces n.
//
// Compilation : gcc -O3 -march=native -fopenmp pont_triplets.c -o pont_triplets -lm
// Usage : ./pont_triplets 5e8 grille.bin seuils.txt motifs.txt sortie.bin [depuis=N0] [suite]     (comme cube_triplets.c ; ici
//   les trois facteurs S(H)/S(h) qui suivent « 0 a b » sur chaque ligne de motifs_cube.txt sont lus : S(H)/S(a), S(H)/S(b),
//   S(H)/S(b − a), qui vont au troisième, au deuxième et au premier membre)
// Sortie, pour chaque point de la grille (float64) : pour chaque motif, C (K nombres), C2 (K), CJ (K), Cg (K), C2g (K), V, V2 ; K est le nombre
// de seuils. Le fichier sortie.bin.txt rappelle cet ordre. Analyse : pont.py (modes « brut3 », « croise3 », « triplets »).
// Durée sur deux cœurs, 17 motifs, 22 seuils : quelques minutes de 10⁶ à 5·10⁸.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <omp.h>

#define LSPAN 17
#define SPAN (1ull << LSPAN)       // entiers par segment
#define M (SPAN / 2)               // impairs par segment
#define AV 30                      // rangées d'avance : b ≤ 60
#define MM (M + AV + 2)
#define NF 11
#define KF 24                      // largeur d'une rangée de tranches fines : au plus 24 seuils
#define KC 16                      // largeur d'une rangée de tranches groupées : au plus 13
#define NPMAX 32                   // motifs
#define NTMAX 96                   // types
#define NSP 9                      // petits nombres premiers : ceux qui peuvent diviser une différence ≤ 60
#define CAP 4096
#define BL 128                     // rangées calculées d'un coup (elles restent dans le cache)
#define CH 64                      // rangées traitées d'un coup
#define PP (5 * KF + 8)            // accumulateurs par motif : C, C2, CJ, Cg, C2g (KF chacun), V, V2
static const int SP[NSP] = {3, 5, 7, 11, 13, 17, 19, 23, 29};

typedef double v8 __attribute__((vector_size(64)));                    // huit nombres à la fois (le compilateur s'adapte au processeur)
static inline __attribute__((always_inline)) v8 LD(const double *p) { v8 v; memcpy(&v, p, 64); return v; }
static inline __attribute__((always_inline)) void ST(double *p, v8 v) { memcpy(p, &v, 64); }
static inline __attribute__((always_inline)) v8 BC(double x) { return (v8){x, x, x, x, x, x, x, x}; }

typedef struct { uint32_t c; uint32_t f[NF]; } Fac;
typedef struct { int h[3], type[3], t1, t2; double cf[3]; } Motif;                    // type[k] : celui du membre k (les deux autres étant premiers)
typedef struct { int num[NSP], den[NSP]; } Type;                        // β_p = num/den pour les petits p (den = 0 : p écarté)
typedef struct { Fac *F; double *lam, *Df, *Dc, *acc, *snap, *Lv; uint32_t *div[2]; uint16_t *msk; size_t nsnap, cap; } Etat;

static int K, KCN, KCR, NP, NT, NVP, NV;                                // KCN : tranches groupées ; KCR : arrondi à 4 ; NVP : nombres écrits par motif
static double B[KF + 1];
static uint32_t QMAX, *prem; static double *invp; static int nprem;
static uint32_t *off; static uint8_t *kmn; static uint64_t TOT;
static Motif mot[NPMAX]; static Type typ[NTMAX]; static uint16_t ext[NTMAX];        // ext : les petits nombres premiers écartés pour un type
static double *W, *base;                                                // rangés [diviseur][seuil][type] : un diviseur = un bloc contigu
#define NA ((size_t)NP * PP)

static inline int rang(uint32_t p) { for (int s = 0; s < NSP; s++) if ((uint32_t)SP[s] == p) return s; return -1; }
static double beta(int t, uint32_t p) {
    int s = rang(p);
    if (s >= 0) return typ[t].den[s] ? (double)typ[t].num[s] / (double)typ[t].den[s] : 0.0;
    return 1.0 / (double)((int)p - 3);
}

static void tables(void) {
    uint32_t Q = QMAX, *ppf = calloc(Q + 1, 4);
    for (uint32_t i = 2; i <= Q; i++) if (!ppf[i]) for (uint32_t j = i; j <= Q; j += i) if (!ppf[j]) ppf[j] = i;
    off = malloc(4 * (size_t)(Q + 1)); kmn = malloc(Q + 1); memset(kmn, 255, Q + 1); TOT = 0;
    for (uint32_t d = 3; d <= Q; d += 2) {
        uint32_t t = d; int libre = 1;
        while (t > 1) { uint32_t p = ppf[t]; t /= p; if (t % p == 0) { libre = 0; break; } }
        if (!libre) continue;
        int k = 0; while (B[k] < d) k++;
        kmn[d] = (uint8_t)k; off[d] = (uint32_t)TOT; TOT += (uint64_t)(K - k);
    }
    W = calloc(TOT * NT + 8, 8); base = calloc((size_t)K * NT + 8, 8);
    if (!W || !base) { fprintf(stderr, "mémoire insuffisante pour les tables\n"); exit(4); }
    #pragma omp parallel for schedule(dynamic, 1)
    for (int ty = 0; ty < NT; ty++) {
        double *w1 = calloc(TOT, 8), b1[KF + 1] = {0};
        b1[0] = 1.0;
        for (uint32_t q = 3; q <= Q; q += 2) if (kmn[q] != 255) {              // q = d · e : le poids Π_{p | e} β_p va au diviseur d
            uint32_t ps[8], t = q; int np = 0; double al[8], g = 1.0;
            while (t > 1) { uint32_t p = ppf[t]; ps[np] = p; al[np] = beta(ty, p); g *= al[np]; np++; t /= p; }
            if (g == 0.0) continue;                                             // q contient un nombre premier écarté
            int kq = kmn[q];
            for (int s = 0; s < (1 << np); s++) {
                uint32_t d = 1; double ge = 1.0;
                for (int i = 0; i < np; i++) { if (s >> i & 1) d *= ps[i]; else ge *= al[i]; }
                if (d == 1) b1[kq] += ge; else w1[off[d] + (kq - kmn[d])] += ge;
            }
        }
        for (int k = 1; k < K; k++) b1[k] += b1[k - 1];
        for (int k = 0; k < K; k++) base[(size_t)k * NT + ty] = b1[k];
        for (uint32_t d = 3; d <= Q; d += 2) if (kmn[d] != 255) {              // cumul sur les seuils, puis facteur μ(d) Π (1 + β_p)
            uint32_t t = d; double mf = 1.0; int len = K - kmn[d];
            while (t > 1) { uint32_t p = ppf[t]; mf *= -(1.0 + beta(ty, p)); t /= p; }
            double *w = w1 + off[d];
            for (int j = 1; j < len; j++) w[j] += w[j - 1];
            for (int j = 0; j < len; j++) W[((size_t)off[d] + j) * NT + ty] = w[j] * mf;   // nul si d contient un nombre premier écarté
        }
        free(w1);
    }
    free(ppf);
    fprintf(stderr, "tables : %d types, %.0f Mo\n", NT, NT * (double)TOT * 8 / 1e6);
}

static inline double lambda(uint64_t m, const Fac *f) {
    if (f->c == 0) return m > 1 ? log((double)m) : 0.0;
    if (f->c > 1) return 0.0;
    uint64_t p = f->f[0], t = m; while (t % p == 0) t /= p;
    return t == 1 ? log((double)p) : 0.0;
}

// les nombres écrits pour un motif, à partir de ses accumulateurs
static inline void extrait(const double *a, double *restrict s) {
    int n = 0;
    for (int j = 0; j < 5; j++) for (int k = 0; k < K; k++) s[n++] = a[j * KF + k];
    s[n++] = a[5 * KF]; s[n] = a[5 * KF + 1];
}

static void copie(Etat *E) {
    if (E->nsnap == E->cap) { E->cap = E->cap ? 2 * E->cap : 16; E->snap = realloc(E->snap, E->cap * NV * 8); if (!E->snap) { fprintf(stderr, "mémoire\n"); exit(4); } }
    double *s = E->snap + E->nsnap * NV;
    for (int p = 0; p < NP; p++) extrait(E->acc + (size_t)p * PP, s + p * NVP);
    E->nsnap++;
}

// les diviseurs impairs sans facteur carré de l'entier, jusqu'à QMAX (leurs coefficients sont appelés d'avance dans le cache)
static inline int diviseurs(const Fac *f, uint32_t *restrict dv) {
    int n = 1; dv[0] = 1;
    for (uint32_t a = 0; a < f->c; a++) {
        uint64_t p = f->f[a]; if (p > QMAX) break;
        int cur = n;
        for (int b = 0; b < cur; b++) {
            uint64_t v = (uint64_t)dv[b] * p;
            if (v <= QMAX) { if (n == CAP) { fprintf(stderr, "trop de diviseurs\n"); exit(6); } dv[n++] = (uint32_t)v; __builtin_prefetch(W + (size_t)off[v] * NT); }
        }
    }
    return n;
}

static void segment(uint64_t lo, Etat *E, const int64_t *X, size_t g0, size_t g1) {
    Fac *F = E->F;
    for (size_t i = 0; i < MM; i++) F[i].c = 0;
    uint64_t dernier = lo + 1 + 2 * (MM - 1); double xlo = (double)lo;
    for (int j = 0; j < nprem; j++) {
        uint64_t p = prem[j]; if (p > dernier) break;
        uint64_t q = (uint64_t)(xlo * invp[j]); int64_t r = (int64_t)lo - (int64_t)(q * p);
        if (r < 0) r += (int64_t)p; else if (r >= (int64_t)p) r -= (int64_t)p;
        uint64_t m0 = lo + (r ? p - (uint64_t)r : 0); if (!(m0 & 1)) m0 += p;
        for (uint64_t i = (m0 - lo - 1) / 2; i < MM; i += p) if (F[i].c < NF) F[i].f[F[i].c++] = (uint32_t)p;
    }
    const size_t LR = BL + AV + 1;                                       // rangées gardées par type : le bloc et son avance
    double *restrict Lv = E->Lv, *acc = E->acc; memset(acc, 0, NA * 8);
    size_t gj = g0, fait = 0; E->nsnap = 0;
    uint32_t *dc = E->div[0], *dn = E->div[1]; int nn = diviseurs(&F[0], dn);
    for (size_t c0 = 0; c0 < M; c0 += BL) {
        size_t c1 = c0 + BL < M ? c0 + BL : M, fin = c1 + AV + 1;
        if (c0) for (int t = 0; t < NT; t++) {
            memmove(E->Df + (size_t)t * LR * KF, E->Df + ((size_t)t * LR + BL) * KF, (AV + 1) * KF * 8);
            memmove(E->Dc + (size_t)t * LR * KC, E->Dc + ((size_t)t * LR + BL) * KC, (AV + 1) * KC * 8);
        }
        for (size_t i = fait; i < fin; i++) {                            // les tranches de l'impair de rang i, pour chaque type de membre
            const Fac *f = &F[i]; E->lam[i] = lambda(lo + 1 + 2 * i, f);
            { uint16_t sm = 0; for (uint32_t a = 0; a < f->c && f->f[a] <= 29; a++) { int s = rang(f->f[a]); if (s >= 0) sm |= (uint16_t)(1u << s); } E->msk[i] = sm; }
            uint32_t *tmp = dc; dc = dn; dn = tmp; int n = nn; if (i + 1 < MM) nn = diviseurs(&F[i + 1], dn);
            memcpy(Lv, base, (size_t)K * NT * 8);
            for (int q = 1; q < n; q++) {
                uint32_t dd = dc[q]; int k0 = kmn[dd], len = (K - k0) * NT; const double *restrict w = W + (size_t)off[dd] * NT; double *restrict dst = Lv + k0 * NT;
                for (int j = 0; j < len; j++) dst[j] += w[j];
            }
            for (int t = 0; t < NT; t++) {
                double *restrict d = E->Df + ((size_t)t * LR + (i - c0)) * KF, *restrict g = E->Dc + ((size_t)t * LR + (i - c0)) * KC;
                d[0] = Lv[t]; for (int k = 1; k < K; k++) d[k] = Lv[k * NT + t] - Lv[(k - 1) * NT + t];
                for (int k = K; k < KF; k++) d[k] = 0.0;
                g[0] = d[0]; g[1] = d[1]; for (int j = 2; j < KCN; j++) g[j] = d[2 * j - 2] + d[2 * j - 1];
                for (int j = KCN; j < KC; j++) g[j] = 0.0;
            }
        }
        fait = fin;
        for (size_t c = c0;;) {
            while (gj < g1 && (size_t)(((uint64_t)X[gj] - lo + 1) / 2) <= c) { copie(E); gj++; }      // tous les impairs ≤ X[gj] sont passés
            if (c >= c1) break;
            size_t ce = c1; if (gj < g1) { size_t cb = (size_t)(((uint64_t)X[gj] - lo + 1) / 2); if (cb < ce) ce = cb; }
            if (ce > c + CH) ce = c + CH;
            for (int p = 0; p < NP; p++) {
                const Motif *mo = &mot[p]; size_t r0 = c - c0, s1 = r0 + (size_t)mo->t1, s2 = r0 + (size_t)mo->t2; double *P = acc + (size_t)p * PP;
                const double *f0 = E->Df + ((size_t)mo->type[0] * LR + r0) * KF, *f1 = E->Df + ((size_t)mo->type[1] * LR + s1) * KF, *f2 = E->Df + ((size_t)mo->type[2] * LR + s2) * KF;
                const double w0 = mo->cf[0], w1 = mo->cf[1], w2 = mo->cf[2];
                for (size_t cc = c; cc < ce; cc++, f0 += KF, f1 += KF, f2 += KF) {
                    double l0 = E->lam[cc], l1 = E->lam[cc + mo->t1], l2 = E->lam[cc + mo->t2], ra = l0, rb = l1, rc = l2, lll = l0 * l1 * l2;
                    const double bon = ((E->msk[cc] & ext[mo->type[0]]) | (E->msk[cc + mo->t1] & ext[mo->type[1]]) | (E->msk[cc + mo->t2] & ext[mo->type[2]])) ? 0.0 : 1.0;
                    for (int k = 0; k < K; k++) {
                        ra -= w0 * f0[k]; rb -= w1 * f1[k]; rc -= w2 * f2[k];
                        double v = ra * rb * rc; P[k] += v; P[KF + k] += v * v; P[2 * KF + k] += v * lll; P[3 * KF + k] += bon * v; P[4 * KF + k] += bon * v * v;
                    }
                    P[5 * KF] += lll; P[5 * KF + 1] += lll * lll;
                }
            }
            c = ce;
        }
    }
    while (gj < g1) { copie(E); gj++; }
}

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage : %s N grille.bin seuils.txt motifs.txt sortie.bin [depuis=N0] [suite]\n", argv[0]); return 1; }
    uint64_t N = (uint64_t)strtod(argv[1], NULL); double t0 = omp_get_wtime(); int SUITE = 0; uint64_t depuis = 0;
    for (int a = 6; a < argc; a++) {
        if (!strcmp(argv[a], "suite")) SUITE = 1;
        else if (!strncmp(argv[a], "depuis=", 7)) depuis = (uint64_t)strtod(argv[a] + 7, NULL);
        else { fprintf(stderr, "argument inconnu : %s\n", argv[a]); return 1; }
    }
    FILE *fg = fopen(argv[2], "rb"); if (!fg) { perror(argv[2]); return 2; }
    fseek(fg, 0, SEEK_END); size_t G = ftell(fg) / 8; fseek(fg, 0, SEEK_SET);
    int64_t *X = malloc(8 * G); if (fread(X, 8, G, fg) != G) return 2; fclose(fg);
    while (G > 0 && (uint64_t)X[G - 1] > N) G--;
    FILE *fs = fopen(argv[3], "r"); if (!fs) { perror(argv[3]); return 2; }
    K = 0; double v; while (K < KF && fscanf(fs, "%lf", &v) == 1) B[K++] = floor(v); fclose(fs);
    if (K < 2 || K % 2 || B[0] != 1.0) { fprintf(stderr, "il faut un nombre pair de seuils, le premier valant 1\n"); return 3; }
    for (int k = 1; k < K; k++) if (B[k] <= B[k - 1]) { fprintf(stderr, "seuils non croissants\n"); return 3; }
    KCN = K / 2 + 1; KCR = (KCN + 3) / 4 * 4; QMAX = (uint32_t)B[K - 1]; if (QMAX < 3) QMAX = 3;
    B[K] = B[K - 1];
    // les motifs, et le type de chaque membre (celui de l'étage 2 : les deux autres membres sont premiers)
    FILE *fm = fopen(argv[4], "r"); if (!fm) { perror(argv[4]); return 2; }
    char ligne[512]; NP = 0; NT = 0;
    while (fgets(ligne, sizeof ligne, fm) && NP < NPMAX) {
        double x[8]; int k = 0; char *s = ligne, *e;
        while (k < 8) { double w = strtod(s, &e); if (e == s) break; x[k++] = w; s = e; }
        if (k < 3) continue;
        int h[3] = {(int)x[0], (int)x[1], (int)x[2]};
        if (h[0] != 0 || h[1] <= 0 || h[2] <= h[1] || h[2] > 2 * AV || h[1] % 2 || h[2] % 2) { fprintf(stderr, "motif refusé : %s", ligne); return 3; }
        Motif *mo = &mot[NP]; for (int i = 0; i < 3; i++) mo->h[i] = h[i];
        mo->t1 = h[1] / 2; mo->t2 = h[2] / 2;
        if (k < 6) { fprintf(stderr, "il manque les trois facteurs S(H)/S(h) : %s", ligne); return 3; }
        mo->cf[0] = x[5]; mo->cf[1] = x[4]; mo->cf[2] = x[3];
        for (int kk = 0; kk < 3; kk++) {
            Type ty; memset(&ty, 0, sizeof ty); int i = (kk + 1) % 3, j = (kk + 2) % 3;
            for (int s2 = 0; s2 < NSP; s2++) {
                int p = SP[s2], r[3] = {h[0] % p, h[1] % p, h[2] % p}, nu = 1 + (r[1] != r[0]) + (r[2] != r[0] && r[2] != r[1]);
                if (nu == p) { fprintf(stderr, "motif non admissible : %s", ligne); return 3; }
                if (r[kk] != r[i] && r[kk] != r[j]) { ty.num[s2] = 1; ty.den[s2] = p - nu; }       // sinon p ne peut pas diviser ce membre : écarté
            }
            int t = 0; while (t < NT && (memcmp(typ[t].num, ty.num, sizeof ty.num) || memcmp(typ[t].den, ty.den, sizeof ty.den))) t++;
            if (t == NT) { if (NT == NTMAX) { fprintf(stderr, "trop de types\n"); return 3; } typ[NT++] = ty; }
            mo->type[kk] = t;
        }
        NP++;
    }
    fclose(fm);
    if (NP == 0) { fprintf(stderr, "aucun triplet (lignes « 0 a b ») dans %s\n", argv[4]); return 3; }
    NVP = 5 * K + 2; NV = NP * NVP;
    for (int t = 0; t < NT; t++) { ext[t] = 0; for (int s2 = 0; s2 < NSP; s2++) if (typ[t].den[s2] == 0) ext[t] |= (uint16_t)(1u << s2); }
    tables();
    uint64_t pmax = (uint64_t)sqrt((double)(N + 4 * SPAN)) + 2; if (pmax < QMAX) pmax = QMAX;
    uint8_t *cr = calloc(pmax + 1, 1); nprem = 0;
    for (uint64_t i = 2; i * i <= pmax; i++) if (!cr[i]) for (uint64_t j = i * i; j <= pmax; j += i) cr[j] = 1;
    for (uint64_t i = 3; i <= pmax; i += 2) if (!cr[i]) nprem++;
    prem = malloc(4 * (size_t)nprem); invp = malloc(8 * (size_t)nprem); nprem = 0;
    for (uint64_t i = 3; i <= pmax; i += 2) if (!cr[i]) { prem[nprem] = (uint32_t)i; invp[nprem++] = 1.0 / (double)i; }
    free(cr);
    int T = omp_get_max_threads(); if (T > 64) { T = 64; omp_set_num_threads(T); }
    Etat *E = calloc(T, sizeof(Etat));
    for (int t = 0; t < T; t++) {
        E[t].F = malloc(MM * sizeof(Fac)); E[t].lam = malloc(MM * 8); E[t].msk = malloc(MM * 2); E[t].acc = malloc(NA * 8); E[t].div[0] = malloc(CAP * 4); E[t].div[1] = malloc(CAP * 4);
        E[t].Lv = malloc(((size_t)K * NT + 8) * 8); E[t].Df = malloc((size_t)NT * (BL + AV + 1) * KF * 8); E[t].Dc = malloc((size_t)NT * (BL + AV + 1) * KC * 8);
        if (!E[t].F || !E[t].acc || !E[t].Df || !E[t].Dc) { fprintf(stderr, "mémoire\n"); return 4; }
    }
    double *cum = calloc(NA, 8), *lg = malloc((size_t)NV * 8), *sc = malloc((size_t)NV * 8); size_t ecrits = 0; double suivant = 0.1, sec0 = 0.0;
    char etat[4096]; snprintf(etat, sizeof etat, "%s.etat", argv[5]);
    uint64_t debut = depuis, premier = 0, deja = 0, bloc = (uint64_t)T * SPAN;
    if (SUITE) {
        FILE *fe = fopen(etat, "rb"); uint64_t e[3];
        if (!fe || fread(e, 8, 3, fe) != 3 || fread(&sec0, 8, 1, fe) != 1 || fread(cum, 8, NA, fe) != NA) { fprintf(stderr, "état illisible : %s\n", etat); return 2; }
        fclose(fe); debut = e[0]; premier = e[1]; deja = e[2];
    }
    if (debut % bloc) { fprintf(stderr, "le début (%llu) doit être un multiple de %llu\n", (unsigned long long)debut, (unsigned long long)bloc); return 3; }
    size_t gdeb = 0; while (gdeb < G && (uint64_t)X[gdeb] < debut) gdeb++;
    if (!SUITE) premier = gdeb;
    else if (gdeb != premier + deja) { fprintf(stderr, "reprise incohérente : des points de la grille seraient perdus\n"); return 3; }
    FILE *fo = fopen(argv[5], SUITE ? "ab" : "wb"); if (!fo) { perror(argv[5]); return 2; }
    fprintf(stderr, "le coin du cube et ses carrés, de %.4g à %.4g, %zu points, %d motifs, %d types, %d seuils jusqu'à %u, %d tranches groupées, %d nombres par point, %d fils\n", (double)debut, (double)N, G - gdeb, NP, NT, K, QMAX, KCN, NV, T);
    uint64_t lo0 = debut;
    for (; lo0 <= N; lo0 += T * SPAN) {
        size_t g0[65], g1[65];
        for (int t = 0; t < T; t++) {
            uint64_t lo = lo0 + t * SPAN; size_t a = 0, b = G;
            while (a < b) { size_t mid = (a + b) / 2; if ((uint64_t)X[mid] < lo) a = mid + 1; else b = mid; }
            g0[t] = a; b = G; while (a < b) { size_t mid = (a + b) / 2; if ((uint64_t)X[mid] < lo + SPAN) a = mid + 1; else b = mid; }
            g1[t] = a;
        }
        #pragma omp parallel for schedule(static, 1)
        for (int t = 0; t < T; t++) segment(lo0 + t * SPAN, &E[t], X, g0[t], g1[t]);
        for (int t = 0; t < T; t++) {
            if (E[t].nsnap) for (int p = 0; p < NP; p++) extrait(cum + (size_t)p * PP, sc + p * NVP);
            for (size_t s = 0; s < E[t].nsnap; s++) {
                const double *sn = E[t].snap + s * NV;
                for (int i = 0; i < NV; i++) lg[i] = sc[i] + sn[i];
                if (fwrite(lg, 8, NV, fo) != (size_t)NV) { perror("écriture"); return 2; }
                ecrits++;
            }
            for (size_t i = 0; i < NA; i++) cum[i] += E[t].acc[i];
        }
        if ((double)(lo0 + T * SPAN - debut) >= suivant * (double)(N - debut)) { fprintf(stderr, "  %3.0f %%  %.0f s\n", 100 * suivant, omp_get_wtime() - t0); suivant += 0.1; }
    }
    fclose(fo);
    double sec = sec0 + omp_get_wtime() - t0;
    FILE *fe = fopen(etat, "wb"); uint64_t e[3] = {lo0, premier, deja + ecrits};
    if (!fe || fwrite(e, 8, 3, fe) != 3 || fwrite(&sec, 8, 1, fe) != 1 || fwrite(cum, 8, NA, fe) != NA) { perror(etat); return 2; }
    fclose(fe);
    char nom[4096]; snprintf(nom, sizeof nom, "%s.txt", argv[5]); FILE *ft = fopen(nom, "w");
    fprintf(ft, "N %.0f\npremier_point %llu\npoints %llu\nnombres_par_point %d\nseuils", (double)N, (unsigned long long)premier, (unsigned long long)(deja + ecrits), NV);
    for (int k = 0; k < K; k++) fprintf(ft, " %.0f", B[k]);
    fprintf(ft, "\ngroupes %.0f %.0f", B[0], B[1]); for (int j = 2; j < KCN; j++) fprintf(ft, " %.0f", B[2 * j - 1]);
    fprintf(ft, "\nmotifs"); for (int p = 0; p < NP; p++) fprintf(ft, " %d,%d,%d", mot[p].h[0], mot[p].h[1], mot[p].h[2]);
    fprintf(ft, "\nordre par motif : C(%d) C2(%d) CJ(%d) Cg(%d) C2g(%d) V V2\nsecondes %.0f\n", K, K, K, K, K, sec); fclose(ft);
    fprintf(stderr, "%zu points écrits en %.1f s\n", ecrits, sec - sec0);
    return ecrits == G - gdeb ? 0 : 5;
}
