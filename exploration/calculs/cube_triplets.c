// cube_triplets.c : le cube de la musique des triplets (p, p + a, p + b), niveau par niveau (section « Le cube des triplets » du README).
//
// Suite de carte_paires.c. Pour un triplet, chaque membre m a son « presque Λ » de niveau Q, celui de l'étage 2 de
// crible_etages_triplets.c (les deux autres membres étant premiers) : w_Q(m) = S(H)/S(h) · L_Q(m), où h est l'écart des deux
// autres membres et L_Q(m) = Σ_{q ≤ Q} Π_{p | q} τ_p(m), avec τ_p = −1 si p divise m et 1/(p − ν_p) sinon (ν_p : nombre de classes
// occupées par le motif modulo p ; p est écarté s'il ne peut pas diviser m). On découpe L en tranches de conducteurs :
// D_0 = L_1 (qui vaut 1), D_k = L_{Q_k} − L_{Q_{k−1}} pour les seuils Q_0 = 1 < Q_1 < … Le produit Λ(n) Λ(n + a) Λ(n + b) se range
// alors dans un cube : une cellule par triple (tranche du premier membre, du deuxième, du troisième), plus un « reste » par membre.
// Le programme relève, sur une grille de points x, pour chaque motif (les indices 0, 1, 2 désignent les trois membres) :
//     F[k0][k1][k2] = Σ_{n ≤ x} C_k0(n) C_k1(n + a) C_k2(n + b)        (C : les tranches groupées, voir plus bas)
//     G_i[k][k']    = Σ_{n ≤ x} Λ(membre i) · D_k(membre j) · D_k'(membre j')     (j < j' : les deux autres membres)
//     H_i[k]        = Σ_{n ≤ x} D_k(membre i) · Λ(membre j) Λ(membre j')
//     V             = Σ_{n ≤ x} Λ(n) Λ(n + a) Λ(n + b)                  (les sommes portent sur tous les n impairs).
// F coûte cher (un produit par cellule et par entier) : on y groupe les tranches. Les deux premières restent seules (q = 1, puis
// ]Q_0, Q_1]), les suivantes vont deux par deux : C_0 = D_0, C_1 = D_1, C_2 = D_2 + D_3, C_3 = D_4 + D_5, … (avec les seuils de
// seuils_cube.txt : q = 1, q = 3, puis ]4, 16], ]16, 64], …). G, H et V gardent les tranches fines.
// Toutes les cellules s'en déduisent (cube.py) : avec trois tranches, F ; avec un reste, G moins des sommes de F ; et ainsi de
// suite. Les étages de la section « Jusqu'où, pour les triplets ? » se relisent sur le cube : l'étage 2 jusqu'à Q est la somme,
// sur les trois membres, des cellules où la tranche de ce membre est ≤ Q (les H) ; les G sont les trois « ombres » du cube.
//
// Compilation : gcc -O3 -march=native -fopenmp cube_triplets.c -o cube_triplets -lm
// Usage : ./cube_triplets 5e8 grille.bin seuils.txt motifs.txt sortie.bin [depuis=N0] [suite]
//   grille.bin : la grille de crible_motifs.c (entiers int64 croissants) ; seuils.txt : un nombre pair de seuils (au plus 24),
//   croissants, le premier valant 1 (fichier fourni : seuils_cube.txt, de 1 à 2²² par octaves) ; motifs.txt : une ligne
//   « 0 a b » par triplet (ce qui suit sur la ligne est ignoré : motifs_cube.txt porte aussi les trois facteurs S(H)/S(h)) ;
//   depuis=N0 : ne parcourt que les entiers à partir de N0 (un multiple de 131 072 fois le nombre de fils) : les cumuls partent
//   de zéro, ce qui ne change que des constantes, sans musique ; suite : reprend un calcul arrêté (fichier sortie.bin.etat).
// Sortie, pour chaque point de la grille (float64), pour chaque motif : F (Kc³ nombres, k0 puis k1 puis k2), G_0, G_1, G_2
// (K² chacun), H_0, H_1, H_2 (K chacun), V ; K est le nombre de seuils et Kc = K/2 + 1 celui des tranches groupées. Le fichier
// sortie.bin.txt rappelle cet ordre. Analyse : cube.py.
// Durée sur deux cœurs, 17 motifs, les 22 seuils de seuils_cube.txt : 9 minutes de 10⁶ à 5·10⁸. Mémoire : 0,7 Go. Le fichier
// de sortie fait 5,4 Go.
// Contrôles (cube.py) : toutes les sommes coïncident à 10⁻⁹ près avec un calcul direct (mode « brut ») ; l'étage 2 relu sur le
// cube coïncide avec celui de crible_etages_triplets.c (mode « croise ») ; un calcul repris en deux passes rend le même fichier.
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
#define CH 64                      // rangées par appel du noyau
#define PP (KC * KC * KC + 3 * KF * KF + 3 * KF + 8)                   // accumulateurs par motif : F, G (3), H (3), V
static const int SP[NSP] = {3, 5, 7, 11, 13, 17, 19, 23, 29};

typedef double v8 __attribute__((vector_size(64)));                    // huit nombres à la fois (le compilateur s'adapte au processeur)
static inline __attribute__((always_inline)) v8 LD(const double *p) { v8 v; memcpy(&v, p, 64); return v; }
static inline __attribute__((always_inline)) void ST(double *p, v8 v) { memcpy(p, &v, 64); }
static inline __attribute__((always_inline)) v8 BC(double x) { return (v8){x, x, x, x, x, x, x, x}; }

typedef struct { uint32_t c; uint32_t f[NF]; } Fac;
typedef struct { int h[3], type[3], t1, t2; } Motif;                    // type[k] : celui du membre k (les deux autres étant premiers)
typedef struct { int num[NSP], den[NSP]; } Type;                        // β_p = num/den pour les petits p (den = 0 : p écarté)
typedef struct { Fac *F; double *lam, *Df, *Dc, *acc, *snap, *Lv; uint32_t *div[2]; size_t nsnap, cap; } Etat;

static int K, KCN, KCR, NP, NT, NVP, NV;                                // KCN : tranches groupées ; KCR : arrondi à 4 ; NVP : nombres écrits par motif
static double B[KF + 1];
static uint32_t QMAX, *prem; static double *invp; static int nprem;
static uint32_t *off; static uint8_t *kmn; static uint64_t TOT;
static Motif mot[NPMAX]; static Type typ[NTMAX];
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
    for (int k0 = 0; k0 < KCN; k0++) for (int k1 = 0; k1 < KCN; k1++) for (int k2 = 0; k2 < KCN; k2++) s[n++] = a[(k0 * KC + k1) * KC + k2];
    const double *g = a + KC * KC * KC;
    for (int i = 0; i < 3; i++) for (int k = 0; k < K; k++) for (int l = 0; l < K; l++) s[n++] = g[i * KF * KF + k * KF + l];
    const double *h = g + 3 * KF * KF;
    for (int i = 0; i < 3; i++) for (int k = 0; k < K; k++) s[n++] = h[i * KF + k];
    s[n] = h[3 * KF];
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

// F[k0][k1][k2] += Σ_r a[r][k0] · b[r][k1] · c[r][k2] : quatre valeurs de k1 à la fois, chacune gardée dans deux registres
static inline __attribute__((always_inline)) void noyau(const double *restrict a, const double *restrict b, const double *restrict c, double *restrict F, int nr) {
    for (int k0 = 0; k0 < KCN; k0++) for (int k1 = 0; k1 < KCR; k1 += 4) {
        double *f = F + (k0 * KC + k1) * KC; const double *pa = a + k0, *pb = b + k1, *pc = c;
        v8 r00 = LD(f), r01 = LD(f + 8), r10 = LD(f + 16), r11 = LD(f + 24), r20 = LD(f + 32), r21 = LD(f + 40), r30 = LD(f + 48), r31 = LD(f + 56);
        for (int r = 0; r < nr; r++, pa += KC, pb += KC, pc += KC) {
            double x = pa[0]; v8 c0 = LD(pc), c1 = LD(pc + 8), t0 = BC(x * pb[0]), t1 = BC(x * pb[1]), t2 = BC(x * pb[2]), t3 = BC(x * pb[3]);
            r00 += t0 * c0; r01 += t0 * c1; r10 += t1 * c0; r11 += t1 * c1; r20 += t2 * c0; r21 += t2 * c1; r30 += t3 * c0; r31 += t3 * c1;
        }
        ST(f, r00); ST(f + 8, r01); ST(f + 16, r10); ST(f + 24, r11); ST(f + 32, r20); ST(f + 40, r21); ST(f + 48, r30); ST(f + 56, r31);
    }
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
                noyau(E->Dc + ((size_t)mo->type[0] * LR + r0) * KC, E->Dc + ((size_t)mo->type[1] * LR + s1) * KC, E->Dc + ((size_t)mo->type[2] * LR + s2) * KC, P, (int)(ce - c));
                double *restrict G = P + KC * KC * KC, *restrict H = G + 3 * KF * KF;
                const double *f0 = E->Df + ((size_t)mo->type[0] * LR + r0) * KF, *f1 = E->Df + ((size_t)mo->type[1] * LR + s1) * KF, *f2 = E->Df + ((size_t)mo->type[2] * LR + s2) * KF;
                for (size_t cc = c; cc < ce; cc++, f0 += KF, f1 += KF, f2 += KF) {
                    double l0 = E->lam[cc], l1 = E->lam[cc + mo->t1], l2 = E->lam[cc + mo->t2]; int nz = (l0 != 0.0) + (l1 != 0.0) + (l2 != 0.0);
                    if (!nz) continue;
                    if (l0 != 0.0) for (int k = 0; k < K; k++) { double x = l0 * f1[k]; double *restrict g = G + k * KF; for (int l = 0; l < KF; l++) g[l] += x * f2[l]; }
                    if (l1 != 0.0) for (int k = 0; k < K; k++) { double x = l1 * f0[k]; double *restrict g = G + KF * KF + k * KF; for (int l = 0; l < KF; l++) g[l] += x * f2[l]; }
                    if (l2 != 0.0) for (int k = 0; k < K; k++) { double x = l2 * f0[k]; double *restrict g = G + 2 * KF * KF + k * KF; for (int l = 0; l < KF; l++) g[l] += x * f1[l]; }
                    if (nz < 2) continue;
                    if (l1 != 0.0 && l2 != 0.0) { double x = l1 * l2; for (int k = 0; k < KF; k++) H[k] += x * f0[k]; }
                    if (l0 != 0.0 && l2 != 0.0) { double x = l0 * l2; for (int k = 0; k < KF; k++) H[KF + k] += x * f1[k]; }
                    if (l0 != 0.0 && l1 != 0.0) { double x = l0 * l1; for (int k = 0; k < KF; k++) H[2 * KF + k] += x * f2[k]; }
                    if (nz == 3) H[3 * KF] += l0 * l1 * l2;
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
    NVP = KCN * KCN * KCN + 3 * K * K + 3 * K + 1; NV = NP * NVP;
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
        E[t].F = malloc(MM * sizeof(Fac)); E[t].lam = malloc(MM * 8); E[t].acc = malloc(NA * 8); E[t].div[0] = malloc(CAP * 4); E[t].div[1] = malloc(CAP * 4);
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
    fprintf(stderr, "cube des triplets, de %.4g à %.4g, %zu points, %d motifs, %d types, %d seuils jusqu'à %u, %d tranches groupées, %d nombres par point, %d fils\n", (double)debut, (double)N, G - gdeb, NP, NT, K, QMAX, KCN, NV, T);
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
    fprintf(ft, "\nordre par motif : F(%d x %d x %d) G(3 x %d x %d) H(3 x %d) V\nsecondes %.0f\n", KCN, KCN, KCN, K, K, K, sec); fclose(ft);
    fprintf(stderr, "%zu points écrits en %.1f s\n", ecrits, sec - sec0);
    return ecrits == G - gdeb ? 0 : 5;
}
