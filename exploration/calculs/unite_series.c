/* unite_series.c : les sommes de séries singulières dont a besoin le calcul d'après Hardy et Littlewood, faites au fil de l'eau.
 *
 * unite_modele.py et unite_motifs_modele.py calculent la variance prévue d'un compte de paires, de triplets ou de quadruplets
 * sur la route de 0 à x. Ils gardent en mémoire un tableau aussi long que la route et passent par des transformées de Fourier :
 * ils s'arrêtent vers x = 10^7,5. Ici on ne garde rien : pour chaque décalage j (jusqu'à 10^11 ou plus) on calcule les séries
 * singulières, et on ne retient que leurs sommes par blocs de j. Les poids, qui varient lentement avec j, sont ajoutés ensuite
 * par unite_limite.py.
 *
 * Un motif est noté par ses écarts au plus grand nombre q : (d_1, ..., d_{k-1}) pour les nombres q - d_{k-1}, ..., q - d_1, q.
 * Pour chaque j pair, trois rapports (chacun vaut 1 en moyenne) :
 *     RN(j) = S(deux exemplaires du motif décalés de j) / S(motif)^2
 *     RC(j) = S(le motif et un nombre de plus, en q + j) / S(motif)              (j positif, puis j négatif)
 *     RM(j) = S({0, j})
 * Série singulière d'un ensemble U de m entiers : produit sur p de (1 - nu_p / p) / (1 - 1/p)^m, nu_p = nombre de restes de U modulo p.
 *
 * La méthode. Au-delà des tout petits nombres premiers et de ceux qui divisent une différence du motif (traités par des tables),
 * le facteur de p ne s'écarte de sa valeur ordinaire que si p divise j - delta, pour une différence delta de deux écarts du motif.
 * Chaque rapport est donc une constante, fois une table périodique, fois un produit de fonctions multiplicatives prises en
 * j - delta : par exemple, pour la paire (q - h, q),  RN(j) = G * table(j) * A(j) * B(j - h) * B(j + h), avec
 * A(n) = produit sur p | n de (p - 2) / (p - 4), B(n) = produit sur p | n de (p - 3) / (p - 4). Un crible par segments calcule ces
 * fonctions pour tous les entiers (il faut tous les diviseurs premiers : après le crible par les p <= racine, ce qui reste est premier).
 * La constante G est un produit infini : on le fait jusqu'à 10^9, et le reste est estimé par une intégrale (erreur : 10^-15).
 *
 * Sorties (binaires) :
 *     <sortie>.blocs  : pour chaque bloc [E, E'[ de j : E, E', puis pour RM et, par motif, RN, RC(j > 0), RC(j < 0), les trois sommes
 *                       de (R(j) - 1) * theta^n, n = 0, 1, 2, theta = (j - E) / (E' - E), sur tous les j du bloc (pairs et impairs) ;
 *     <sortie>.points : pour les j des zones où il faut le détail (j <= 4096, et les 2048 derniers avant chaque jalon x) :
 *                       j, RM(j), puis par motif RN(j), RC(j), RC(-j).
 * Les jalons x sont ceux des autres programmes : 10^5,5, 10^6, 10^6,5, ... arrondis au multiple de 128. Les blocs : 200 par décade,
 * plus des blocs de plus en plus fins juste avant chaque jalon (là, le poids varie vite).
 *
 * usage : gcc -O3 -march=native -o unite_series unite_series.c -lm
 *         ./unite_series k Jmax part nparts sortie motif [motif ...]        motif : 2   ou   4,6   ou   2,6,8  (tous de k nombres)
 *         exemple : ./unite_series 2 100000000000 0 2 paires_0 2 4 6   (et la part 1 en même temps, sur un autre cœur)
 *
 * HONNÊTETÉ : ce programme ne fait qu'une somme, sans approximation autre que l'arrondi et le reste du produit infini. Ce qu'on en
 * tire repose sur la conjecture de Hardy et Littlewood, employée bien au-delà de ce qu'on sait ; rien ici ne touche à Riemann.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>

typedef uint64_t u64;
typedef int64_t i64;
#define KMAX 4
#define MAXDEL (2 * KMAX * KMAX)
#define MAXEXC 128
#define LSEG 16384
#define J0 4096
#define TZ 2048
#define BORNE_PRODUIT 1e9

typedef struct {
    int d[KMAX];                                   /* d[0] = 0 */
    int ndel, del[MAXDEL], mul[MAXDEL];            /* différences non nulles delta = d_l - d_i, et combien de fois chacune */
    int nexc, exc[MAXEXC];                         /* nombres premiers >= p0 que le produit de fonctions multiplicatives ne traite pas bien */
    double *cN[MAXEXC], *cCp[MAXEXC], *cCm[MAXEXC];/* leurs tables de correction, rangées par m modulo p (j = 2m, ou j = -2m) */
    double *tN, *tCp, *tCm;                        /* tables des petits nombres premiers (< p0), rangées par m modulo q0 */
    double GN, GC;
    long double aN[3], aCp[3], aCm[3];
} motif_t;

static int k, npat, p0, q0, PAD, nar;
static motif_t *MO;
static double *tM, GM;
static long double aM[3];
static double *buf[KMAX + 2];                      /* A, B_1 .. B_{k-1}, C, D : fonctions multiplicatives sur m (n = 2m) */
static double na[KMAX + 2], nb[KMAX + 2];          /* facteur de p dans la fonction a : (p - na) / (p - nb) */
static u64 *prod;
static i64 base;                                   /* buf[a][m - base] */
static int nbp; static u64 *bp, *nxt1, *nxt2; static double *fac[KMAX + 2];

static int distincts(const int *v, int n) {
    int c = 0;
    for (int i = 0; i < n; i++) { int vu = 0; for (int j = 0; j < i; j++) if (v[j] == v[i]) vu = 1; c += !vu; }
    return c;
}
static int mod(i64 a, int p) { int r = (int)(a % p); return r < 0 ? r + p : r; }

/* les vrais facteurs locaux, par dénombrement */
static double vraiN(const motif_t *M, int p, int r) {
    int v[2 * KMAX];
    for (int i = 0; i < k; i++) { v[i] = mod(-M->d[i], p); v[k + i] = mod(r - M->d[i], p); }
    int n1 = distincts(v, k), n2 = distincts(v, 2 * k);
    if (n1 == p) { fprintf(stderr, "motif impossible modulo %d\n", p); exit(1); }
    return n2 == p ? 0.0 : (1.0 - (double)n2 / p) / ((1.0 - (double)n1 / p) * (1.0 - (double)n1 / p));
}
static double vraiC(const motif_t *M, int p, int r) {
    int v[KMAX + 1];
    for (int i = 0; i < k; i++) v[i] = mod(-M->d[i], p);
    v[k] = mod(r, p);
    int n1 = distincts(v, k), n2 = distincts(v, k + 1);
    return n2 == p ? 0.0 : (1.0 - (double)n2 / p) / ((1.0 - (double)n1 / p) * (1.0 - 1.0 / p));
}
static double vraiM(int p, int r) {
    int n2 = (r % p == 0) ? 1 : 2;
    return n2 == p ? 0.0 : (1.0 - (double)n2 / p) / ((1.0 - 1.0 / p) * (1.0 - 1.0 / p));
}
/* ce que donne le produit des fonctions multiplicatives pour le nombre premier p >= p0 (sans le facteur ordinaire) */
static double prodN(const motif_t *M, int p, int r) {
    double f = (mod(r, p) == 0) ? (double)(p - k) / (p - 2 * k) : 1.0;
    for (int z = 0; z < M->ndel; z++) if (mod(r - M->del[z], p) == 0) f *= (double)(p - 2 * k + M->mul[z]) / (p - 2 * k);
    return f;
}
static double prodC(const motif_t *M, int p, int r) {
    double f = 1.0;
    for (int i = 0; i < k; i++) if (mod(r + M->d[i], p) == 0) f *= (double)(p - k) / (p - k - 1);
    return f;
}
static double ordN(int p) { return 1.0 - (double)k * k / ((double)(p - k) * (p - k)); }
static double ordC(int p) { return 1.0 - (double)k / ((double)(p - k) * (p - 1)); }

static int est_premier(int n) { if (n < 2) return 0; for (int i = 2; i * i <= n; i++) if (n % i == 0) return 0; return 1; }

/* les trois produits infinis sur p >= p0 : somme des logarithmes jusqu'à X, puis le reste */
static void constantes(double X, long double *sN, long double *sC, long double *sM) {
    u64 lim = (u64)X; int r = (int)sqrt(X) + 2;
    char *petit = calloc(r + 1, 1); int np = 0; int *pp = malloc(sizeof(int) * (r / 2 + 10));
    for (int i = 2; i <= r; i++) if (!petit[i]) { pp[np++] = i; for (i64 j = (i64)i * i; j <= r; j += i) petit[j] = 1; }
    const int S = 1 << 20; char *seg = malloc(S);
    long double a = 0, b = 0, c = 0, c3 = 0; u64 n = 0;
    for (u64 lo = 3; lo <= lim; lo += 2 * (u64)S) {                    /* seg[i] : le nombre impair lo + 2i */
        memset(seg, 0, S);
        for (int t = 1; t < np; t++) {
            u64 p = pp[t]; if (p * p > lo + 2 * (u64)S) break;
            u64 x = (lo + p - 1) / p * p; if (x < p * p) x = p * p; if (!(x & 1)) x += p;
            for (u64 i = (x - lo) / 2; i < (u64)S; i += p) seg[i] = 1;
        }
        for (int i = 0; i < S; i++) if (!seg[i]) {
            u64 p = lo + 2 * (u64)i; if (p > lim) break;
            n++;
            double m1 = 1.0 / ((double)(p - 1) * (double)(p - 1));
            if (p >= (u64)p0) {
                a += log1p(-(double)k * k / ((double)(p - k) * (double)(p - k)));
                b += log1p(-(double)k / ((double)(p - k) * (double)(p - 1)));
                c += log1p(-m1);
            }
            c3 += log1p(-m1);
        }
    }
    double z = log(X), terme = 1.0, serie = 0.0;
    for (int i = 0; i <= 14; i++) { serie += terme; terme *= -(i + 1) / z; }
    long double T2 = serie / (X * z);                                   /* somme des 1/p^2 pour p > X : intégrale de dt / (t^2 ln t) */
    *sN = a - (long double)k * k * T2; *sC = b - (long double)k * T2; *sM = c - T2;
    fprintf(stderr, "produits infinis : %llu nombres premiers impairs jusqu'à %.0f ; reste %.3Le ; contrôle : constante des jumeaux %.18Lf (attendu 0,660161815846869573)\n",
            (unsigned long long)n, X, T2, expl(c3 - T2));
    free(petit); free(pp); free(seg);
}

static void prepare_motif(motif_t *M, long double sN, long double sC) {
    int diam = 0;
    for (int i = 0; i < k; i++) if (M->d[i] > diam) diam = M->d[i];
    M->ndel = 0;
    for (int i = 0; i < k; i++) for (int l = 0; l < k; l++) {
        int de = M->d[l] - M->d[i]; if (de == 0) continue;
        int z; for (z = 0; z < M->ndel; z++) if (M->del[z] == de) break;
        if (z == M->ndel) { M->del[z] = de; M->mul[z] = 0; M->ndel++; }
        M->mul[z]++;
    }
    /* petits nombres premiers */
    M->tN = malloc(sizeof(double) * q0); M->tCp = malloc(sizeof(double) * q0); M->tCm = malloc(sizeof(double) * q0);
    for (int mm = 0; mm < q0; mm++) {
        double a = 1, b = 1, c = 1;
        for (int p = 2; p < p0; p++) if (est_premier(p)) { a *= vraiN(M, p, mod(2 * mm, p)); b *= vraiC(M, p, mod(2 * mm, p)); c *= vraiC(M, p, mod(-2 * mm, p)); }
        M->tN[mm] = a; M->tCp[mm] = b; M->tCm[mm] = c;
    }
    /* nombres premiers d'exception : ceux où le produit des fonctions multiplicatives ne redonne pas le vrai facteur */
    M->nexc = 0; long double gN = sN, gC = sC;
    for (int p = p0; p <= 2 * diam + 1; p++) if (est_premier(p)) {
        int ex = 0;
        for (int r = 0; r < p && !ex; r++)
            if (fabs(vraiN(M, p, r) - ordN(p) * prodN(M, p, r)) > 1e-13 || fabs(vraiC(M, p, r) - ordC(p) * prodC(M, p, r)) > 1e-13) ex = 1;
        if (!ex) continue;
        if (M->nexc == MAXEXC) { fprintf(stderr, "trop de nombres premiers d'exception\n"); exit(1); }
        int e = M->nexc++; M->exc[e] = p;
        M->cN[e] = malloc(sizeof(double) * p); M->cCp[e] = malloc(sizeof(double) * p); M->cCm[e] = malloc(sizeof(double) * p);
        for (int mr = 0; mr < p; mr++) {
            int r = mod(2 * mr, p), rm = mod(-2 * mr, p);
            M->cN[e][mr] = vraiN(M, p, r) / prodN(M, p, r);
            M->cCp[e][mr] = vraiC(M, p, r) / prodC(M, p, r);
            M->cCm[e][mr] = vraiC(M, p, rm) / prodC(M, p, rm);
        }
        gN -= logl((long double)ordN(p)); gC -= logl((long double)ordC(p));
    }
    M->GN = (double)expl(gN); M->GC = (double)expl(gC);
}

/* le crible : remplit les fonctions multiplicatives pour m dans [s, s + LSEG[, aux cases 2 PAD + (m - s) */
static void crible_segment(i64 s, i64 mmax) {
    const int off = 2 * PAD; u64 fin = (u64)s + LSEG;
    for (int i = 0; i < LSEG; i++) prod[i] = 1;
    for (int a = 0; a < nar; a++) for (int i = 0; i < LSEG; i++) buf[a][off + i] = 1.0;
    for (int t = 0; t < nbp; t++) {
        u64 p = bp[t], x = nxt1[t];
        if (p >= (u64)p0) {
            for (; x < fin; x += p) {
                u64 i = x - (u64)s; prod[i] *= p;
                for (int a = 0; a < nar; a++) buf[a][off + i] *= fac[a][t];
            }
        } else for (; x < fin; x += p) prod[x - (u64)s] *= p;
        nxt1[t] = x;
        u64 p2 = p * p;
        for (x = nxt2[t]; x < fin; x += p2) prod[x - (u64)s] *= p;
        nxt2[t] = x;
        if (p2 <= (u64)mmax / p) {                                     /* puissances p^3 et au-delà */
            u64 q = p2 * p;
            for (;;) {
                u64 y = ((u64)s + q - 1) / q * q; if (y == 0) y = q;
                for (; y < fin; y += q) prod[y - (u64)s] *= p;
                if (q > (u64)mmax / p) break;
                q *= p;
            }
        }
    }
    static double inv[LSEG];                                           /* 1 / c s'il reste un grand nombre premier c, 0 sinon */
    for (int i = 0; i < LSEG; i++) { u64 m = (u64)s + i; inv[i] = (prod[i] != m) ? (double)prod[i] / (double)m : 0.0; }
    if (s == 0) inv[0] = 0.0;
    for (int a = 0; a < nar; a++) {
        const double x = na[a], y = nb[a]; double *restrict v = buf[a] + off;
        for (int i = 0; i < LSEG; i++) v[i] *= (1.0 - x * inv[i]) / (1.0 - y * inv[i]);      /* (c - na) / (c - nb) */
    }
}

#define ARR(a, m) buf[a][(m) - base]

static inline double val_M(i64 m) { return GM * tM[m % q0] * ARR(k + 1, m); }
static double val_N(const motif_t *M, i64 m) {
    double v = M->tN[m % q0]; if (v == 0.0) return 0.0;
    v *= ARR(0, m);
    for (int z = 0; z < M->ndel; z++) v *= ARR(M->mul[z], m - M->del[z] / 2);
    for (int e = 0; e < M->nexc; e++) v *= M->cN[e][m % M->exc[e]];
    return M->GN * v;
}
static double val_C(const motif_t *M, i64 m, int signe) {
    double v = (signe > 0 ? M->tCp : M->tCm)[m % q0]; if (v == 0.0) return 0.0;
    for (int i = 0; i < k; i++) v *= ARR(k, signe > 0 ? m + M->d[i] / 2 : m - M->d[i] / 2);
    for (int e = 0; e < M->nexc; e++) v *= (signe > 0 ? M->cCp : M->cCm)[e][m % M->exc[e]];
    return M->GC * v;
}

/* sommes locales de v, v i, v i^2 (i = j - 2 ma) sur m dans [ma, mc[, ajoutées aux moments du bloc */
static void ajoute(long double *acc, double s0, double s1, double s2, long double th0, long double W) {
    acc[0] += s0;
    acc[1] += th0 * s0 + (long double)s1 / W;
    acc[2] += th0 * th0 * s0 + 2 * th0 * (long double)s1 / W + (long double)s2 / (W * W);
}

static void traite(i64 ma, i64 mc, i64 E, i64 Ep) {
    long double W = (long double)(Ep - E), th0 = (long double)(2 * ma - E) / W;
    int re[MAXEXC];
    {   /* RM */
        const double *D = buf[k + 1] - base; double s0 = 0, s1 = 0, s2 = 0; int mm = (int)(ma % q0);
        for (i64 m = ma; m < mc; m++) {
            double t = tM[mm];
            if (t != 0.0) { double v = t * D[m], x = (double)(2 * (m - ma)); s0 += v; s1 += v * x; s2 += v * x * x; }
            if (++mm == q0) mm = 0;
        }
        ajoute(aM, GM * s0, GM * s1, GM * s2, th0, W);
    }
    for (int n = 0; n < npat; n++) {
        motif_t *M = &MO[n]; const int ne = M->nexc, nd = M->ndel;
        const double *A = buf[0] - base, *C = buf[k] - base; const double *Bz[MAXDEL]; i64 dh[MAXDEL], dd[KMAX];
        for (int z = 0; z < nd; z++) { Bz[z] = buf[M->mul[z]] - base; dh[z] = M->del[z] / 2; }
        for (int i = 0; i < k; i++) dd[i] = M->d[i] / 2;
        double s0 = 0, s1 = 0, s2 = 0, u0 = 0, u1 = 0, u2 = 0, w0 = 0, w1 = 0, w2 = 0; int mm = (int)(ma % q0);
        for (int e = 0; e < ne; e++) re[e] = (int)(ma % M->exc[e]);
        for (i64 m = ma; m < mc; m++) {
            double x = (double)(2 * (m - ma));
            double t = M->tN[mm];
            if (t != 0.0) {
                double v = t * A[m];
                for (int z = 0; z < nd; z++) v *= Bz[z][m - dh[z]];
                for (int e = 0; e < ne; e++) v *= M->cN[e][re[e]];
                s0 += v; s1 += v * x; s2 += v * x * x;
            }
            t = M->tCp[mm];
            if (t != 0.0) {
                double v = t;
                for (int i = 0; i < k; i++) v *= C[m + dd[i]];
                for (int e = 0; e < ne; e++) v *= M->cCp[e][re[e]];
                u0 += v; u1 += v * x; u2 += v * x * x;
            }
            t = M->tCm[mm];
            if (t != 0.0) {
                double v = t;
                for (int i = 0; i < k; i++) v *= C[m - dd[i]];
                for (int e = 0; e < ne; e++) v *= M->cCm[e][re[e]];
                w0 += v; w1 += v * x; w2 += v * x * x;
            }
            if (++mm == q0) mm = 0;
            for (int e = 0; e < ne; e++) if (++re[e] == M->exc[e]) re[e] = 0;
        }
        ajoute(M->aN, M->GN * s0, M->GN * s1, M->GN * s2, th0, W);
        ajoute(M->aCp, M->GC * u0, M->GC * u1, M->GC * u2, th0, W);
        ajoute(M->aCm, M->GC * w0, M->GC * w1, M->GC * w2, th0, W);
    }
}

static int cmp_i64(const void *a, const void *b) { i64 x = *(const i64 *)a, y = *(const i64 *)b; return x < y ? -1 : x > y; }

int main(int argc, char **argv) {
    if (argc < 7) { fprintf(stderr, "usage : %s k Jmax part nparts sortie motif [motif ...]\n", argv[0]); return 1; }
    k = atoi(argv[1]); i64 Jmax = atoll(argv[2]); int part = atoi(argv[3]), nparts = atoi(argv[4]); const char *sortie = argv[5];
    if (k < 2 || k > KMAX) { fprintf(stderr, "k = 2, 3 ou 4\n"); return 1; }
    npat = argc - 6; MO = calloc(npat, sizeof(motif_t));
    p0 = 2 * k + 1; while (!est_premier(p0)) p0++;
    q0 = 1; for (int p = 3; p < p0; p++) if (est_premier(p)) q0 *= p;
    PAD = 1;
    for (int n = 0; n < npat; n++) {
        char *s = argv[6 + n]; MO[n].d[0] = 0;
        for (int i = 1; i < k; i++) {
            MO[n].d[i] = (int)strtol(s, &s, 10); if (*s == ',') s++;
            if (MO[n].d[i] <= MO[n].d[i - 1] || MO[n].d[i] % 2) { fprintf(stderr, "motif mal écrit : %s\n", argv[6 + n]); return 1; }
        }
        if (MO[n].d[k - 1] / 2 + 1 > PAD) PAD = MO[n].d[k - 1] / 2 + 1;
    }
    if (2 * PAD >= J0) { fprintf(stderr, "motif trop large\n"); return 1; }
    /* les bords des blocs : 1, J0 + 1, 200 par décade, et autour de chaque jalon */
    int ne = 0, cap = 8192; i64 *E = malloc(sizeof(i64) * cap); int nz = 0; i64 zlo[64], zhi[64];
    E[ne++] = 1; E[ne++] = J0 + 1; E[ne++] = Jmax; zlo[nz] = 1; zhi[nz++] = J0 + 1;
    for (int i = 0;; i++) { i64 g = llround(pow(10.0, i / 200.0)); if (g >= Jmax) break; if (g > J0 + 1) E[ne++] = g; }
    for (int n = 11;; n++) {
        i64 x = llrint(pow(10.0, n / 2.0) / 128.0) * 128; if (x > Jmax) break;      /* llrint : arrondi au pair, comme round() en Python */
        E[ne++] = x; zlo[nz] = x - TZ; zhi[nz++] = x;
        for (i64 r = TZ; r < x / 40; r *= 2) E[ne++] = x - r;                          /* des blocs de plus en plus fins vers la fin de la route */
    }
    qsort(E, ne, sizeof(i64), cmp_i64);
    { int w = 1; for (int i = 1; i < ne; i++) if (E[i] != E[w - 1]) E[w++] = E[i]; ne = w; }
    /* la part à faire : des blocs entiers */
    int b0 = 0, b1 = ne - 1;
    if (part > 0) { i64 c = Jmax / nparts * part; b0 = 0; while (b0 < ne - 1 && E[b0] < c) b0++; }
    if (part < nparts - 1) { i64 c = Jmax / nparts * (part + 1); b1 = 0; while (b1 < ne - 1 && E[b1] < c) b1++; }
    if (b0 >= b1) { fprintf(stderr, "part vide\n"); return 0; }
    i64 mdeb = (E[b0] + 1) / 2, mfin = (E[b1] + 1) / 2, mmax = mfin + LSEG + 2 * PAD;
    fprintf(stderr, "k = %d, %d motif(s), p0 = %d, q0 = %d ; part %d/%d : blocs %d à %d, j de %lld à %lld\n", k, npat, p0, q0, part, nparts, b0, b1, (long long)E[b0], (long long)E[b1]);
    /* constantes et tables */
    long double sN, sC, sM; constantes(BORNE_PRODUIT, &sN, &sC, &sM);
    GM = (double)expl(sM);
    tM = malloc(sizeof(double) * q0);
    for (int mm = 0; mm < q0; mm++) { double c = 1; for (int p = 2; p < p0; p++) if (est_premier(p)) c *= vraiM(p, mod(2 * mm, p)); tM[mm] = c; }
    for (int n = 0; n < npat; n++) {
        prepare_motif(&MO[n], sN, sC);
        fprintf(stderr, "motif %s : %d différences, exceptions :", argv[6 + n], MO[n].ndel);
        for (int e = 0; e < MO[n].nexc; e++) fprintf(stderr, " %d", MO[n].exc[e]);
        fprintf(stderr, " ; constantes %.17g %.17g\n", MO[n].GN, MO[n].GC);
    }
    /* fonctions multiplicatives : A, B_1..B_{k-1}, C, D */
    nar = k + 2;
    na[0] = k; nb[0] = 2 * k;
    for (int r = 1; r < k; r++) { na[r] = 2 * k - r; nb[r] = 2 * k; }
    na[k] = k; nb[k] = k + 1; na[k + 1] = 1; nb[k + 1] = 2;
    int rac = (int)sqrt((double)mmax) + 2;
    { char *c = calloc(rac + 1, 1); nbp = 0; bp = malloc(sizeof(u64) * (rac / 2 + 10));
      for (int i = 2; i <= rac; i++) if (!c[i]) { bp[nbp++] = i; for (i64 j = (i64)i * i; j <= rac; j += i) c[j] = 1; }
      free(c); }
    nxt1 = malloc(sizeof(u64) * nbp); nxt2 = malloc(sizeof(u64) * nbp);
    for (int a = 0; a < nar; a++) {
        fac[a] = malloc(sizeof(double) * nbp); buf[a] = malloc(sizeof(double) * (LSEG + 2 * PAD));
        for (int t = 0; t < nbp; t++) fac[a][t] = ((double)bp[t] - na[a]) / ((double)bp[t] - nb[a]);
    }
    prod = malloc(sizeof(u64) * LSEG);
    i64 s = mdeb - 2 * PAD; if (s < 0) s = 0;
    for (int t = 0; t < nbp; t++) {
        u64 p = bp[t], p2 = p * p;
        nxt1[t] = ((u64)s + p - 1) / p * p; if (nxt1[t] == 0) nxt1[t] = p;
        nxt2[t] = ((u64)s + p2 - 1) / p2 * p2; if (nxt2[t] == 0) nxt2[t] = p2;
    }
    char nom[1024];
    snprintf(nom, sizeof nom, "%s.blocs", sortie); FILE *fb = fopen(nom, "wb");
    snprintf(nom, sizeof nom, "%s.points", sortie); FILE *fp = fopen(nom, "wb");
    if (!fb || !fp) { perror("sortie"); return 1; }
    int b = b0; int premier = 1; double *ligne = malloc(sizeof(double) * (3 + 9 * npat));
    for (; s < mfin + PAD; s += LSEG) {
        if (!premier) for (int a = 0; a < nar; a++) memmove(buf[a], buf[a] + LSEG, sizeof(double) * 2 * PAD);
        crible_segment(s, mmax);
        base = s - 2 * PAD;
        if (s == 0) for (int a = 0; a < nar; a++) { buf[a][2 * PAD] = 0.0; for (int i = 1; i <= 2 * PAD; i++) buf[a][2 * PAD - i] = buf[a][2 * PAD + i]; }
        premier = 0;
        i64 ma = s - PAD, mb = s + LSEG - PAD;
        if (ma < mdeb) ma = mdeb;
        if (mb > mfin) mb = mfin;
        while (ma < mb) {
            while (b < b1 && (E[b + 1] + 1) / 2 <= ma) {                /* le bloc b est fini : on retire la moyenne (1 pour chaque j) et on écrit */
                long double W = (long double)(E[b + 1] - E[b]);
                long double c[3] = {W, (W - 1) / 2, (W - 1) * (2 * W - 1) / (6 * W)};
                i64 bords[2] = {E[b], E[b + 1]}; fwrite(bords, sizeof(i64), 2, fb);
                int o = 0;
                for (int i = 0; i < 3; i++) { ligne[o++] = (double)(aM[i] - c[i]); aM[i] = 0; }
                for (int n = 0; n < npat; n++) {
                    for (int i = 0; i < 3; i++) { ligne[o++] = (double)(MO[n].aN[i] - c[i]); MO[n].aN[i] = 0; }
                    for (int i = 0; i < 3; i++) { ligne[o++] = (double)(MO[n].aCp[i] - c[i]); MO[n].aCp[i] = 0; }
                    for (int i = 0; i < 3; i++) { ligne[o++] = (double)(MO[n].aCm[i] - c[i]); MO[n].aCm[i] = 0; }
                }
                fwrite(ligne, sizeof(double), o, fb);
                b++;
            }
            if (b >= b1) break;
            i64 mc = (E[b + 1] + 1) / 2; if (mc > mb) mc = mb;
            traite(ma, mc, E[b], E[b + 1]);
            for (int z = 0; z < nz; z++) {                              /* les zones de détail */
                i64 lo = (zlo[z] + 1) / 2, hi = (zhi[z] + 1) / 2;
                if (lo < ma) lo = ma;
                if (hi > mc) hi = mc;
                for (i64 m = lo; m < hi; m++) {
                    i64 j = 2 * m; fwrite(&j, sizeof(i64), 1, fp);
                    int o = 0; ligne[o++] = val_M(m);
                    for (int n = 0; n < npat; n++) { ligne[o++] = val_N(&MO[n], m); ligne[o++] = val_C(&MO[n], m, 1); ligne[o++] = val_C(&MO[n], m, -1); }
                    fwrite(ligne, sizeof(double), o, fp);
                }
            }
            ma = mc;
        }
    }
    /* le dernier bloc de la part */
    while (b < b1) {
        long double W = (long double)(E[b + 1] - E[b]);
        long double c[3] = {W, (W - 1) / 2, (W - 1) * (2 * W - 1) / (6 * W)};
        i64 bords[2] = {E[b], E[b + 1]}; fwrite(bords, sizeof(i64), 2, fb);
        int o = 0;
        for (int i = 0; i < 3; i++) { ligne[o++] = (double)(aM[i] - c[i]); aM[i] = 0; }
        for (int n = 0; n < npat; n++) {
            for (int i = 0; i < 3; i++) { ligne[o++] = (double)(MO[n].aN[i] - c[i]); MO[n].aN[i] = 0; }
            for (int i = 0; i < 3; i++) { ligne[o++] = (double)(MO[n].aCp[i] - c[i]); MO[n].aCp[i] = 0; }
            for (int i = 0; i < 3; i++) { ligne[o++] = (double)(MO[n].aCm[i] - c[i]); MO[n].aCm[i] = 0; }
        }
        fwrite(ligne, sizeof(double), o, fb);
        b++;
    }
    fclose(fb); fclose(fp);
    fprintf(stderr, "fini : part %d/%d\n", part, nparts);
    return 0;
}
