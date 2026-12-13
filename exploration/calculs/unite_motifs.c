/* unite_motifs.c : les comptes de triplets et de quadruplets de nombres premiers, pour des centaines de motifs à la fois.

   À quoi ça sert. La section sur les triplets et les quadruplets compare l'écart d'un compte à la taille qu'aurait un tirage au hasard.
   Pour les paires, cette taille s'est révélée trop large de près du double une fois mesurée sur 500 écarts (unite_ecarts.c). Ici on fait
   la même mesure pour les triplets et les quadruplets : unite_motifs.py fait le reste.

   Les motifs. Un triplet est noté (a, b), avec 0 < a < b pairs : ce sont les trois nombres premiers q - b, q - a, q. Un quadruplet est noté
   (a, b, c) : q - c, q - b, q - a, q. On prend tous les triplets admissibles avec b <= DT et tous les quadruplets admissibles avec c <= DQ ;
   « admissible » veut dire que les nombres ne couvrent pas tous les restes modulo 3 (sinon l'un d'eux est toujours multiple de 3).
   Les triplets (p, p + 2, p + 6) et (p, p + 4, p + 6) des autres sections sont ici (4, 6) et (2, 6) ; les quadruplets (p, p + 2, p + 6, p + 8)
   sont (2, 6, 8).

   Comment. Comme unite_ecarts.c : les impairs sont rangés dans des mots de 64 bits (le mot k porte 128 k + 1, ..., 128 k + 127), et un
   motif est un ET entre le mot et ses copies décalées. Pour aller vite, on fait d'abord, pour chaque a, la liste des mots où il y a une
   paire (q - a, q) : un mot sur quatre environ. Les triplets (a, b) ne sont cherchés que là ; et les quadruplets (a, b, c) seulement dans
   les mots où il y a un triplet (a, b), qui sont rares.

   Les jalons. On donne une liste croissante de multiples de 128 (un par ligne). Pour chaque jalon x, le programme écrit une ligne :
       x  puis, pour chaque motif dans l'ordre de l'en-tête, le nombre de fois où il se présente avec  jalon précédent < q <= x
   (le premier intervalle part de A). Les comptes s'ajoutent d'un morceau à l'autre : aucun état à transmettre.
   Les jalons du calcul du dépôt sont la première colonne de unite_motifs_comptes.txt : 100 par décade de 10^6 à 10^13, plus les bornes
   des 28 morceaux du calcul.

   Les nombres premiers eux-mêmes. Dans un second fichier, pour chaque jalon :
       x  n  s1  s2  s3        n = nombre de nombres premiers impairs p avec  jalon précédent < p <= x ; sk = somme des 1 / ln^k p sur ces p.
   Ces sommes servent à dire où est le centre du nuage (voir unite_motifs.py). En dessous de 2^32 elles sont faites nombre par nombre ;
   au-dessus, mot par mot, la fonction étant prise au milieu d'un bloc de 512 mots et prolongée en ligne droite.

   cc -O3 -march=native -o unite_motifs unite_motifs.c -lm
   ./unite_motifs A B DT DQ jalons.txt comptes.txt premiers.txt       (A, B multiples de 128 ; le dernier jalon doit être B ; DT, DQ <= 126)  */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>

#define NW 32768                     /* mots par segment : 2^21 impairs, 256 Ko */
#define NBITS ((uint64_t)NW * 64)
#define LB 32                        /* mots gardés du segment précédent : de quoi reculer de 2048 rangs (écarts jusqu'à 4096) */
#define BLOC 512                     /* les comptes se font par blocs de 512 mots, qui tiennent dans le cache le plus proche */
#define PERIODE 15015                /* 3 * 5 * 7 * 11 * 13 */

static uint64_t *W;                  /* W[-LB .. NW-1] */
#ifndef SEUIL
#define SEUIL (1ULL << 25)           /* en mots : en dessous de 128 * 2^25 = 2^32, les sommes sur les nombres premiers se font nombre par nombre */
#endif
#define GMAX 64
#define MAXT 2048
#define MAXQ 16384
static int DT, DQ, gmax;
static int nT, nQ;                                   /* nombre de triplets, de quadruplets */
static int Ta[MAXT], Tb[MAXT], Tq0[MAXT], Tq1[MAXT]; /* le triplet t est (Ta, Tb) ; ses quadruplets sont ceux de rang Tq0 .. Tq1 - 1 */
static int Qc[MAXQ];                                 /* le troisième nombre du quadruplet */
static int A0[GMAX + 1], A1[GMAX + 1];               /* les triplets de premier nombre a = 2 g sont ceux de rang A0[g] .. A1[g] - 1 */
static uint64_t accT[MAXT], accQ[MAXQ];
static uint64_t SH[GMAX][BLOC];                      /* SH[g][i] : le mot i du bloc, décalé de g rangs (le bit de q porte alors q - 2 g) */
static uint64_t np_acc;                              /* nombre de premiers de l'intervalle en cours */
static long double s_acc[3];                         /* sommes des 1 / ln^k p de l'intervalle en cours, k = 1, 2, 3 */

static int admissible(const int *t, int n) {         /* les n nombres laissent-ils un reste libre modulo 3 et modulo 5 ? (modulo 2 : ils sont tous pairs) */
    for (int p = 3; p <= 5; p += 2) {
        int vu[5] = {0, 0, 0, 0, 0}, nu = 0;
        for (int i = 0; i < n; i++) if (!vu[t[i] % p]) { vu[t[i] % p] = 1; nu++; }
        if (nu == p) return 0;
    }
    return 1;
}

static void motifs(void) {                           /* la liste des motifs, dans l'ordre : a croissant, puis b, puis c */
    nT = nQ = 0;
    int dmax = DT > DQ ? DT : DQ;
    for (int a = 2; a <= dmax; a += 2) {
        A0[a / 2] = nT;
        for (int b = a + 2; b <= dmax; b += 2) {
            int t3[3] = {0, a, b};
            if (!admissible(t3, 3)) continue;
            int q0 = nQ;
            for (int c = b + 2; c <= DQ; c += 2) { int t4[4] = {0, a, b, c}; if (admissible(t4, 4)) { if (nQ == MAXQ) { nQ++; return; } Qc[nQ++] = c; } }
            if (b > DT && nQ == q0) continue;         /* ni triplet demandé, ni quadruplet à en tirer */
            if (nT == MAXT) { nT++; return; }
            Ta[nT] = a; Tb[nT] = b; Tq0[nT] = q0; Tq1[nT] = nQ; nT++;
        }
        A1[a / 2] = nT;
    }
    gmax = dmax / 2;
}

static void compte(long w0, long w1) {               /* ajoute aux comptes les motifs dont le grand nombre q est dans les mots w0 .. w1 - 1 */
    static uint16_t idx[BLOC], tidx[BLOC];
    static uint64_t val[BLOC], tval[BLOC];
    for (long b0 = w0; b0 < w1; b0 += BLOC) {
        long n = (b0 + BLOC < w1 ? b0 + BLOC : w1) - b0;
        const uint64_t *x = W + b0;
        for (int g = 1; g <= gmax; g++) for (long i = 0; i < n; i++) SH[g][i] = (x[i] << g) | (x[i - 1] >> (64 - g));
        for (int g = 1; g <= gmax; g++) {
            if (A0[g] == A1[g]) continue;
            long nz = 0;                             /* les mots où il y a une paire (q - 2 g, q) */
            for (long i = 0; i < n; i++) { uint64_t v = x[i] & SH[g][i]; idx[nz] = (uint16_t)i; val[nz] = v; nz += (v != 0); }
            for (int t = A0[g]; t < A1[g]; t++) {
                const uint64_t *sb = SH[Tb[t] / 2];
                uint64_t c = 0;
                if (Tq0[t] == Tq1[t]) {
                    for (long m = 0; m < nz; m++) c += (uint64_t)__builtin_popcountll(val[m] & sb[idx[m]]);
                } else {
                    long nt = 0;                     /* les mots où il y a un triplet */
                    for (long m = 0; m < nz; m++) { uint64_t v = val[m] & sb[idx[m]]; c += (uint64_t)__builtin_popcountll(v); tidx[nt] = idx[m]; tval[nt] = v; nt += (v != 0); }
                    for (int q = Tq0[t]; q < Tq1[t]; q++) {
                        const uint64_t *sc = SH[Qc[q] / 2];
                        uint64_t cq = 0;
                        for (long m = 0; m < nt; m++) cq += (uint64_t)__builtin_popcountll(tval[m] & sc[tidx[m]]);
                        accQ[q] += cq;
                    }
                }
                accT[t] += c;
            }
        }
    }
}

static void premiers(long w0, long w1, uint64_t ks) {      /* les premiers des mots w0 .. w1 - 1 (le mot k du segment est le mot ks + k) */
    for (long b0 = w0; b0 < w1; b0 += BLOC) {
        long b1 = b0 + BLOC < w1 ? b0 + BLOC : w1;
        if (ks + (uint64_t)b0 < SEUIL) {                    /* nombre par nombre */
            double s1 = 0, s2 = 0, s3 = 0;
            for (long k = b0; k < b1; k++) {
                uint64_t w = W[k], base = 128 * (ks + (uint64_t)k) + 1;
                np_acc += (uint64_t)__builtin_popcountll(w);
                while (w) { double u = 1.0 / log((double)(base + 2 * (uint64_t)__builtin_ctzll(w))); s1 += u; s2 += u * u; s3 += u * u * u; w &= w - 1; }
            }
            s_acc[0] += s1; s_acc[1] += s2; s_acc[2] += s3;
        } else {                                            /* mot par mot : 1 / ln^k t en ligne droite autour du milieu du bloc */
            uint64_t s0 = 0, s1 = 0;
            for (long k = b0; k < b1; k++) { uint64_t c = (uint64_t)__builtin_popcountll(W[k]); s0 += c; s1 += c * (uint64_t)(k - b0); }
            double demi = 0.5 * (double)(b1 - b0);                                   /* le milieu du bloc, en mots comptés depuis b0 */
            long double c = 128.0L * ((long double)(ks + (uint64_t)b0) + demi);      /* le nombre au milieu du bloc */
            long double l = logl(c), u = 1.0L / l, bras = (long double)s1 + (long double)s0 * (0.5L - demi), f = u;
            for (int k = 1; k <= 3; k++) {                                           /* 1 / ln^k, et sa pente par mot : - 128 k / (c ln^(k+1)) */
                s_acc[k - 1] += f * (long double)s0 - 128.0L * k * f * u / c * bras;
                f *= u;
            }
            np_acc += s0;
        }
    }
}

int main(int argc, char **argv) {
    if (argc < 8) { fprintf(stderr, "usage : %s A B DT DQ jalons.txt comptes.txt premiers.txt\n", argv[0]); return 1; }
    uint64_t A = strtoull(argv[1], 0, 10), B = strtoull(argv[2], 0, 10);
    DT = atoi(argv[3]); DQ = atoi(argv[4]);
    if ((A & 127) || (B & 127) || B <= A || DT < 0 || DQ < 0 || DT > 126 || DQ > 126 || (DT & 1) || (DQ & 1)) {
        fprintf(stderr, "A, B multiples de 128, A < B ; DT et DQ pairs, de 0 à 126\n"); return 1; }
    motifs();
    if (nT > MAXT || nQ > MAXQ) { fprintf(stderr, "trop de motifs\n"); return 1; }
    /* les jalons, en numéros de mot */
    FILE *fj = fopen(argv[5], "r"); if (!fj) { perror(argv[5]); return 1; }
    uint64_t *jal = NULL, nj = 0, cap = 0, v;
    while (fscanf(fj, "%llu", (unsigned long long *)&v) == 1) {
        if (v <= A || v > B) continue;
        if (v & 127) { fprintf(stderr, "jalon %llu : pas un multiple de 128\n", (unsigned long long)v); return 1; }
        if (nj && v / 128 <= jal[nj - 1]) { fprintf(stderr, "jalons non croissants\n"); return 1; }
        if (nj == cap) { cap = cap ? 2 * cap : 1024; jal = realloc(jal, cap * sizeof *jal); }
        jal[nj++] = v / 128;
    }
    fclose(fj);
    if (!nj || jal[nj - 1] != B / 128) { fprintf(stderr, "le dernier jalon doit être B\n"); return 1; }

    /* les petits nombres premiers impairs, jusqu'à racine(B) */
    uint32_t rac = (uint32_t)sqrt((double)B) + 2;
    unsigned char *petit = calloc(rac + 1, 1);
    uint32_t *pr = malloc(sizeof(uint32_t) * (rac / 2 + 10)), np = 0;
    for (uint32_t i = 3; i <= rac; i += 2) if (!petit[i]) { pr[np++] = i; for (uint64_t j = (uint64_t)i * i; j <= rac; j += 2 * i) petit[j] = 1; }
    free(petit);

    /* le motif des multiples de 3, 5, 7, 11, 13 : il se répète tous les 15015 impairs, donc tous les 15015 mots */
    uint64_t *motif = malloc(sizeof(uint64_t) * (PERIODE + NW));
    for (long k = 0; k < PERIODE + NW; k++) motif[k] = ~0ULL;
    for (int t = 0; t < 5; t++) {
        uint64_t p = (uint64_t[]){3, 5, 7, 11, 13}[t];
        for (uint64_t i = (p - 1) / 2; i < (uint64_t)(PERIODE + NW) * 64; i += p) motif[i >> 6] &= ~(1ULL << (i & 63));   /* le bit i porte 2 i + 1 */
    }

    uint64_t *tampon = aligned_alloc(64, sizeof(uint64_t) * (LB + NW));
    W = tampon + LB;
    memset(tampon, 0, sizeof(uint64_t) * LB);
    uint64_t kA = A / 128, kB = B / 128;
    uint64_t ks = kA >= LB ? kA - LB : 0;                          /* premier mot criblé : un peu avant A, pour avoir de quoi reculer */
    uint64_t n0 = 128 * ks + 1;                                    /* premier impair du segment */
    uint64_t *suiv = malloc(sizeof(uint64_t) * np);
    for (uint32_t j = 0; j < np; j++) {                            /* rang, dans le segment, du premier multiple impair de p à rayer (à partir de p², jamais p lui-même) */
        uint64_t p = pr[j], m = p * p;
        if (m < n0) { m = (n0 + p - 1) / p * p; if (!(m & 1)) m += p; }
        suiv[j] = (m - n0) / 2;
    }
    FILE *f = fopen(argv[6], "w"); if (!f) { perror(argv[6]); return 1; }
    FILE *fp = fopen(argv[7], "w"); if (!fp) { perror(argv[7]); return 1; }
    fprintf(fp, "# unite_motifs, les premiers, A %llu B %llu : chaque ligne : jalon x, nombre de premiers impairs p avec jalon precedent < p <= x, sommes des 1/ln p, 1/ln^2 p, 1/ln^3 p sur ces p\n",
            (unsigned long long)A, (unsigned long long)B);
    fprintf(f, "# unite_motifs A %llu B %llu DT %d DQ %d : chaque ligne : jalon x, puis pour chaque motif le nombre de fois ou il se presente avec jalon precedent < q <= x\n",
            (unsigned long long)A, (unsigned long long)B, DT, DQ);
    fprintf(f, "# triplets (q - b, q - a, q), notes a,b :");
    int ntd = 0;
    for (int t = 0; t < nT; t++) if (Tb[t] <= DT) { fprintf(f, " %d,%d", Ta[t], Tb[t]); ntd++; }
    fprintf(f, "\n# quadruplets (q - c, q - b, q - a, q), notes a,b,c :");
    for (int t = 0; t < nT; t++) for (int q = Tq0[t]; q < Tq1[t]; q++) fprintf(f, " %d,%d,%d", Ta[t], Tb[t], Qc[q]);
    fprintf(f, "\n# %d triplets, %d quadruplets\n", ntd, nQ);
    uint64_t ij = 0;                                               /* prochain jalon */
    for (; ks < kB; ks += NW) {
        uint64_t off = ks % PERIODE;
        memcpy(W, motif + off, sizeof(uint64_t) * NW);
        for (uint32_t j = 5; j < np; j++) {                        /* pr[5] = 17 */
            uint64_t p = pr[j], i = suiv[j];
            for (; i < NBITS; i += p) W[i >> 6] &= ~(1ULL << (i & 63));
            suiv[j] = i - NBITS;
        }
        if (ks == 0) {                                             /* tout au début : 1 n'est pas premier ; 3, 5, 7, 11, 13 le sont */
            W[0] &= ~1ULL;
            W[0] |= (1ULL << 1) | (1ULL << 2) | (1ULL << 3) | (1ULL << 5) | (1ULL << 6);
        }
        for (uint32_t j = 0; j < 5 && j < np; j++) suiv[j] = 0;    /* (3 à 13 : posés par le motif) */
        long w0 = ks < kA ? (long)(kA - ks) : 0;                   /* on ne compte qu'à partir de A */
        long wfin = ks + NW > kB ? (long)(kB - ks) : NW;
        while (ij < nj && jal[ij] <= ks + (uint64_t)wfin) {
            long wj = (long)(jal[ij] - ks);
            compte(w0, wj);
            fprintf(f, "%llu", (unsigned long long)(jal[ij] * 128));
            for (int t = 0; t < nT; t++) { if (Tb[t] <= DT) fprintf(f, " %llu", (unsigned long long)accT[t]); accT[t] = 0; }
            for (int q = 0; q < nQ; q++) { fprintf(f, " %llu", (unsigned long long)accQ[q]); accQ[q] = 0; }
            fprintf(f, "\n");
            premiers(w0, wj, ks);
            fprintf(fp, "%llu %llu %.17Lg %.17Lg %.17Lg\n", (unsigned long long)(jal[ij] * 128), (unsigned long long)np_acc, s_acc[0], s_acc[1], s_acc[2]);
            np_acc = 0; s_acc[0] = s_acc[1] = s_acc[2] = 0;
            w0 = wj; ij++;
        }
        compte(w0, wfin);
        premiers(w0, wfin, ks);
        memcpy(tampon, W + NW - LB, sizeof(uint64_t) * LB);
    }
    fprintf(f, "fini\n"); fclose(f);
    fprintf(fp, "fini\n"); fclose(fp);
    return 0;
}
