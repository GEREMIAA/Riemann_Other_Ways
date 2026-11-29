// carte_paires.c : la carte de la musique des paires (p, p + h), niveau par niveau (section « La carte des conducteurs » du README).
//
// Pour les paires, le « presque Λ » de niveau Q s'écrit w_Q = S(h) · L_Q, où L_Q(m) = Σ_{q ≤ Q} Π_{p | q} τ_p(m), avec τ_p = −1 si
// p divise m et 1/(p − 2) sinon (q impair, sans facteur carré, premier à h ; L_Q = 0 si m n'est pas premier à 2h) : c'est le
// poids de crible_conducteurs.c. Pour une liste de seuils Q_0 = 1 < Q_1 < … < Q_K, on découpe L en tranches de conducteurs :
// D_0 = L_1 (qui vaut 1), D_k = L_{Q_k} − L_{Q_{k−1}}. Alors Λ = S · (D_0 + … + D_K) + reste, et le produit Λ(n) Λ(n + h) se
// range dans un tableau : une case par couple (tranche du membre de gauche, tranche du membre de droite), le reste formant
// une dernière ligne et une dernière colonne. Le programme relève, sur une grille de points x, pour chaque écart h = 2, …, 60 :
//     P_kl(x) = Σ_{n ≤ x} D_k(n) D_l(n + h)      (rendu symétrisé : P_kk, puis P_kl + P_lk pour l > k)
//     U_l(x)  = Σ_{n ≤ x} [Λ(n) D_l(n + h) + D_l(n) Λ(n + h)]
//     V(x)    = Σ_{n ≤ x} Λ(n) Λ(n + h)          (les sommes portent sur les n impairs premiers à h).
// Toutes les cases s'en déduisent : S² · P_kl pour deux tranches ; S · U_l − S² · Σ_k (P_kl + P_lk) pour une tranche et le
// reste ; V − S · Σ_l U_l + S² · Σ_{k,l} P_kl pour le reste des deux côtés. La règle des conducteurs jusqu'à Q_j est la somme des
// cases dont l'une des deux tranches est ≤ j, le carré des deux tranches ≤ j étant compté deux fois (carte.py).
//
// Méthode : celle de crible_conducteurs.c (un crible donne les facteurs premiers de chaque impair ; L_Q(m) est une somme sur
// les diviseurs sans facteur carré de m, dont les coefficients sont lus dans une table), puis, pour chaque n et chaque écart,
// le produit de deux rangées de tranches : c'est lui qui coûte (30 écarts × 20 × 20 produits par entier impair).
//
// Compilation : gcc -O3 -march=native -fopenmp carte_paires.c -o carte_paires -lm
// Usage : ./carte_paires 1e10 grille.bin seuils.txt sortie.bin [depuis=N0] [suite]
//   grille.bin : la grille de crible_motifs.c (entiers int64 croissants) ; seuils.txt : au plus 24 seuils croissants, le
//   premier valant 1 (fichier fourni : seuils_carte.txt, de 1 à 2²⁰ par octaves) ;
//   depuis=N0 : ne parcourt que les entiers à partir de N0 (un multiple de 131 072 fois le nombre de fils) : les cumuls partent
//   de zéro, ce qui ne change que des constantes, sans musique ; suite : reprend un calcul arrêté (fichier sortie.bin.etat).
//   Pour faire un calcul en deux passes, on donne d'abord N = k × 131 072 × (nombre de fils) − 1, puis le N final avec « suite » :
//   le fichier obtenu est le même, octet pour octet, que celui d'un calcul fait d'une traite.
// Sortie, pour chaque point de la grille (float64) : pour chaque écart, K(K + 1)/2 nombres P (ligne par ligne, k ≤ l),
// K nombres U, puis V ; K est le nombre de seuils. Le fichier sortie.bin.txt rappelle cet ordre. Analyse : carte.py.
// Durée sur deux cœurs, avec les 24 seuils de seuils_carte.txt (conducteurs jusqu'à 2²⁴ = 16 777 216) : 55 minutes jusqu'à 5·10⁹,
// environ 1 h 50 jusqu'à 10¹⁰. Mémoire : 2,3 Go (la table des coefficients ; bien moins avec des seuils qui s'arrêtent plus
// tôt). Le fichier de sortie fait 2,5 Go à 10¹⁰.
// Contrôles (carte.py) : toutes les cases coïncident à 10⁻⁹ près avec un calcul direct (modes « brut » et « brut_grand ») ; la
// règle relue sur la carte coïncide à 10⁻¹¹ près avec celle de crible_conducteurs.c (mode « croise »).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <omp.h>

#define LSPAN 17
#define SPAN (1ull << LSPAN)       // entiers par segment
#define M (SPAN / 2)               // impairs par segment
#define AV 30                      // rangées d'avance : h ≤ 60
#define MM (M + AV + 2)
#define NF 11
#define KP 24                      // largeur d'une rangée de tranches : au plus 24 seuils
#define NG 30                      // écarts h = 2, 4, …, 60
#define NTMAX 16
#define NSP 9
#define CAP 4096
#define BL 128                     // rangées calculées d'un coup (elles restent dans le cache)
#define CH 64                      // rangées par appel du noyau
#define PG (KP * KP + 2 * KP + 8)  // accumulateurs par écart : P (KP × KP), U gauche, U droite, V
static const int SP[NSP] = {3, 5, 7, 11, 13, 17, 19, 23, 29};

typedef double v8 __attribute__((vector_size(64)));                    // huit nombres à la fois (le compilateur s'adapte au processeur)
static inline __attribute__((always_inline)) v8 LD(const double *p) { v8 v; memcpy(&v, p, 64); return v; }
static inline __attribute__((always_inline)) void ST(double *p, v8 v) { memcpy(p, &v, 64); }
static inline __attribute__((always_inline)) v8 BC(double x) { return (v8){x, x, x, x, x, x, x, x}; }

typedef struct { uint32_t c; uint32_t f[NF]; } Fac;
typedef struct { Fac *F; double *lam, *D, *acc, *snap, *Lv; uint32_t *div[2]; size_t nsnap, cap; } Etat;

static int K, KR, NT, NV, NVG;                                          // KR : K arrondi à 4 ; NVG : nombres écrits par écart
static double B[KP + 1];
static uint32_t QMAX, *prem; static double *invp; static int nprem, typeg[NG];
static uint32_t *off; static uint8_t *kmn; static uint64_t TOT;
static uint16_t exclus[NTMAX];                                          // un type par ensemble de petits nombres premiers divisant h
static double *W, *base;                                                // rangés [diviseur][seuil][type] : un diviseur = un bloc contigu
#define NA ((size_t)NG * PG)

static inline int rang(uint32_t p) { for (int s = 0; s < NSP; s++) if ((uint32_t)SP[s] == p) return s; return -1; }
static double beta(int t, uint32_t p) { int s = rang(p); return (s >= 0 && (exclus[t] >> s & 1)) ? 0.0 : 1.0 / (double)((int)p - 2); }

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
    if (!W || !base) { fprintf(stderr, "mémoire\n"); exit(4); }
    #pragma omp parallel for schedule(dynamic, 1)
    for (int ty = 0; ty < NT; ty++) {
        double *w1 = calloc(TOT, 8), b1[KP + 1] = {0};
        b1[0] = 1.0;
        for (uint32_t q = 3; q <= Q; q += 2) if (kmn[q] != 255) {              // q = d · e : le poids Π_{p | e} 1/(p − 2) va au diviseur d
            uint32_t ps[8], t = q; int np = 0; double al[8], g = 1.0;
            while (t > 1) { uint32_t p = ppf[t]; ps[np] = p; al[np] = beta(ty, p); g *= al[np]; np++; t /= p; }
            if (g == 0.0) continue;                                             // q n'est pas premier à h
            int kq = kmn[q];
            for (int s = 0; s < (1 << np); s++) {
                uint32_t d = 1; double ge = 1.0;
                for (int i = 0; i < np; i++) { if (s >> i & 1) d *= ps[i]; else ge *= al[i]; }
                if (d == 1) b1[kq] += ge; else w1[off[d] + (kq - kmn[d])] += ge;
            }
        }
        for (int k = 1; k < K; k++) b1[k] += b1[k - 1];
        for (int k = 0; k < K; k++) base[(size_t)k * NT + ty] = b1[k];
        for (uint32_t d = 3; d <= Q; d += 2) if (kmn[d] != 255) {              // cumul sur les seuils, puis facteur μ(d) Π (1 + 1/(p − 2))
            uint32_t t = d; double mf = 1.0; int len = K - kmn[d];
            while (t > 1) { uint32_t p = ppf[t]; mf *= -(1.0 + beta(ty, p)); t /= p; }
            double *w = w1 + off[d];
            for (int j = 1; j < len; j++) w[j] += w[j - 1];
            for (int j = 0; j < len; j++) W[((size_t)off[d] + j) * NT + ty] = w[j] * mf;
        }
        free(w1);
    }
    free(ppf);
}

static inline double lambda(uint64_t m, const Fac *f) {
    if (f->c == 0) return m > 1 ? log((double)m) : 0.0;
    if (f->c > 1) return 0.0;
    uint64_t p = f->f[0], t = m; while (t % p == 0) t /= p;
    return t == 1 ? log((double)p) : 0.0;
}

// les nombres écrits pour un écart, à partir de ses accumulateurs
static inline void symetrise(const double *a, double *restrict s) {
    int n = 0;
    for (int k = 0; k < K; k++) { s[n++] = a[k * KP + k]; for (int l = k + 1; l < K; l++) s[n++] = a[k * KP + l] + a[l * KP + k]; }
    const double *u = a + KP * KP;
    for (int l = 0; l < K; l++) s[n++] = u[l] + u[KP + l];
    s[n] = u[2 * KP];
}

static void copie(Etat *E) {
    if (E->nsnap == E->cap) { E->cap = E->cap ? 2 * E->cap : 16; E->snap = realloc(E->snap, E->cap * NV * 8); if (!E->snap) { fprintf(stderr, "mémoire\n"); exit(4); } }
    double *s = E->snap + E->nsnap * NV;
    for (int g = 0; g < NG; g++) symetrise(E->acc + (size_t)g * PG, s + g * NVG);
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

// P[k][l] += Σ_c a[c][k] · b[c][l] : quatre lignes à la fois, chacune gardée dans trois registres
static inline __attribute__((always_inline)) void noyau(const double *restrict a, const double *restrict b, double *restrict P, int nc) {
    for (int k = 0; k < KR; k += 4) {
        double *p = P + k * KP; const double *ac = a + k, *bc = b;
        v8 r00 = LD(p), r01 = LD(p + 8), r02 = LD(p + 16), r10 = LD(p + 24), r11 = LD(p + 32), r12 = LD(p + 40);
        v8 r20 = LD(p + 48), r21 = LD(p + 56), r22 = LD(p + 64), r30 = LD(p + 72), r31 = LD(p + 80), r32 = LD(p + 88);
        for (int c = 0; c < nc; c++, ac += KP, bc += KP) {
            v8 b0 = LD(bc), b1 = LD(bc + 8), b2 = LD(bc + 16), a0 = BC(ac[0]), a1 = BC(ac[1]), a2 = BC(ac[2]), a3 = BC(ac[3]);
            r00 += a0 * b0; r01 += a0 * b1; r02 += a0 * b2; r10 += a1 * b0; r11 += a1 * b1; r12 += a1 * b2;
            r20 += a2 * b0; r21 += a2 * b1; r22 += a2 * b2; r30 += a3 * b0; r31 += a3 * b1; r32 += a3 * b2;
        }
        ST(p, r00); ST(p + 8, r01); ST(p + 16, r02); ST(p + 24, r10); ST(p + 32, r11); ST(p + 40, r12);
        ST(p + 48, r20); ST(p + 56, r21); ST(p + 64, r22); ST(p + 72, r30); ST(p + 80, r31); ST(p + 88, r32);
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
        if (c0) for (int t = 0; t < NT; t++) memmove(E->D + (size_t)t * LR * KP, E->D + ((size_t)t * LR + BL) * KP, (AV + 1) * KP * 8);
        for (size_t i = fait; i < fin; i++) {                            // les tranches D_k de l'impair de rang i, pour chaque type d'écart
            const Fac *f = &F[i]; E->lam[i] = lambda(lo + 1 + 2 * i, f);
            uint32_t *tmp = dc; dc = dn; dn = tmp; int n = nn; if (i + 1 < MM) nn = diviseurs(&F[i + 1], dn);
            uint16_t sm = 0; for (uint32_t a = 0; a < f->c && f->f[a] <= 29; a++) { int s = rang(f->f[a]); if (s >= 0) sm |= (uint16_t)(1u << s); }
            memcpy(Lv, base, (size_t)K * NT * 8);
            for (int q = 1; q < n; q++) {
                uint32_t dd = dc[q]; int k0 = kmn[dd], len = (K - k0) * NT; const double *restrict w = W + (size_t)off[dd] * NT; double *restrict dst = Lv + k0 * NT;
                for (int j = 0; j < len; j++) dst[j] += w[j];
            }
            for (int t = 0; t < NT; t++) {
                double *restrict d = E->D + ((size_t)t * LR + (i - c0)) * KP;
                if (sm & exclus[t]) { memset(d, 0, KP * 8); continue; }                         // l'impair n'est pas premier à h : hors jeu
                d[0] = Lv[t]; for (int k = 1; k < K; k++) d[k] = Lv[k * NT + t] - Lv[(k - 1) * NT + t];
                for (int k = K; k < KP; k++) d[k] = 0.0;
            }
        }
        fait = fin;
        for (size_t c = c0;;) {
            while (gj < g1 && (size_t)(((uint64_t)X[gj] - lo + 1) / 2) <= c) { copie(E); gj++; }      // tous les impairs ≤ X[gj] sont passés
            if (c >= c1) break;
            size_t ce = c1; if (gj < g1) { size_t cb = (size_t)(((uint64_t)X[gj] - lo + 1) / 2); if (cb < ce) ce = cb; }
            if (ce > c + CH) ce = c + CH;
            for (int g = 0; g < NG; g++) {
                const double *a = E->D + ((size_t)typeg[g] * LR + (c - c0)) * KP, *b = a + (size_t)(g + 1) * KP; double *P = acc + (size_t)g * PG;
                noyau(a, b, P, (int)(ce - c));
                double *restrict u = P + KP * KP;
                for (size_t cc = c; cc < ce; cc++, a += KP, b += KP) {
                    double l0 = E->lam[cc], l1 = E->lam[cc + g + 1];
                    if ((l0 == 0.0 && l1 == 0.0) || a[0] == 0.0) continue;                     // a[0] = 0 : n n'est pas premier à h
                    if (l0 != 0.0) for (int l = 0; l < KP; l++) u[l] += l0 * b[l];
                    if (l1 != 0.0) { for (int l = 0; l < KP; l++) u[KP + l] += l1 * a[l]; u[2 * KP] += l0 * l1; }
                }
            }
            c = ce;
        }
    }
    while (gj < g1) { copie(E); gj++; }
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage : %s N grille.bin seuils.txt sortie.bin [depuis=N0] [suite]\n", argv[0]); return 1; }
    uint64_t N = (uint64_t)strtod(argv[1], NULL); double t0 = omp_get_wtime(); int SUITE = 0; uint64_t depuis = 0;
    for (int a = 5; a < argc; a++) {
        if (!strcmp(argv[a], "suite")) SUITE = 1;
        else if (!strncmp(argv[a], "depuis=", 7)) depuis = (uint64_t)strtod(argv[a] + 7, NULL);
        else { fprintf(stderr, "argument inconnu : %s\n", argv[a]); return 1; }
    }
    FILE *fg = fopen(argv[2], "rb"); if (!fg) { perror(argv[2]); return 2; }
    fseek(fg, 0, SEEK_END); size_t G = ftell(fg) / 8; fseek(fg, 0, SEEK_SET);
    int64_t *X = malloc(8 * G); if (fread(X, 8, G, fg) != G) return 2; fclose(fg);
    while (G > 0 && (uint64_t)X[G - 1] > N) G--;
    FILE *fs = fopen(argv[3], "r"); if (!fs) { perror(argv[3]); return 2; }
    K = 0; double v; while (K < KP && fscanf(fs, "%lf", &v) == 1) B[K++] = floor(v); fclose(fs);
    if (K < 1 || B[0] != 1.0) { fprintf(stderr, "le premier seuil doit valoir 1\n"); return 3; }
    for (int k = 1; k < K; k++) if (B[k] <= B[k - 1]) { fprintf(stderr, "seuils non croissants\n"); return 3; }
    KR = (K + 3) / 4 * 4; QMAX = (uint32_t)B[K - 1]; if (QMAX < 3) QMAX = 3;
    B[K] = B[K - 1];
    NVG = K * (K + 1) / 2 + K + 1; NV = NG * NVG; NT = 0;
    for (int g = 0; g < NG; g++) {                                      // le type d'un écart : les petits nombres premiers qui le divisent
        int h = 2 * (g + 1); uint16_t ex = 0; for (int s = 0; s < NSP; s++) if (h % SP[s] == 0) ex |= (uint16_t)(1u << s);
        int t = 0; while (t < NT && exclus[t] != ex) t++;
        if (t == NT) exclus[NT++] = ex;
        typeg[g] = t;
    }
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
        E[t].Lv = malloc(((size_t)K * NT + 8) * 8); E[t].D = malloc((size_t)NT * (BL + AV + 1) * KP * 8);
        if (!E[t].F || !E[t].D) { fprintf(stderr, "mémoire\n"); return 4; }
    }
    double *cum = calloc(NA, 8), *lg = malloc(NV * 8), *sc = malloc(NV * 8); size_t ecrits = 0; double suivant = 0.1, sec0 = 0.0;
    char etat[4096]; snprintf(etat, sizeof etat, "%s.etat", argv[4]);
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
    FILE *fo = fopen(argv[4], SUITE ? "ab" : "wb"); if (!fo) { perror(argv[4]); return 2; }
    fprintf(stderr, "carte des paires, de %.4g à %.4g, %zu points, %d écarts, %d types, %d seuils jusqu'à %u, %d nombres par point, %d fils\n", (double)debut, (double)N, G - gdeb, NG, NT, K, QMAX, NV, T);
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
            if (E[t].nsnap) for (int g = 0; g < NG; g++) symetrise(cum + (size_t)g * PG, sc + g * NVG);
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
    char nom[4096]; snprintf(nom, sizeof nom, "%s.txt", argv[4]); FILE *ft = fopen(nom, "w");
    fprintf(ft, "N %.0f\npremier_point %llu\npoints %llu\nnombres_par_point %d\nseuils", (double)N, (unsigned long long)premier, (unsigned long long)(deja + ecrits), NV);
    for (int k = 0; k < K; k++) fprintf(ft, " %.0f", B[k]);
    fprintf(ft, "\necarts"); for (int g = 0; g < NG; g++) fprintf(ft, " %d", 2 * (g + 1));
    fprintf(ft, "\nordre par écart : P(k <= l, %d nombres) U(%d) V\nsecondes %.0f\n", K * (K + 1) / 2, K, sec); fclose(ft);
    fprintf(stderr, "%zu points écrits en %.1f s\n", ecrits, sec - sec0);
    return ecrits == G - gdeb ? 0 : 5;
}
