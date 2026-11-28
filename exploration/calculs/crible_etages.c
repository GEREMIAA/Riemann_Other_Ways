// crible_etages.c : tous les étages de la musique des k-uplets de nombres premiers (k = 2, 3 ou 4), avec tous les conducteurs
// jusqu'à un seuil Q (section « Et les quadruplets ? » du README). Il généralise crible_conducteurs.c (paires),
// crible_conducteurs_triplets.c et crible_etages_triplets.c (triplets), dont il redonne les nombres.
//
// Pour un motif H = (h_1, …, h_k) et un ensemble A de membres « gardés », on garde ces membres tels quels (Λ) et l'on remplace
// les autres, ensemble, par leur densité vue jusqu'au niveau Q, sachant que les membres gardés sont premiers. Pour chaque nombre
// premier p, soit ν le nombre de classes modulo p occupées par H, et ν_A le nombre de celles occupées par A. La chance que p
// divise l'un des membres remplacés vaut (ν − ν_A)/(p − ν_A). D'où le poids
//     τ_p = −1 si p divise l'un des membres remplacés,   β_p = (ν − ν_A)/(p − ν) sinon   (p est exclu si ν = ν_A) ;
//     L_Q^A(n) = Σ_{q ≤ Q} Π_{p | q} τ_p,   q sans facteur carré, sans facteur exclu ;
// et la densité complète vaut S(H)/S(H_A) · L_Q^A, où S(H_A) est la série singulière des membres gardés.
// L'étage j rassemble les ensembles A de j membres :
//     X_j,Q(x) = Σ_{n ≤ x} Σ_{|A| = j} Π_{i ∈ A} Λ(n + h_i) · S(H)/S(H_A) · L_Q^A(n)        (n impair).
// L'étage 1 est la règle des conducteurs (un membre premier). Quand Q grandit, X_j tend vers C(k, j) fois le compte des k-uplets.
// L'étage 0 (aucun membre gardé ; dernier argument « 0 ») est la somme de L_Q^∅ sur tous les n impairs : 2 S(H) · X_0 imite le
// compte des k-uplets sans un seul nombre premier (le 2 est le facteur du nombre premier 2).
//
// Méthode : si D est l'ensemble des nombres premiers qui divisent les membres remplacés,
//     L_Q^A = Σ_d μ(d) Π_{p | d} (1 + β_p) · Σ_{e ≤ Q/d, e premier à d} Π_{p | e} β_p,
// d parcourant les produits de nombres premiers distincts de D ; la somme intérieure est lue dans une table, une par « type »
// (les β_p des petits nombres premiers ; β_p = (k − j)/(p − k) pour tous les autres).
//
// Compilation : gcc -O3 -march=native -fopenmp crible_etages.c -o crible_etages -lm
// Usage : ./crible_etages 5e8 grille.bin seuils.txt motifs_poids.txt sortie.bin [0] [depuis=N0] [suite]
//   depuis=N0 : ne commencer qu'à l'entier N0 (un multiple de fils × 131 072), les cumuls partant de zéro ; les points de la
//   grille avant N0 ne sont pas écrits (sortie.bin.txt dit lequel est le premier). Utile pour une tranche haute seule : une
//   constante ajoutée aux cumuls ne change rien aux mesures.
//   suite : reprendre un calcul arrêté à N' et le pousser jusqu'à N ; l'état est relu dans sortie.bin.etat, écrit à la fin de
//   chaque passe, et la suite est ajoutée à sortie.bin. Pour ne perdre aucun point, N' + 1 doit être un multiple de fils × 131 072.
//   motifs_poids.txt : une ligne par motif, « k h_1 … h_k » suivi des 2^k − 2 facteurs S(H)/S(H_A), pour A = 1, 2, …, 2^k − 2
//   (A lu en binaire : le bit i dit si le membre i est gardé). Écrit par « python3 etages.py poids ».
// Sortie, pour chaque point de la grille (float64), P motifs et K seuils :
//   tous les étages : pour chaque motif, X_1, …, X_{k−1} (K nombres chacun) ; puis V (P : Σ Π Λ, les k-uplets eux-mêmes) ; puis ψ.
//   étage 0 : X_0 (P × K).
// Le fichier sortie.bin.txt rappelle cet ordre. Analyse : etages.py.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <omp.h>

#define LSPAN 17
#define SPAN (1ull << LSPAN)       // entiers par segment
#define M (SPAN / 2)               // impairs par segment
#define AV 30                      // rangées d'avance : écarts ≤ 60
#define MM (M + AV + 2)
#define NF 11
#define KMAXS 64
#define NPMAX 64                   // motifs
#define NTMAX 1024                 // types
#define NSP 9                      // petits nombres premiers : ceux qui peuvent diviser une différence ≤ 60
#define CAP 65536                  // produits de diviseurs par évaluation
static const int SP[NSP] = {3, 5, 7, 11, 13, 17, 19, 23, 29};

typedef struct { uint32_t c; uint32_t f[NF]; } Fac;
typedef struct { int h[4], type[16]; double w[16]; } Motif;             // type[A], w[A] : pour l'ensemble A des membres gardés
typedef struct { int num[NSP], den[NSP], gnum; uint16_t exclus; double *W, *base; } Type;     // β_p = num/den pour les petits p (0 : exclu)
typedef struct { Fac *F; double *lam, *acc, *snap; uint32_t *pm, *prod; size_t nsnap, cap; } Etat;

static int K, KP, NP, NT, KM, FULL, ZERO, NV, NB;                       // KM : k ; NB : blocs de KP accumulateurs par motif
static double B[KMAXS];
static uint32_t QMAX, *prem; static double *invp; static int nprem;
static uint32_t *off; static uint8_t *kmn;       // par diviseur d : sa place dans les tables, et le premier seuil ≥ d
static uint64_t TOT; static size_t NA;
static Motif mot[NPMAX]; static Type typ[NTMAX];

static inline int rang(uint32_t p) { for (int s = 0; s < NSP; s++) if ((uint32_t)SP[s] == p) return s; return -1; }

static double beta(const Type *t, uint32_t p) {
    int s = rang(p);
    if (s >= 0) return t->den[s] ? (double)t->num[s] / (double)t->den[s] : 0.0;
    return (double)t->gnum / (double)((int)p - KM);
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
    double *s = E->snap + E->nsnap * NV; int nb = NP * NB;
    for (int b = 0; b < nb; b++) memcpy(s + b * K, E->acc + b * KP, K * 8);
    if (NV > nb * K) memcpy(s + nb * K, E->acc + nb * KP, (NV - nb * K) * 8);
    E->nsnap++;
}

// L_Q^A pour tous les seuils : les membres remplacés sont les impairs d'indices id[0..nr−1] du segment. On forme les produits
// d ≤ QMAX des nombres premiers (non exclus) qui divisent l'un d'eux ; un petit nombre premier qui en divise deux ne compte qu'une fois.
static inline void poids(const Etat *E, const Type *T, const size_t *id, int nr, double *restrict Lv) {
    uint32_t *restrict dv = E->prod; int n = 1; dv[0] = 1; uint16_t vus = 0;
    for (int r = 0; r < nr; r++) {
        const Fac *f = &E->F[id[r]]; uint16_t non = (uint16_t)(T->exclus | vus), ici = 0;
        for (uint32_t a = 0; a < f->c; a++) {
            uint64_t p = f->f[a]; if (p > QMAX) break;
            if (p <= 29) { int s = rang((uint32_t)p); if (s >= 0) { ici |= (uint16_t)(1u << s); if (non >> s & 1) continue; } }
            int cur = n;
            for (int b = 0; b < cur; b++) { uint64_t v = (uint64_t)dv[b] * p; if (v <= QMAX) { if (n == CAP) { fprintf(stderr, "trop de diviseurs\n"); exit(6); } dv[n++] = (uint32_t)v; } }
        }
        vus |= ici;
    }
    memcpy(Lv, T->base, KP * 8);
    for (int i = 1; i < n; i++) {
        uint32_t d = dv[i]; int k0 = kmn[d]; const double *restrict w = T->W + off[d]; double *restrict dst = Lv + k0;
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
    for (size_t i = 0; i < MM; i++) E->lam[i] = lambda(lo + 1 + 2 * i, &F[i]);
    uint32_t bits = 0;                                                  // bit t de pm[c] : l'impair d'indice c + t est une puissance de nombre premier
    for (size_t i = MM; i-- > 0; ) { bits = (bits << 1) | (E->lam[i] != 0.0); E->pm[i] = bits; }
    double *acc = E->acc, Lv[KMAXS]; memset(acc, 0, NA * 8);
    double *accV = acc + (size_t)NP * NB * KP, *psi = accV + NP;
    size_t gj = g0; E->nsnap = 0;
    for (size_t c = 0; c < M; c++) {
        uint64_t n = lo + 1 + 2 * c;
        while (gj < g1 && (uint64_t)X[gj] < n) { copie(E); gj++; }
        if (ZERO) {                                                         // étage 0 : tous les entiers impairs, tous les membres remplacés
            for (int p = 0; p < NP; p++) {
                const Motif *mo = &mot[p]; size_t id[4]; for (int i = 0; i < KM; i++) id[i] = c + mo->h[i] / 2;
                poids(E, &typ[mo->type[0]], id, KM, Lv);
                double *restrict sX = acc + (size_t)p * KP;
                for (int q = 0; q < KP; q++) sX[q] += Lv[q];
            }
            continue;
        }
        uint32_t pmc = E->pm[c]; *psi += E->lam[c];
        if (!pmc) continue;
        for (int p = 0; p < NP; p++) {
            const Motif *mo = &mot[p]; int pmask = 0; size_t id[4];
            for (int i = 0; i < KM; i++) { id[i] = c + mo->h[i] / 2; pmask |= (int)(pmc >> (mo->h[i] / 2) & 1) << i; }
            if (!pmask) continue;
            for (int A = pmask; A; A = (A - 1) & pmask) {                   // A : les membres gardés, tous premiers
                double ll = 1.0; size_t ir[4]; int nr = 0, j = 0;
                for (int i = 0; i < KM; i++) { if (A >> i & 1) { ll *= E->lam[id[i]]; j++; } else ir[nr++] = id[i]; }
                if (A == FULL) { accV[p] += ll; continue; }
                poids(E, &typ[mo->type[A]], ir, nr, Lv);
                double *restrict sX = acc + ((size_t)p * NB + (j - 1)) * KP, w = ll * mo->w[A];
                for (int q = 0; q < KP; q++) sX[q] += w * Lv[q];
            }
        }
    }
    while (gj < g1) { copie(E); gj++; }
}

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage : %s N grille.bin seuils.txt motifs_poids.txt sortie.bin [0]\n", argv[0]); return 1; }
    uint64_t N = (uint64_t)strtod(argv[1], NULL); double t0 = omp_get_wtime();
    int SUITE = 0; uint64_t depuis = 0; ZERO = 0;
    for (int a = 6; a < argc; a++) {
        if (!strcmp(argv[a], "0")) ZERO = 1;
        else if (!strcmp(argv[a], "suite")) SUITE = 1;
        else if (!strncmp(argv[a], "depuis=", 7)) depuis = (uint64_t)strtod(argv[a] + 7, NULL);
        else { fprintf(stderr, "argument inconnu : %s\n", argv[a]); return 1; }
    }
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
    // les motifs, leurs facteurs S(H)/S(H_A), et leurs types
    FILE *fm = fopen(argv[4], "r"); if (!fm) { perror(argv[4]); return 2; }
    char ligne[2048]; NP = 0; NT = 0; KM = 0;
    while (fgets(ligne, sizeof ligne, fm) && NP < NPMAX) {
        double x[32]; int nx = 0; char *s = ligne, *e;
        while (nx < 32) { double w = strtod(s, &e); if (e == s) break; x[nx++] = w; s = e; }
        if (nx < 1) continue;
        int k = (int)x[0]; if (k < 2 || k > 4 || nx != 1 + k + (1 << k) - 2) { fprintf(stderr, "ligne refusée : %s", ligne); return 3; }
        if (KM && k != KM) { fprintf(stderr, "tous les motifs doivent avoir le même nombre de membres\n"); return 3; }
        KM = k; FULL = (1 << k) - 1; Motif *mo = &mot[NP];
        for (int i = 0; i < k; i++) { mo->h[i] = (int)x[1 + i]; if (mo->h[i] % 2 || mo->h[i] > 2 * AV || (i == 0 ? mo->h[0] != 0 : mo->h[i] <= mo->h[i - 1])) { fprintf(stderr, "motif refusé : %s", ligne); return 3; } }
        for (int A = 1; A < FULL; A++) mo->w[A] = x[k + A];
        for (int A = (ZERO ? 0 : 1); A < (ZERO ? 1 : FULL); A++) {
            Type ty; memset(&ty, 0, sizeof ty); ty.gnum = k - __builtin_popcount(A);
            for (int s2 = 0; s2 < NSP; s2++) {
                int p = SP[s2], nu = 0, nuA = 0;
                for (int i = 0; i < k; i++) {
                    int neuf = 1, neufA = 1;
                    for (int j = 0; j < i; j++) { if (mo->h[j] % p == mo->h[i] % p) { neuf = 0; if (A >> j & 1) neufA = 0; } }
                    nu += neuf; if (A >> i & 1) nuA += neufA;
                }
                if (nu >= p) { fprintf(stderr, "motif non admissible : %s", ligne); return 3; }
                if (nu == nuA) ty.exclus |= (uint16_t)(1u << s2); else { ty.num[s2] = nu - nuA; ty.den[s2] = p - nu; }
            }
            int t = 0; while (t < NT && (typ[t].gnum != ty.gnum || memcmp(typ[t].num, ty.num, sizeof ty.num) || memcmp(typ[t].den, ty.den, sizeof ty.den))) t++;
            if (t == NT) { if (NT == NTMAX) { fprintf(stderr, "trop de types\n"); return 3; } typ[NT++] = ty; }
            mo->type[A] = t;
        }
        NP++;
    }
    fclose(fm);
    if (NP == 0) { fprintf(stderr, "aucun motif dans %s\n", argv[4]); return 3; }
    tables();
    uint64_t pmax = (uint64_t)sqrt((double)(N + 4 * SPAN)) + 2; if (pmax < QMAX) pmax = QMAX;
    uint8_t *cr = calloc(pmax + 1, 1); nprem = 0;
    for (uint64_t i = 2; i * i <= pmax; i++) if (!cr[i]) for (uint64_t j = i * i; j <= pmax; j += i) cr[j] = 1;
    for (uint64_t i = 3; i <= pmax; i += 2) if (!cr[i]) nprem++;
    prem = malloc(4 * (size_t)nprem); invp = malloc(8 * (size_t)nprem); nprem = 0;
    for (uint64_t i = 3; i <= pmax; i += 2) if (!cr[i]) { prem[nprem] = (uint32_t)i; invp[nprem++] = 1.0 / (double)i; }
    free(cr);
    int T = omp_get_max_threads(); NB = ZERO ? 1 : KM - 1; NV = ZERO ? NP * K : NP * NB * K + NP + 1; NA = (size_t)NP * NB * KP + NP + 1;
    if (T > 64) { T = 64; omp_set_num_threads(T); }
    Etat *E = calloc(T, sizeof(Etat));
    for (int t = 0; t < T; t++) { E[t].F = malloc(MM * sizeof(Fac)); E[t].lam = malloc(MM * 8); E[t].acc = malloc(NA * 8); E[t].pm = malloc(MM * 4); E[t].prod = malloc(CAP * 4); }
    double *cum = calloc(NA, 8), *lg = malloc(NV * 8); size_t ecrits = 0; double suivant = 0.1, sec0 = 0.0; int nb = NP * NB;
    char etat[4096]; snprintf(etat, sizeof etat, "%s.etat", argv[5]);
    uint64_t debut = depuis, premier = 0, deja = 0, bloc = (uint64_t)T * SPAN;
    if (SUITE) {                                                        // on reprend là où la passe précédente s'est arrêtée
        FILE *fe = fopen(etat, "rb"); uint64_t e[3];
        if (!fe || fread(e, 8, 3, fe) != 3 || fread(&sec0, 8, 1, fe) != 1 || fread(cum, 8, NA, fe) != NA) { fprintf(stderr, "état illisible : %s\n", etat); return 2; }
        fclose(fe); debut = e[0]; premier = e[1]; deja = e[2];
    }
    if (debut % bloc) { fprintf(stderr, "le début (%llu) doit être un multiple de %llu\n", (unsigned long long)debut, (unsigned long long)bloc); return 3; }
    size_t gdeb = 0; while (gdeb < G && (uint64_t)X[gdeb] < debut) gdeb++;
    if (!SUITE) premier = gdeb;
    else if (gdeb != premier + deja) { fprintf(stderr, "reprise incohérente : des points de la grille seraient perdus (la passe précédente doit finir sur un multiple de %llu, moins un)\n", (unsigned long long)bloc); return 3; }
    FILE *fo = fopen(argv[5], SUITE ? "ab" : "wb"); if (!fo) { perror(argv[5]); return 2; }
    fprintf(stderr, "%s, k = %d, de %.4g à %.4g, %zu points, %d motifs, %d seuils jusqu'à %u, %d premiers pour le crible, %d fils\n", ZERO ? "étage 0" : "tous les étages", KM, (double)debut, (double)N, G - gdeb, NP, K, QMAX, nprem, T);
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
            for (size_t s = 0; s < E[t].nsnap; s++) {
                const double *sn = E[t].snap + s * NV; double x = (double)X[g0[t] + s];
                for (int b = 0; b < nb; b++) for (int k = 0; k < K; k++) lg[b * K + k] = cum[b * KP + k] + sn[b * K + k];
                for (int i = nb * K; i < NV; i++) lg[i] = cum[nb * KP + (i - nb * K)] + sn[i];
                if (!ZERO) lg[NV - 1] += log(2.0) * floor(log2(x) + 1e-12);                                    // les puissances de 2 dans ψ
                if (fwrite(lg, 8, NV, fo) != (size_t)NV) { perror("écriture"); return 2; }
                ecrits++;
            }
            for (size_t i = 0; i < NA; i++) cum[i] += E[t].acc[i];
        }
        if ((double)(lo0 + T * SPAN - debut) >= suivant * (double)(N - debut)) { fprintf(stderr, "  %3.0f %%  %.0f s\n", 100 * suivant, omp_get_wtime() - t0); suivant += 0.1; }
    }
    fclose(fo);
    double sec = sec0 + omp_get_wtime() - t0;
    FILE *fe = fopen(etat, "wb"); uint64_t e[3] = {lo0, premier, deja + ecrits};                // l'état, pour une reprise éventuelle
    if (!fe || fwrite(e, 8, 3, fe) != 3 || fwrite(&sec, 8, 1, fe) != 1 || fwrite(cum, 8, NA, fe) != NA) { perror(etat); return 2; }
    fclose(fe);
    char nom[4096]; snprintf(nom, sizeof nom, "%s.txt", argv[5]); FILE *ft = fopen(nom, "w");
    fprintf(ft, "N %.0f\nk %d\netage %s\npremier_point %llu\npoints %llu\nnombres_par_point %d\nseuils", (double)N, KM, ZERO ? "0" : "tous", (unsigned long long)premier, (unsigned long long)(deja + ecrits), NV);
    for (int k = 0; k < K; k++) fprintf(ft, " %.0f", B[k]);
    fprintf(ft, "\nmotifs");
    for (int p = 0; p < NP; p++) { fprintf(ft, " %d", mot[p].h[0]); for (int i = 1; i < KM; i++) fprintf(ft, ",%d", mot[p].h[i]); }
    if (ZERO) fprintf(ft, "\nordre X0(%d motifs x %d seuils)\nsecondes %.0f\n", NP, K, sec);
    else fprintf(ft, "\nordre X(%d motifs x %d étages x %d seuils) V(%d) psi\nsecondes %.0f\n", NP, NB, K, NP, sec);
    fclose(ft);
    fprintf(stderr, "%zu points écrits en %.1f s\n", ecrits, sec - sec0);
    return ecrits == G - gdeb ? 0 : 5;
}
