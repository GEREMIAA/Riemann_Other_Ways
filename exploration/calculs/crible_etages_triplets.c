// crible_etages_triplets.c : les étages de la musique des triplets (p, p + a, p + b), avec tous les conducteurs jusqu'à un
// million (section « Jusqu'où, pour les triplets ? » du README). Suite de crible_conducteurs_triplets.c, qui calcule le
// premier étage (la règle : un membre premier, les deux autres remplacés par une « presque paire »).
//
// Le principe est le même à tous les étages : on garde certains membres tels quels (Λ), et on remplace les autres par leur
// densité « vue jusqu'au niveau Q », sachant que les premiers sont premiers. Pour chaque nombre premier p, on connaît la
// chance c_p que p divise l'un des membres remplacés ; le poids vaut −1 si c'est le cas, c_p/(1 − c_p) sinon (moyenne nulle),
// et l'on additionne les produits de ces poids sur tous les conducteurs q ≤ Q sans facteur carré.
//
// ÉTAGE 2 (mode par défaut) : deux membres premiers, le troisième, m, remplacé. Si la paire gardée occupe ν' classes modulo p
// (1 ou 2) et le motif entier ν, alors c_p = 1/(p − ν') si ν = ν' + 1, et 0 sinon (p ne peut pas diviser m) ; d'où
//     τ_p(m) = −1 si p divise m,   β_p = 1/(p − ν) sinon ;      L_Q(m) = Σ_{q ≤ Q} Π_{p | q} τ_p(m) ;
//     X2_H,Q(x) = Σ_{n ≤ x} Σ_{i<j} Λ(n + h_i) Λ(n + h_j) · S(H)/S(h_j − h_i) · L_Q(n + h_k).
// Les facteurs S(H)/S(h) sont lus dans le fichier des motifs (trois par motif). Pour Q = 1, L = 1 : c'est l'étage des paires
// simple, où le troisième membre est remplacé par sa moyenne. Quand Q grandit, S(H)/S(h) · L_Q(m) tend vers Λ(m), à un
// facteur (p − ν)/(p − ν + 1) près.
//
// ÉTAGE 0 (dernier argument « 0 ») : aucun membre premier. c_p = ν/p, d'où τ_p = −1 si p divise l'un des trois membres,
// γ_p = ν/(p − ν) sinon ;   X0_H,Q(x) = Σ_{n ≤ x, n impair} L_Q(n)   (2 S(H) · X0 imite le compte des triplets, sans un seul
// nombre premier ; le facteur 2 est celui du nombre premier 2, puisqu'on ne garde que les n impairs).
// Ce mode est lent : il traite tous les entiers impairs, et multiplie entre eux les diviseurs des trois membres.
//
// Méthode, comme dans crible_conducteurs_triplets.c : si D est l'ensemble des nombres premiers qui divisent les membres remplacés,
//     L_Q = Σ_d μ(d) Π_{p | d} (1 + β_p) · Σ_{e ≤ Q/d, e premier à d} Π_{p | e} β_p,
// d parcourant les produits de nombres premiers distincts de D ; la somme intérieure est lue dans une table, une par « type »
// (les β_p des petits nombres premiers ; β_p = 1/(p − 3) ou 3/(p − 3) pour tous les autres).
//
// Compilation : gcc -O3 -march=native -fopenmp crible_etages_triplets.c -o crible_etages_triplets -lm
// Usage : ./crible_etages_triplets 1e9 grille.bin seuils.txt motifs_poids.txt sortie.bin [0]
//   motifs_poids.txt : une ligne « 0 a b wA wB wC » par triplet, où wA = S(H)/S(a), wB = S(H)/S(b), wC = S(H)/S(b − a)
//   (écrit par « python3 jusquou_triplets.py poids »). Les poids ne servent pas à l'étage 0.
// Sortie, pour chaque point de la grille (float64), P motifs et K seuils :
//   étage 2 : X2 (P × K) ; U (3 par motif : Σ Λ Λ des paires (0,a), (0,b), (a,b)) ; V (P : Σ Λ Λ Λ) ; ψ.
//   étage 0 : X0 (P × K).
// Le fichier sortie.bin.txt rappelle cet ordre. Analyse : jusquou_triplets.py (modes « brut2 », « brut0 », « etages »).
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
#define KMAXS 64
#define NPMAX 64                   // motifs
#define NTMAX 200                  // types
#define NSP 9                      // petits nombres premiers : ceux qui peuvent diviser une différence ≤ 60
static const int SP[NSP] = {3, 5, 7, 11, 13, 17, 19, 23, 29};

typedef struct { uint32_t c; uint32_t f[NF]; } Fac;
typedef struct { int h[3], type[3]; double w[3]; } Motif;               // type[k], w[k] : quand le membre k est le membre remplacé
typedef struct { int num[NSP], den[NSP]; uint16_t exclus; double *W, *base; } Type;     // β_p = num/den pour les petits p (0 : exclu)
typedef struct { Fac *F; double *lam, *acc, *snap; uint32_t *pm; size_t nsnap, cap; } Etat;

static int K, KP, NP, NT, ETAGE, NV, NUM;                               // NUM : numérateur générique de β_p (1 à l'étage 2, 3 à l'étage 0)
static double B[KMAXS];
static uint32_t QMAX, *prem; static double *invp; static int nprem;
static uint32_t *off; static uint8_t *kmn;       // par diviseur d : sa place dans les tables, et le premier seuil ≥ d
static uint64_t TOT; static size_t NA;
static Motif mot[NPMAX]; static Type typ[NTMAX];

static inline int rang(uint32_t p) { for (int s = 0; s < NSP; s++) if ((uint32_t)SP[s] == p) return s; return -1; }

static double beta(const Type *t, uint32_t p) {
    int s = rang(p);
    if (s >= 0) return t->den[s] ? (double)t->num[s] / (double)t->den[s] : 0.0;
    return (double)NUM / (double)((int)p - 3);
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
    #pragma omp parallel for schedule(dynamic, 1)
    for (int ty = 0; ty < NT; ty++) {
        Type *T = &typ[ty]; T->W = calloc(TOT, 8); T->base = calloc(KP, 8);
        if (!T->W || !T->base) { fprintf(stderr, "mémoire insuffisante pour les tables\n"); exit(4); }
        T->base[0] = 1.0;                                                                 // q = 1
        for (uint32_t q = 3; q <= Q; q += 2) if (kmn[q] != 255) {
            uint32_t ps[8], t = q; int np = 0; double al[8], g = 1.0;
            while (t > 1) { uint32_t p = ppf[t]; ps[np] = p; al[np] = beta(T, p); g *= al[np]; np++; t /= p; }
            if (g == 0.0) continue;                                                       // q contient un nombre premier exclu
            int kq = kmn[q];
            for (int s = 0; s < (1 << np); s++) {
                uint32_t d = 1; double ge = 1.0;
                for (int i = 0; i < np; i++) { if (s >> i & 1) d *= ps[i]; else ge *= al[i]; }
                if (d == 1) T->base[kq] += ge; else T->W[off[d] + (kq - kmn[d])] += ge;
            }
        }
        for (int k = 1; k < KP; k++) T->base[k] += T->base[k - 1];
        for (uint32_t d = 3; d <= Q; d += 2) if (kmn[d] != 255) {
            uint32_t t = d; double mf = 1.0; int len = K - kmn[d];
            while (t > 1) { uint32_t p = ppf[t]; mf *= -(1.0 + beta(T, p)); t /= p; }      // μ(d) Π (1 + β_p)
            double *w = T->W + off[d];
            for (int j = 1; j < len; j++) w[j] += w[j - 1];
            for (int j = 0; j < len; j++) w[j] *= mf;
        }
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

static void copie(Etat *E) {
    if (E->nsnap == E->cap) { E->cap = E->cap ? 2 * E->cap : 64; E->snap = realloc(E->snap, E->cap * NV * 8); if (!E->snap) { fprintf(stderr, "mémoire\n"); exit(4); } }
    double *s = E->snap + E->nsnap * NV;
    for (int p = 0; p < NP; p++) memcpy(s + p * K, E->acc + p * KP, K * 8);
    if (NV > NP * K) memcpy(s + NP * K, E->acc + NP * KP, (NV - NP * K) * 8);
    E->nsnap++;
}

// les diviseurs sans facteur carré (≤ QMAX, sans nombre premier exclu ni interdit) de l'impair d'indice idx ; rend leur nombre
static inline int diviseurs(const Etat *E, const Type *T, size_t idx, uint16_t interdits, uint32_t *restrict dv) {
    const Fac *f = &E->F[idx]; int n = 1; dv[0] = 1; uint16_t non = (uint16_t)(T->exclus | interdits);
    for (uint32_t a = 0; a < f->c; a++) {
        uint64_t p = f->f[a]; if (p > QMAX) break;
        if (p <= 29) { int s = rang((uint32_t)p); if (s >= 0 && (non >> s & 1)) continue; }
        int cur = n;
        for (int b = 0; b < cur; b++) { uint64_t v = (uint64_t)dv[b] * p; if (v <= QMAX) dv[n++] = (uint32_t)v; }
    }
    return n;
}

static inline void ajoute(const Type *T, uint32_t d, double *restrict Lv) {
    int k0 = kmn[d]; const double *restrict w = T->W + off[d]; double *restrict dst = Lv + k0;
    for (int k = 0; k < K - k0; k++) dst[k] += w[k];
}

static inline uint16_t petits(const Etat *E, size_t idx) {              // masque des petits nombres premiers qui divisent l'impair d'indice idx
    const Fac *f = &E->F[idx]; uint16_t m = 0;
    for (uint32_t a = 0; a < f->c && f->f[a] <= 29; a++) { int s = rang(f->f[a]); if (s >= 0) m |= (uint16_t)(1u << s); }
    return m;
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
    for (size_t i = 0; i < MM; i++) E->lam[i] = lambda(lo + 1 + 2 * i, &F[i]);
    uint32_t bits = 0;                                                  // bit t de pm[c] : l'impair d'indice c + t est une puissance de nombre premier
    for (size_t i = MM; i-- > 0; ) { bits = (bits << 1) | (E->lam[i] != 0.0); E->pm[i] = bits; }
    double *acc = E->acc, Lv[KMAXS]; uint32_t da[2048], db[2048], dc[2048];
    memset(acc, 0, NA * 8);
    double *accU = acc + NP * KP, *accV = accU + 3 * NP, *psi = accV + NP;
    size_t gj = g0; E->nsnap = 0;
    for (size_t c = 0; c < M; c++) {
        uint64_t n = lo + 1 + 2 * c;
        while (gj < g1 && (uint64_t)X[gj] < n) { copie(E); gj++; }
        if (ETAGE == 2) {
            uint32_t pmc = E->pm[c]; *psi += E->lam[c];
            if (__builtin_popcount(pmc) < 2) continue;
            for (int p = 0; p < NP; p++) {
                const Motif *mo = &mot[p]; int t1 = mo->h[1] / 2, t2 = mo->h[2] / 2, b0 = pmc & 1, b1 = pmc >> t1 & 1, b2 = pmc >> t2 & 1;
                if (b0 + b1 + b2 < 2) continue;
                size_t id[3] = {c, c + t1, c + t2}; double l[3] = {E->lam[id[0]], E->lam[id[1]], E->lam[id[2]]};
                double *restrict sX = acc + p * KP;
                for (int k = 0; k < 3; k++) {                               // k : le membre remplacé ; i, j : la paire gardée
                    int i = (k + 1) % 3, j = (k + 2) % 3; double ll = l[i] * l[j];
                    if (ll == 0.0) continue;
                    accU[3 * p + (2 - k)] += ll;                            // ordre des paires : (0,a), (0,b), (a,b)
                    const Type *T = &typ[mo->type[k]]; int nd = diviseurs(E, T, id[k], 0, da);
                    memcpy(Lv, T->base, KP * 8);
                    for (int q = 1; q < nd; q++) ajoute(T, da[q], Lv);
                    double w = ll * mo->w[k];
                    for (int q = 0; q < KP; q++) sX[q] += w * Lv[q];
                }
                if (b0 + b1 + b2 == 3) accV[p] += l[0] * l[1] * l[2];
            }
        } else {                                                            // étage 0 : tous les entiers, les trois membres à la fois
            for (int p = 0; p < NP; p++) {
                const Motif *mo = &mot[p]; size_t id[3] = {c, c + mo->h[1] / 2, c + mo->h[2] / 2}; const Type *T = &typ[mo->type[0]];
                uint16_t s0 = petits(E, id[0]), s1 = petits(E, id[1]);
                int na = diviseurs(E, T, id[0], 0, da), nb = diviseurs(E, T, id[1], s0, db), nc = diviseurs(E, T, id[2], (uint16_t)(s0 | s1), dc);
                memcpy(Lv, T->base, KP * 8);
                for (int a = 0; a < na; a++) for (int b = 0; b < nb; b++) {
                    uint64_t u = (uint64_t)da[a] * db[b]; if (u > QMAX) continue;
                    for (int q = (a == 0 && b == 0); q < nc; q++) { uint64_t d = u * dc[q]; if (d <= QMAX) ajoute(T, (uint32_t)d, Lv); }
                }
                double *restrict sX = acc + p * KP;
                for (int q = 0; q < KP; q++) sX[q] += Lv[q];
            }
        }
    }
    while (gj < g1) { copie(E); gj++; }
}

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage : %s N grille.bin seuils.txt motifs_poids.txt sortie.bin [0]\n", argv[0]); return 1; }
    uint64_t N = (uint64_t)strtod(argv[1], NULL); double t0 = omp_get_wtime();
    ETAGE = (argc > 6 && argv[6][0] == '0') ? 0 : 2; NUM = ETAGE == 2 ? 1 : 3;
    FILE *fg = fopen(argv[2], "rb"); if (!fg) { perror(argv[2]); return 2; }
    fseek(fg, 0, SEEK_END); size_t G = ftell(fg) / 8; fseek(fg, 0, SEEK_SET);
    int64_t *X = malloc(8 * G); if (fread(X, 8, G, fg) != G) return 2; fclose(fg);
    while (G > 0 && (uint64_t)X[G - 1] > N) G--;
    FILE *fs = fopen(argv[3], "r"); if (!fs) { perror(argv[3]); return 2; }
    K = 0; double v; while (K < KMAXS && fscanf(fs, "%lf", &v) == 1) B[K++] = floor(v); fclose(fs);
    if (K < 1 || B[0] != 1.0) { fprintf(stderr, "le premier seuil doit valoir 1\n"); return 3; }
    for (int k = 1; k < K; k++) if (B[k] <= B[k - 1]) { fprintf(stderr, "seuils non croissants\n"); return 3; }
    KP = (K + 7) / 8 * 8; QMAX = (uint32_t)B[K - 1]; if (QMAX < 3) QMAX = 3;
    for (int k = K; k < KP; k++) B[k] = B[K - 1];
    // les motifs, leurs poids, et leurs types
    FILE *fm = fopen(argv[4], "r"); if (!fm) { perror(argv[4]); return 2; }
    char ligne[512]; NP = 0; NT = 0;
    while (fgets(ligne, sizeof ligne, fm) && NP < NPMAX) {
        double x[8]; int k = 0; char *s = ligne, *e;
        while (k < 8) { double w = strtod(s, &e); if (e == s) break; x[k++] = w; s = e; }
        if (k != 6) continue;
        int h[3] = {(int)x[0], (int)x[1], (int)x[2]};
        if (h[0] != 0 || h[1] <= 0 || h[2] <= h[1] || h[2] > 2 * AV || h[1] % 2 || h[2] % 2) { fprintf(stderr, "motif refusé : %s", ligne); return 3; }
        Motif *mo = &mot[NP]; for (int i = 0; i < 3; i++) mo->h[i] = h[i];
        mo->w[2] = x[3]; mo->w[1] = x[4]; mo->w[0] = x[5];                   // wA : le troisième membre est remplacé ; wB : le deuxième ; wC : le premier
        for (int kk = 0; kk < 3; kk++) {
            Type ty; memset(&ty, 0, sizeof ty); int i = (kk + 1) % 3, j = (kk + 2) % 3;
            for (int s2 = 0; s2 < NSP; s2++) {
                int p = SP[s2], r[3] = {h[0] % p, h[1] % p, h[2] % p}, nu = 1 + (r[1] != r[0]) + (r[2] != r[0] && r[2] != r[1]);
                if (nu == p) { fprintf(stderr, "motif non admissible : %s", ligne); return 3; }
                if (ETAGE == 2) { if (r[kk] == r[i] || r[kk] == r[j]) ty.exclus |= (uint16_t)(1u << s2); else { ty.num[s2] = 1; ty.den[s2] = p - nu; } }
                else { ty.num[s2] = nu; ty.den[s2] = p - nu; }
            }
            int t = 0; while (t < NT && (memcmp(typ[t].num, ty.num, sizeof ty.num) || memcmp(typ[t].den, ty.den, sizeof ty.den))) t++;
            if (t == NT) { if (NT == NTMAX) { fprintf(stderr, "trop de types\n"); return 3; } typ[NT++] = ty; }
            mo->type[kk] = t;
            if (ETAGE == 0) { mo->type[1] = mo->type[2] = t; break; }
        }
        NP++;
    }
    fclose(fm);
    if (NP == 0) { fprintf(stderr, "aucun triplet (lignes « 0 a b wA wB wC ») dans %s\n", argv[4]); return 3; }
    tables();
    uint64_t pmax = (uint64_t)sqrt((double)(N + 4 * SPAN)) + 2; if (pmax < QMAX) pmax = QMAX;
    uint8_t *cr = calloc(pmax + 1, 1); nprem = 0;
    for (uint64_t i = 2; i * i <= pmax; i++) if (!cr[i]) for (uint64_t j = i * i; j <= pmax; j += i) cr[j] = 1;
    for (uint64_t i = 3; i <= pmax; i += 2) if (!cr[i]) nprem++;
    prem = malloc(4 * (size_t)nprem); invp = malloc(8 * (size_t)nprem); nprem = 0;
    for (uint64_t i = 3; i <= pmax; i += 2) if (!cr[i]) { prem[nprem] = (uint32_t)i; invp[nprem++] = 1.0 / (double)i; }
    free(cr);
    int T = omp_get_max_threads(); NV = ETAGE == 2 ? NP * K + 4 * NP + 1 : NP * K; NA = (size_t)NP * KP + 4 * NP + 1;
    if (T > 64) { T = 64; omp_set_num_threads(T); }
    Etat *E = calloc(T, sizeof(Etat));
    for (int t = 0; t < T; t++) { E[t].F = malloc(MM * sizeof(Fac)); E[t].lam = malloc(MM * 8); E[t].acc = malloc(NA * 8); E[t].pm = malloc(MM * 4); }
    FILE *fo = fopen(argv[5], "wb"); if (!fo) { perror(argv[5]); return 2; }
    double *cum = calloc(NA, 8), *lg = malloc(NV * 8); size_t ecrits = 0; double suivant = 0.1;
    fprintf(stderr, "étage %d, N = %.3g, %zu points, %d motifs, %d seuils jusqu'à %u, %d premiers pour le crible, %d fils\n", ETAGE, (double)N, G, NP, K, QMAX, nprem, T);
    for (uint64_t lo0 = 0; lo0 <= N; lo0 += T * SPAN) {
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
            for (size_t s = 0; s < E[t].nsnap; s++) {
                const double *sn = E[t].snap + s * NV; double x = (double)X[g0[t] + s];
                for (int p = 0; p < NP; p++) for (int k = 0; k < K; k++) lg[p * K + k] = cum[p * KP + k] + sn[p * K + k];
                for (int i = NP * K; i < NV; i++) lg[i] = cum[NP * KP + (i - NP * K)] + sn[i];
                if (ETAGE == 2) lg[NV - 1] += log(2.0) * floor(log2(x) + 1e-12);                               // les puissances de 2 dans ψ
                if (fwrite(lg, 8, NV, fo) != (size_t)NV) { perror("écriture"); return 2; }
                ecrits++;
            }
            for (size_t i = 0; i < NA; i++) cum[i] += E[t].acc[i];
        }
        if ((double)(lo0 + T * SPAN) >= suivant * (double)N) { fprintf(stderr, "  %3.0f %%  %.0f s\n", 100 * suivant, omp_get_wtime() - t0); suivant += 0.1; }
    }
    fclose(fo);
    double sec = omp_get_wtime() - t0;
    char nom[4096]; snprintf(nom, sizeof nom, "%s.txt", argv[5]); FILE *ft = fopen(nom, "w");
    fprintf(ft, "N %.0f\netage %d\npoints %zu\nnombres_par_point %d\nseuils", (double)N, ETAGE, ecrits, NV);
    for (int k = 0; k < K; k++) fprintf(ft, " %.0f", B[k]);
    fprintf(ft, "\nmotifs"); for (int p = 0; p < NP; p++) fprintf(ft, " %d,%d,%d", mot[p].h[0], mot[p].h[1], mot[p].h[2]);
    if (ETAGE == 2) fprintf(ft, "\nordre X2(%d motifs x %d seuils) U(3 par motif : paires (0,a), (0,b), (a,b)) V(%d) psi\nsecondes %.0f\n", NP, K, NP, sec);
    else fprintf(ft, "\nordre X0(%d motifs x %d seuils)\nsecondes %.0f\n", NP, K, sec);
    fclose(ft);
    fprintf(stderr, "%zu points écrits en %.1f s\n", ecrits, sec);
    return ecrits == G ? 0 : 5;
}
