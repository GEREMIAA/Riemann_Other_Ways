// crible_conducteurs.c : la règle des conducteurs poussée jusqu'à des conducteurs d'un million, sans un seul caractère,
// et l'identité exacte qui dit ce que la règle néglige (section « Jusqu'où ? » du README).
//
// Pour un écart h pair et un conducteur q impair, sans facteur carré, premier à h, la somme sur TOUS les caractères primitifs
// pairs de conducteur q se réduit à un poids de crible (vérifié classe par classe dans jusquou.py, mode « formule ») :
//     Σ_χ c_χ(h) χ(n) = T_q(n − h) + T_q(n + h),     T_q(m) = Π_{p | q} τ_p(m),     τ_p(m) = −1 si p divise m, 1/(p − 2) sinon.
// On pose, pour un seuil Q,   L_Q(m) = Σ_{q ≤ Q} T_q(m)   (q impair, sans facteur carré, premier à h ; T_1 = 1), et
// w_Q(m) = S(h) · L_Q(m) si m est premier à 2h, 0 sinon : un « presque Λ » de niveau Q. Alors, pour tout n, exactement :
//     Λ(n) Λ(n+h) = Λ(n) w(n+h) + w(n) Λ(n+h) − w(n) w(n+h) + (Λ − w)(n) · (Λ − w)(n+h).
// Le programme relève, sur une grille de points x, pour chaque écart h = 2, 4, …, 60 et chaque seuil Q d'une liste :
//     X_h,Q(x) = Σ_{n ≤ x} [Λ(n) L_Q(n+h) + L_Q(n) Λ(n+h)]     (la règle : S(h) · X − 2 S(h) x est la musique prédite) ;
//     A_h,Q(x) = Σ_{n ≤ x} L_Q(n) L_Q(n+h)                      (le produit des deux « presque Λ ») ;
// les sommes portant sur les n impairs premiers à h ; et aussi ψ(x) et V_h(x) = Σ_{n ≤ x} Λ(n) Λ(n+h) (mêmes n).
//
// Méthode : T_q(m) = (1/g(q)) Σ_{d | (q, m)} μ(d) φ(d), avec g(q) = Π_{p | q} (p − 2). Donc
//     L_Q(m) = Σ_{d | m, d ≤ Q} μ(d) φ(d) · Σ_{q ≤ Q, d | q} 1/g(q) :
// une somme sur les diviseurs impairs sans facteur carré de m, dont les coefficients sont lus dans une table. Un crible donne
// les facteurs premiers de chaque entier impair ; on en tire L_Q(m) pour tous les seuils et tous les écarts à la fois.
//
// Compilation : gcc -O3 -march=native -fopenmp crible_conducteurs.c -o crible_conducteurs -lm
// Usage : ./crible_conducteurs 1e10 grille.bin seuils.txt sortie.bin
//   grille.bin : la même grille que crible_motifs.c (entiers int64 croissants) ;
//   seuils.txt : les seuils Q, croissants, le premier valant 1 (fichiers fournis : seuils_conducteurs.txt, seuils_essai.txt).
// Sortie : pour chaque point de la grille, 2 · 30 · K + 31 nombres (float64), K étant le nombre de seuils :
//   X (30 écarts × K seuils) ; A (30 × K) ; ψ ; V (30). Le fichier sortie.bin.txt rappelle cet ordre. Analyse : jusquou.py.
// Durée sur deux cœurs, avec les 32 seuils de seuils_conducteurs.txt (conducteurs jusqu'à 2²⁰ = 1 048 576) : 42 secondes jusqu'à 10⁸,
// 63 minutes jusqu'à 10¹⁰. Mémoire : la table des coefficients (140 Mo pour ces seuils) ; le fichier de sortie fait 500 Mo à 10¹⁰.
// Contrôles (jusquou.py, mode « brut ») : tous les cumuls coïncident à 10⁻¹⁰ près avec un calcul direct, classe par classe.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <omp.h>

#define NH 30                      // écarts h = 2, 4, …, 60
#define LSPAN 17
#define SPAN (1ull << LSPAN)       // entiers par segment
#define M (SPAN / 2)               // impairs par segment
#define AV 30                      // rangées d'avance : h ≤ 60
#define MM (M + AV + 2)
#define NF 11                      // au plus 10 facteurs premiers impairs distincts jusqu'à 10¹¹
#define KMAXS 64
#define RMAX 16
#define ANN 32                     // anneau de rangées L (il en faut 31)

typedef struct { uint32_t c; uint32_t f[NF]; } Fac;
typedef struct { Fac *F; double *ann, *acc, *snap, *tmp; double lam[ANN]; size_t nsnap, cap; uint32_t *div; } Etat;

static int K, KP, R, rad[RMAX], ri_h[NH];
static double B[KMAXS];
static uint32_t QMAX, *prem; static double *invp; static int nprem;
static uint64_t *off; static uint8_t *kmn;       // par diviseur d : sa place dans W, et le premier seuil ≥ d
                                                 // (W et base sont rangés [seuil][radical] : un diviseur = un bloc contigu)
static double *W, *base;
static uint16_t gene[32];                        // par petit premier p : les radicaux qu'il divise

static int pgcd(int a, int b) { while (b) { int t = a % b; a = b; b = t; } return a; }

static void tables(void) {
    uint32_t Q = QMAX, *ppf = calloc(Q + 1, 4);
    for (uint32_t i = 2; i <= Q; i++) if (!ppf[i]) for (uint32_t j = i; j <= Q; j += i) if (!ppf[j]) ppf[j] = i;
    off = malloc(8 * (size_t)(Q + 1)); kmn = malloc(Q + 1); memset(kmn, 255, Q + 1);
    uint64_t tot = 0;
    for (uint32_t d = 3; d <= Q; d += 2) {
        uint32_t t = d; int libre = 1;
        while (t > 1) { uint32_t p = ppf[t]; t /= p; if (t % p == 0) { libre = 0; break; } }
        if (!libre) continue;
        int k = 0; while (B[k] < d) k++;
        kmn[d] = (uint8_t)k; off[d] = tot; tot += (uint64_t)R * (K - k);
    }
    W = calloc(tot, 8); base = calloc((size_t)R * K, 8);
    if (!W || !base) { fprintf(stderr, "mémoire insuffisante pour la table\n"); exit(4); }
    for (int r = 0; r < R; r++) base[r] = 1.0;                                        // q = 1
    for (uint32_t q = 3; q <= Q; q += 2) if (kmn[q] != 255) {
        uint32_t ps[8], t = q; int np = 0; double g = 1.0;
        while (t > 1) { ps[np++] = ppf[t]; g *= (double)(ppf[t] - 2); t /= ppf[t]; }
        int kq = kmn[q]; double v = 1.0 / g; uint16_t bon = 0;
        for (int r = 0; r < R; r++) if (pgcd((int)(q % (uint32_t)rad[r]), rad[r]) == 1 || rad[r] == 1) bon |= (uint16_t)(1u << r);
        for (int s = 0; s < (1 << np); s++) {
            uint32_t d = 1; for (int i = 0; i < np; i++) if (s >> i & 1) d *= ps[i];
            for (int r = 0; r < R; r++) if (bon >> r & 1) {
                if (d == 1) base[kq * R + r] += v; else W[off[d] + (uint64_t)(kq - kmn[d]) * R + r] += v;
            }
        }
    }
    for (int k = 1; k < K; k++) for (int r = 0; r < R; r++) base[k * R + r] += base[(k - 1) * R + r];
    for (uint32_t d = 3; d <= Q; d += 2) if (kmn[d] != 255) {
        uint32_t t = d; double mf = 1.0; int len = K - kmn[d];
        while (t > 1) { uint32_t p = ppf[t]; mf *= -(double)(p - 1); t /= p; }      // μ(d) φ(d)
        double *w = W + off[d];
        for (int j = 1; j < len; j++) for (int r = 0; r < R; r++) w[j * R + r] += w[(j - 1) * R + r];
        for (int j = 0; j < len * R; j++) w[j] *= mf;
    }
    free(ppf);
    fprintf(stderr, "table : %.0f Mo\n", tot * 8 / 1e6);
}

static inline double lambda(uint64_t m, const Fac *f) {
    if (f->c == 0) return m > 1 ? log((double)m) : 0.0;                                // premier plus grand que tous ceux du crible
    if (f->c > 1) return 0.0;
    uint64_t p = f->f[0], t = m; while (t % p == 0) t /= p;
    return t == 1 ? log((double)p) : 0.0;
}

static void copie(Etat *E) {                                                           // un point de grille : on note les cumuls du segment
    int NV = 2 * NH * K + 1 + NH;
    if (E->nsnap == E->cap) { E->cap = E->cap ? 2 * E->cap : 64; E->snap = realloc(E->snap, E->cap * NV * 8); if (!E->snap) { fprintf(stderr, "mémoire\n"); exit(4); } }
    double *s = E->snap + E->nsnap * NV;
    for (int h = 0; h < 2 * NH; h++) memcpy(s + h * K, E->acc + h * KP, K * 8);
    memcpy(s + 2 * NH * K, E->acc + 2 * NH * KP, (1 + NH) * 8);
    E->nsnap++;
}

static void segment(uint64_t lo, Etat *E, const int64_t *X, size_t g0, size_t g1) {
    Fac *F = E->F; const int RK = R * KP;
    for (size_t i = 0; i < MM; i++) F[i].c = 0;
    uint64_t dernier = lo + 1 + 2 * (MM - 1); double xlo = (double)lo;
    for (int j = 0; j < nprem; j++) {                                                   // les facteurs premiers impairs de chaque impair du segment
        uint64_t p = prem[j]; if (p > dernier) break;
        uint64_t q = (uint64_t)(xlo * invp[j]); int64_t r = (int64_t)lo - (int64_t)(q * p);
        if (r < 0) r += (int64_t)p; else if (r >= (int64_t)p) r -= (int64_t)p;
        uint64_t m0 = lo + (r ? p - (uint64_t)r : 0); if (!(m0 & 1)) m0 += p;
        for (uint64_t i = (m0 - lo - 1) / 2; i < MM; i += p) if (F[i].c < NF) F[i].f[F[i].c++] = (uint32_t)p;
    }
    double *acc = E->acc, *accX = acc, *accA = acc + NH * KP, *psi = acc + 2 * NH * KP, *accV = psi + 1;
    memset(acc, 0, (2 * NH * KP + 1 + NH) * 8);
    size_t gj = g0; E->nsnap = 0;
    for (size_t i = 0; i < M + AV; i++) {
        uint64_t m = lo + 1 + 2 * i; const Fac *f = &F[i];
        double *restrict rg = E->ann + (i & (ANN - 1)) * (size_t)RK, *restrict tmp = E->tmp;
        memcpy(tmp, base, (size_t)R * K * 8);
        uint32_t *dv = E->div; int nd = 1; dv[0] = 1;
        for (uint32_t a = 0; a < f->c; a++) {
            uint64_t p = f->f[a]; if (p > QMAX) break;
            int cur = nd; for (int b = 0; b < cur; b++) { uint64_t v = (uint64_t)dv[b] * p; if (v <= QMAX) dv[nd++] = (uint32_t)v; }
        }
        for (int b = 1; b < nd; b++) __builtin_prefetch(W + off[dv[b]]);
        for (int b = 1; b < nd; b++) {
            uint32_t d = dv[b]; int k0 = kmn[d], nb = (K - k0) * R; const double *restrict w = W + off[d]; double *restrict dst = tmp + k0 * R;
            for (int j = 0; j < nb; j++) dst[j] += w[j];
        }
        for (int r = 0; r < R; r++) { double *restrict l = rg + r * KP; for (int k = 0; k < K; k++) l[k] = tmp[k * R + r]; }      // rangée [radical][seuil] pour la suite
        E->lam[i & (ANN - 1)] = lambda(m, f);
        if (i < AV) continue;
        size_t c = i - AV; uint64_t n = lo + 1 + 2 * c;                                  // le centre : toutes les rangées n, n + 2, …, n + 60 sont prêtes
        while (gj < g1 && (uint64_t)X[gj] < n) { copie(E); gj++; }
        const Fac *fc = &F[c]; uint16_t mauvais = 0;
        for (uint32_t a = 0; a < fc->c && fc->f[a] < 32; a++) mauvais |= gene[fc->f[a]];
        const double *rn = E->ann + (c & (ANN - 1)) * (size_t)RK; double ln = E->lam[c & (ANN - 1)];
        for (int h = 0; h < NH; h++) {
            int ri = ri_h[h]; if (mauvais >> ri & 1) continue;                           // n (donc n + h) a un facteur commun avec h
            size_t c2 = c + h + 1; const double *restrict a = rn + ri * KP, *restrict b = E->ann + (c2 & (ANN - 1)) * (size_t)RK + ri * KP;
            double l2 = E->lam[c2 & (ANN - 1)]; double *restrict sA = accA + h * KP;
            for (int k = 0; k < KP; k++) sA[k] += a[k] * b[k];
            if (ln != 0.0 || l2 != 0.0) { double *restrict sX = accX + h * KP; for (int k = 0; k < KP; k++) sX[k] += ln * b[k] + l2 * a[k]; accV[h] += ln * l2; }
        }
        *psi += ln;
    }
    while (gj < g1) { copie(E); gj++; }
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage : %s N grille.bin seuils.txt sortie.bin\n", argv[0]); return 1; }
    uint64_t N = (uint64_t)strtod(argv[1], NULL); double t0 = omp_get_wtime();
    FILE *fg = fopen(argv[2], "rb"); if (!fg) { perror(argv[2]); return 2; }
    fseek(fg, 0, SEEK_END); size_t G = ftell(fg) / 8; fseek(fg, 0, SEEK_SET);
    int64_t *X = malloc(8 * G); if (fread(X, 8, G, fg) != G) return 2; fclose(fg);
    while (G > 0 && (uint64_t)X[G - 1] > N) G--;
    FILE *fs = fopen(argv[3], "r"); if (!fs) { perror(argv[3]); return 2; }
    K = 0; double v; while (K < KMAXS && fscanf(fs, "%lf", &v) == 1) B[K++] = floor(v); fclose(fs);
    if (K < 1 || B[0] != 1.0) { fprintf(stderr, "le premier seuil doit valoir 1\n"); return 3; }
    for (int k = 1; k < K; k++) if (B[k] <= B[k - 1]) { fprintf(stderr, "seuils non croissants\n"); return 3; }
    KP = (K + 7) / 8 * 8; QMAX = (uint32_t)B[K - 1]; if (QMAX < 3) QMAX = 3;
    R = 0;                                                                              // les radicaux impairs des écarts
    for (int h = 0; h < NH; h++) {
        int e = 2 * (h + 1), r = 1; for (int p = 3; p <= e; p += 2) if (e % p == 0) { int pr = 1; for (int d = 3; d * d <= p; d += 2) if (p % d == 0) pr = 0; if (pr) r *= p; }
        int i = 0; while (i < R && rad[i] != r) i++; if (i == R) rad[R++] = r; ri_h[h] = i;
    }
    for (int p = 3; p < 32; p += 2) { gene[p] = 0; for (int r = 0; r < R; r++) if (rad[r] % p == 0) gene[p] |= (uint16_t)(1u << r); }
    tables();
    uint64_t pmax = (uint64_t)sqrt((double)(N + 4 * SPAN)) + 2; if (pmax < QMAX) pmax = QMAX;
    uint8_t *cr = calloc(pmax + 1, 1); nprem = 0;
    for (uint64_t i = 2; i * i <= pmax; i++) if (!cr[i]) for (uint64_t j = i * i; j <= pmax; j += i) cr[j] = 1;
    for (uint64_t i = 3; i <= pmax; i += 2) if (!cr[i]) nprem++;
    prem = malloc(4 * (size_t)nprem); invp = malloc(8 * (size_t)nprem); nprem = 0;
    for (uint64_t i = 3; i <= pmax; i += 2) if (!cr[i]) { prem[nprem] = (uint32_t)i; invp[nprem++] = 1.0 / (double)i; }
    free(cr);
    int T = omp_get_max_threads(), NV = 2 * NH * K + 1 + NH; size_t NA = 2 * NH * KP + 1 + NH;
    if (T > 64) { T = 64; omp_set_num_threads(T); }
    Etat *E = calloc(T, sizeof(Etat));
    for (int t = 0; t < T; t++) { E[t].F = malloc(MM * sizeof(Fac)); E[t].ann = aligned_alloc(64, (size_t)ANN * R * KP * 8); memset(E[t].ann, 0, (size_t)ANN * R * KP * 8); E[t].tmp = aligned_alloc(64, ((size_t)R * K * 8 + 63) / 64 * 64); E[t].acc = aligned_alloc(64, (NA + 7) / 8 * 64); E[t].div = malloc(4 * 4096); }
    FILE *fo = fopen(argv[4], "wb"); if (!fo) { perror(argv[4]); return 2; }
    double *cum = calloc(NA, 8), *ligne = malloc(NV * 8); size_t ecrits = 0; double suivant = 0.1;
    fprintf(stderr, "N = %.3g, %zu points, %d seuils jusqu'à %u, %d radicaux, %d premiers pour le crible, %d fils\n", (double)N, G, K, QMAX, R, nprem, T);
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
                for (int h = 0; h < 2 * NH; h++) for (int k = 0; k < K; k++) ligne[h * K + k] = cum[h * KP + k] + sn[h * K + k];
                ligne[2 * NH * K] = cum[2 * NH * KP] + sn[2 * NH * K] + log(2.0) * floor(log2(x) + 1e-12);      // les puissances de 2 dans ψ
                for (int h = 0; h < NH; h++) ligne[2 * NH * K + 1 + h] = cum[2 * NH * KP + 1 + h] + sn[2 * NH * K + 1 + h];
                if (fwrite(ligne, 8, NV, fo) != (size_t)NV) { perror("écriture"); return 2; }
                ecrits++;
            }
            for (size_t i = 0; i < NA; i++) cum[i] += E[t].acc[i];
        }
        if ((double)(lo0 + T * SPAN) >= suivant * (double)N) { fprintf(stderr, "  %3.0f %%  %.0f s\n", 100 * suivant, omp_get_wtime() - t0); suivant += 0.1; }
    }
    fclose(fo);
    double sec = omp_get_wtime() - t0;
    char nom[4096]; snprintf(nom, sizeof nom, "%s.txt", argv[4]); FILE *ft = fopen(nom, "w");
    fprintf(ft, "N %.0f\npoints %zu\nnombres_par_point %d\nseuils", (double)N, ecrits, NV);
    for (int k = 0; k < K; k++) fprintf(ft, " %.0f", B[k]);
    fprintf(ft, "\necarts"); for (int h = 0; h < NH; h++) fprintf(ft, " %d", 2 * (h + 1));
    fprintf(ft, "\nordre X(30 ecarts x %d seuils) A(30 x %d) psi V(30)\nsecondes %.0f\n", K, K, sec); fclose(ft);
    fprintf(stderr, "%zu points écrits en %.1f s\n", ecrits, sec);
    return ecrits == G ? 0 : 5;
}
