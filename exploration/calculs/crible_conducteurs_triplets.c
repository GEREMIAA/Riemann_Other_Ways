// crible_conducteurs_triplets.c : la règle des conducteurs pour les triplets (p, p + a, p + b), avec tous les conducteurs
// jusqu'à un million à la fois, sans un seul caractère (section « Jusqu'où, pour les triplets ? » du README ; voir aussi
// crible_conducteurs.c, qui fait la même chose pour les paires).
//
// Pour un motif H = (h_1, h_2, h_3) et son membre i, la somme de la règle sur TOUS les caractères primitifs de conducteur q
// se réduit à un poids de crible (vérifié classe par classe dans jusquou_triplets.py, mode « formule ») :
//     Σ_χ c_χ(H) χ(m) = Σ_i T_q^(i),     T_q^(i) = Π_{p | q} τ_p,     τ_p = −1 si p divise un AUTRE membre du motif, α_p sinon,
// où m est le membre i, α_p = (ν_p − 1)/(p − ν_p), et ν_p est le nombre de classes modulo p occupées par H (les nombres
// premiers avec ν_p = 1, dont 2, n'entrent dans aucun conducteur). Pour un seuil Q, on pose L_Q^(i) = Σ_{q ≤ Q} T_q^(i).
// Le programme relève, sur une grille de points x, pour chaque motif et chaque seuil Q d'une liste :
//     X_H,Q(x) = Σ_{n ≤ x} Σ_i Λ(n + h_i) · L_Q^(i)          (la règle : S(H) · (X − 3x) est la musique prédite) ;
//     V_H(x)   = Σ_{n ≤ x} Λ(n + h_1) Λ(n + h_2) Λ(n + h_3)   (les triplets eux-mêmes),
// les sommes portant sur les n impairs ; et aussi ψ(x).
//
// Méthode : si D est l'ensemble des nombres premiers qui divisent l'un des deux autres membres,
//     L_Q^(i) = Σ_{d} μ(d) Π_{p | d} (1 + α_p) · Σ_{e ≤ Q/d, e premier à d} Π_{p | e} α_p,
// d parcourant les produits de nombres premiers distincts de D. Un crible donne les facteurs premiers de chaque entier
// impair, donc ses diviseurs sans facteur carré ; la somme intérieure est lue dans une table, une par « type » de motif
// (les ν_p des petits nombres premiers).
//
// Compilation : gcc -O3 -march=native -fopenmp crible_conducteurs_triplets.c -o crible_conducteurs_triplets -lm
// Usage : ./crible_conducteurs_triplets 1e9 grille.bin seuils.txt motifs.txt sortie.bin
//   grille.bin, seuils.txt : comme pour crible_conducteurs.c ; motifs.txt : un triplet « 0 a b » par ligne (a < b ≤ 60, pairs ;
//   les autres lignes sont ignorées). Fichier fourni : motifs_triplets.txt (les 50 triplets admissibles de diamètre ≤ 24).
// Sortie : pour chaque point de la grille, P · K + 1 + P nombres (float64), P motifs et K seuils :
//   X (P × K) ; ψ ; V (P). Le fichier sortie.bin.txt rappelle cet ordre. Analyse : jusquou_triplets.py.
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
#define NTMAX 64                   // types de motifs
#define NSP 9                      // petits nombres premiers : ceux qui peuvent diviser une différence ≤ 60
static const int SP[NSP] = {3, 5, 7, 11, 13, 17, 19, 23, 29};

typedef struct { uint32_t c; uint32_t f[NF]; } Fac;
typedef struct { int h[3], type; uint16_t commun[3]; } Motif;           // commun[i] : petits premiers divisant la différence des deux AUTRES membres
typedef struct { int nu[NSP]; uint16_t exclus; double *W, *base; } Type;
typedef struct { Fac *F; double *lam, *acc, *snap; uint32_t *dd, *dv; uint16_t *dm, *sm; size_t nsnap, cap, capd; } Etat;

static int K, KP, NP, NT;
static double B[KMAXS];
static uint32_t QMAX, *prem; static double *invp; static int nprem;
static uint32_t *off; static uint8_t *kmn;       // par diviseur d : sa place dans les tables, et le premier seuil ≥ d
static uint64_t TOT;
static Motif mot[NPMAX]; static Type typ[NTMAX];

static double alpha(const Type *t, uint32_t p) {                        // α_p = (ν_p − 1)/(p − ν_p)
    int nu = 3; for (int s = 0; s < NSP; s++) if ((uint32_t)SP[s] == p) nu = t->nu[s];
    return nu == 1 ? 0.0 : (double)(nu - 1) / (double)((int)p - nu);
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
    for (int ty = 0; ty < NT; ty++) {
        Type *T = &typ[ty]; T->W = calloc(TOT, 8); T->base = calloc(KP, 8);
        if (!T->W || !T->base) { fprintf(stderr, "mémoire insuffisante pour les tables\n"); exit(4); }
        T->base[0] = 1.0;                                                                 // q = 1
        for (uint32_t q = 3; q <= Q; q += 2) if (kmn[q] != 255) {
            uint32_t ps[8], t = q; int np = 0; double al[8], g = 1.0;
            while (t > 1) { uint32_t p = ppf[t]; ps[np] = p; al[np] = alpha(T, p); g *= al[np]; np++; t /= p; }
            if (g == 0.0) continue;                                                       // q contient un nombre premier exclu
            int kq = kmn[q];
            for (int s = 0; s < (1 << np); s++) {
                uint32_t d = 1; double ge = 1.0;
                for (int i = 0; i < np; i++) { if (s >> i & 1) d *= ps[i]; else ge *= al[i]; }
                if (d == 1) T->base[kq] += ge; else T->W[off[d] + (kq - kmn[d])] += ge;
            }
        }
        for (int k = 1; k < K; k++) T->base[k] += T->base[k - 1];
        for (uint32_t d = 3; d <= Q; d += 2) if (kmn[d] != 255) {
            uint32_t t = d; double mf = 1.0; int len = K - kmn[d];
            while (t > 1) { uint32_t p = ppf[t]; mf *= -(1.0 + alpha(T, p)); t /= p; }   // μ(d) Π (1 + α_p)
            double *w = T->W + off[d];
            for (int j = 1; j < len; j++) w[j] += w[j - 1];
            for (int j = 0; j < len; j++) w[j] *= mf;
        }
    }
    free(ppf);
    fprintf(stderr, "tables : %d types de motifs, %.0f Mo\n", NT, NT * (double)TOT * 8 / 1e6);
}

static inline double lambda(uint64_t m, const Fac *f) {
    if (f->c == 0) return m > 1 ? log((double)m) : 0.0;
    if (f->c > 1) return 0.0;
    uint64_t p = f->f[0], t = m; while (t % p == 0) t /= p;
    return t == 1 ? log((double)p) : 0.0;
}

static void copie(Etat *E) {
    int NV = NP * K + 1 + NP;
    if (E->nsnap == E->cap) { E->cap = E->cap ? 2 * E->cap : 64; E->snap = realloc(E->snap, E->cap * NV * 8); if (!E->snap) { fprintf(stderr, "mémoire\n"); exit(4); } }
    double *s = E->snap + E->nsnap * NV;
    for (int p = 0; p < NP; p++) memcpy(s + p * K, E->acc + p * KP, K * 8);
    memcpy(s + NP * K, E->acc + NP * KP, (1 + NP) * 8);
    E->nsnap++;
}

// L_Q^(i) pour tous les seuils : les deux autres membres sont les impairs d'indices a et b du segment
static inline void poids(const Etat *E, const Type *T, size_t a, size_t b, uint16_t commun, double *restrict Lv) {
    memcpy(Lv, T->base, KP * 8);
    const uint32_t *da = E->dv + E->dd[a], *db = E->dv + E->dd[b]; const uint16_t *ma = E->dm + E->dd[a], *mb = E->dm + E->dd[b];
    int na = (int)(E->dd[a + 1] - E->dd[a]), nb = (int)(E->dd[b + 1] - E->dd[b]);
    uint16_t dejavu = (uint16_t)(E->sm[a] & commun);                  // petits premiers qui divisent les deux autres membres : comptés une fois
    uint16_t non = (uint16_t)(T->exclus | dejavu); uint32_t liste[1024]; int nl = 0;
    for (int i = 0; i < na; i++) {
        if (ma[i] & T->exclus) continue;
        uint64_t u = da[i]; if (u > QMAX) break;
        for (int j = (i == 0); j < nb; j++) {                               // (i = 0, j = 0) : d = 1, déjà compté
            uint64_t d = u * db[j]; if (d > QMAX) break;                    // listes triées : la suite est trop grande aussi
            if (mb[j] & non) continue;
            if (nl < 1024) { liste[nl++] = (uint32_t)d; __builtin_prefetch(T->W + off[d]); }
        }
    }
    for (int i = 0; i < nl; i++) {
        uint32_t d = liste[i]; int k0 = kmn[d]; const double *restrict w = T->W + off[d]; double *restrict dst = Lv + k0;
        for (int k = 0; k < K - k0; k++) dst[k] += w[k];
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
    size_t nd = 0;                                                      // les diviseurs sans facteur carré (≤ QMAX) de chaque impair du segment
    for (size_t i = 0; i < M + AV + 1; i++) {
        const Fac *f = &F[i]; E->dd[i] = (uint32_t)nd; E->lam[i] = lambda(lo + 1 + 2 * i, f);
        if (nd + 2048 > E->capd) { E->capd *= 2; E->dv = realloc(E->dv, E->capd * 4); E->dm = realloc(E->dm, E->capd * 2); if (!E->dv || !E->dm) { fprintf(stderr, "mémoire\n"); exit(4); } }
        uint32_t *dv = E->dv + nd; uint16_t *dm = E->dm + nd, sm = 0; int n = 1; dv[0] = 1; dm[0] = 0;
        for (uint32_t a = 0; a < f->c; a++) {
            uint64_t p = f->f[a]; if (p > QMAX) break;
            uint16_t bit = 0; for (int s = 0; s < NSP; s++) if ((uint64_t)SP[s] == p) bit = (uint16_t)(1u << s);
            sm |= bit; int cur = n;
            for (int b = 0; b < cur; b++) { uint64_t v = (uint64_t)dv[b] * p; if (v <= QMAX) { dv[n] = (uint32_t)v; dm[n] = dm[b] | bit; n++; } }
        }
        for (int b = 1; b < n; b++) {                                    // tri croissant (les listes sont courtes)
            uint32_t v = dv[b]; uint16_t w = dm[b]; int a2 = b - 1;
            while (a2 >= 0 && dv[a2] > v) { dv[a2 + 1] = dv[a2]; dm[a2 + 1] = dm[a2]; a2--; }
            dv[a2 + 1] = v; dm[a2 + 1] = w;
        }
        E->sm[i] = sm; nd += (size_t)n;
    }
    E->dd[M + AV + 1] = (uint32_t)nd;
    double *acc = E->acc, *psi = acc + NP * KP, *accV = psi + 1, Lv[KMAXS];
    memset(acc, 0, ((size_t)NP * KP + 1 + NP) * 8);
    size_t gj = g0; E->nsnap = 0;
    for (size_t c = 0; c < M; c++) {
        uint64_t n = lo + 1 + 2 * c;
        while (gj < g1 && (uint64_t)X[gj] < n) { copie(E); gj++; }
        for (int p = 0; p < NP; p++) {
            const Motif *mo = &mot[p]; size_t id[3] = {c + mo->h[0] / 2, c + mo->h[1] / 2, c + mo->h[2] / 2};
            double l[3] = {E->lam[id[0]], E->lam[id[1]], E->lam[id[2]]};
            if (l[0] == 0.0 && l[1] == 0.0 && l[2] == 0.0) continue;
            accV[p] += l[0] * l[1] * l[2];
            double *restrict sX = acc + p * KP; const Type *T = &typ[mo->type];
            for (int i = 0; i < 3; i++) if (l[i] != 0.0) {
                poids(E, T, id[(i + 1) % 3], id[(i + 2) % 3], mo->commun[i], Lv);
                for (int k = 0; k < KP; k++) sX[k] += l[i] * Lv[k];
            }
        }
        *psi += E->lam[c];
    }
    while (gj < g1) { copie(E); gj++; }
}

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage : %s N grille.bin seuils.txt motifs.txt sortie.bin\n", argv[0]); return 1; }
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
    // les motifs, et leurs types (les ν_p des petits nombres premiers)
    FILE *fm = fopen(argv[4], "r"); if (!fm) { perror(argv[4]); return 2; }
    char ligne[256]; NP = 0; NT = 0;
    while (fgets(ligne, sizeof ligne, fm) && NP < NPMAX) {
        int h[8], k = 0; char *s = ligne, *e;
        while (k < 8) { long w = strtol(s, &e, 10); if (e == s) break; h[k++] = (int)w; s = e; }
        if (k != 3) continue;
        if (h[0] != 0 || h[1] <= 0 || h[2] <= h[1] || h[2] > 2 * AV || h[1] % 2 || h[2] % 2) { fprintf(stderr, "motif refusé : %s", ligne); return 3; }
        Motif *mo = &mot[NP]; Type ty; memset(&ty, 0, sizeof ty);
        for (int i = 0; i < 3; i++) mo->h[i] = h[i];
        for (int s2 = 0; s2 < NSP; s2++) {
            int p = SP[s2], r[3] = {h[0] % p, h[1] % p, h[2] % p}; ty.nu[s2] = 1 + (r[1] != r[0]) + (r[2] != r[0] && r[2] != r[1]);
            if (ty.nu[s2] == p) { fprintf(stderr, "motif non admissible : %s", ligne); return 3; }
            if (ty.nu[s2] == 1) ty.exclus |= (uint16_t)(1u << s2);
        }
        for (int i = 0; i < 3; i++) { int dlt = abs(h[(i + 1) % 3] - h[(i + 2) % 3]); mo->commun[i] = 0; for (int s2 = 0; s2 < NSP; s2++) if (dlt % SP[s2] == 0) mo->commun[i] |= (uint16_t)(1u << s2); }
        int t = 0; while (t < NT && memcmp(typ[t].nu, ty.nu, sizeof ty.nu)) t++;
        if (t == NT) { if (NT == NTMAX) { fprintf(stderr, "trop de types de motifs\n"); return 3; } typ[NT++] = ty; }
        mo->type = t; NP++;
    }
    fclose(fm);
    if (NP == 0) { fprintf(stderr, "aucun triplet dans %s\n", argv[4]); return 3; }
    tables();
    uint64_t pmax = (uint64_t)sqrt((double)(N + 4 * SPAN)) + 2; if (pmax < QMAX) pmax = QMAX;
    uint8_t *cr = calloc(pmax + 1, 1); nprem = 0;
    for (uint64_t i = 2; i * i <= pmax; i++) if (!cr[i]) for (uint64_t j = i * i; j <= pmax; j += i) cr[j] = 1;
    for (uint64_t i = 3; i <= pmax; i += 2) if (!cr[i]) nprem++;
    prem = malloc(4 * (size_t)nprem); invp = malloc(8 * (size_t)nprem); nprem = 0;
    for (uint64_t i = 3; i <= pmax; i += 2) if (!cr[i]) { prem[nprem] = (uint32_t)i; invp[nprem++] = 1.0 / (double)i; }
    free(cr);
    int T = omp_get_max_threads(), NV = NP * K + 1 + NP; size_t NA = (size_t)NP * KP + 1 + NP;
    if (T > 64) { T = 64; omp_set_num_threads(T); }
    Etat *E = calloc(T, sizeof(Etat));
    for (int t = 0; t < T; t++) {
        E[t].F = malloc(MM * sizeof(Fac)); E[t].lam = malloc(MM * 8); E[t].acc = malloc(NA * 8); E[t].dd = malloc((MM + 2) * 4); E[t].sm = malloc(MM * 2);
        E[t].capd = 1u << 20; E[t].dv = malloc(E[t].capd * 4); E[t].dm = malloc(E[t].capd * 2);
    }
    FILE *fo = fopen(argv[5], "wb"); if (!fo) { perror(argv[5]); return 2; }
    double *cum = calloc(NA, 8), *lg = malloc(NV * 8); size_t ecrits = 0; double suivant = 0.1;
    fprintf(stderr, "N = %.3g, %zu points, %d motifs, %d seuils jusqu'à %u, %d premiers pour le crible, %d fils\n", (double)N, G, NP, K, QMAX, nprem, T);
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
                lg[NP * K] = cum[NP * KP] + sn[NP * K] + log(2.0) * floor(log2(x) + 1e-12);                 // les puissances de 2 dans ψ
                for (int p = 0; p < NP; p++) lg[NP * K + 1 + p] = cum[NP * KP + 1 + p] + sn[NP * K + 1 + p];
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
    fprintf(ft, "N %.0f\npoints %zu\nnombres_par_point %d\nseuils", (double)N, ecrits, NV);
    for (int k = 0; k < K; k++) fprintf(ft, " %.0f", B[k]);
    fprintf(ft, "\nmotifs"); for (int p = 0; p < NP; p++) fprintf(ft, " %d,%d,%d", mot[p].h[0], mot[p].h[1], mot[p].h[2]);
    fprintf(ft, "\nordre X(%d motifs x %d seuils) psi V(%d)\nsecondes %.0f\n", NP, K, NP, sec); fclose(ft);
    fprintf(stderr, "%zu points écrits en %.1f s\n", ecrits, sec);
    return ecrits == G ? 0 : 5;
}
