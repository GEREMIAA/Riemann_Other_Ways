/* La « phrase des jumeaux » : suivre D(x) = pi2(x) - 2 C2 * intégrale de 2 à x de dt/ln²t sur TOUS les x, et pas seulement sur une grille.
   pi2(x) compte les paires de nombres premiers (q - 2, q) avec q <= x. Entre deux paires, D ne fait que descendre : ses extrêmes sont
   donc juste après une paire (maximum) et juste avant la suivante (minimum). Le programme crible les impairs de A à B, et garde, pour
   chaque case de 0,001 en log10(x), le plus grand et le plus petit D rencontrés, avec l'endroit, et la valeur de D en fin de case.
   D est compté « local » : à partir de A (paires avec A < q, intégrale à partir de A) ; phrase_jumeaux.py recolle les morceaux.

   cc -O2 -o phrase_jumeaux phrase_jumeaux.c -lm
   ./phrase_jumeaux 10000 500000000000 phrase_jumeaux_morceau1.txt            (A, B, fichier de sortie)
   ./phrase_jumeaux 500000000000 1000000000000 phrase_jumeaux_morceau2.txt    (le morceau suivant commence où le précédent finit)  */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>

#define S (1u << 18)                 /* impairs par segment */
#define ORIGINE 1e4                  /* les cases de log10 partent de 10^4 */
#define PAR_DECADE 1000
#define C2 0.66016181584686957392781211001455577843L
static const double G1 = 0.21132486540518711775, G2 = 0.78867513459481288225;   /* les deux points de Gauss sur [0, 1] */

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage : %s A B sortie\n", argv[0]); return 1; }
    uint64_t A = strtoull(argv[1], 0, 10), B = strtoull(argv[2], 0, 10);
    uint32_t r = (uint32_t)sqrtl((long double)B) + 2;
    /* les nombres premiers impairs jusqu'à racine de B */
    unsigned char *petit = calloc(r + 1, 1);
    uint32_t np = 0, *pr = malloc(sizeof(uint32_t) * (r / 2 + 10)), *suiv;
    for (uint32_t i = 3; i <= r; i += 2) if (!petit[i]) { pr[np++] = i; for (uint64_t j = (uint64_t)i * i; j <= r; j += 2 * i) petit[j] = 1; }
    free(petit);
    suiv = malloc(sizeof(uint32_t) * np);
    uint32_t *saut = malloc(sizeof(uint32_t) * np);
    uint64_t base = (A - 1) | 1;                                  /* premier impair criblé : la paire (A - 1, A + 1) n'est pas perdue */
    if (base < 3) base = 3;
    for (uint32_t j = 0; j < np; j++) {                           /* le premier multiple impair de p à rayer : dans quel segment, à quel indice */
        uint64_t p = pr[j], m = p * p;
        if (m < base) { m = (base + p - 1) / p * p; if (!(m & 1)) m += p; }
        saut[j] = (uint32_t)((m - base) / 2 / S);
        suiv[j] = (uint32_t)((m - base) / 2 % S);
    }

    int ncases = (int)(log10((double)B / ORIGINE) * PAR_DECADE) + 2;
    double *mx = malloc(sizeof(double) * ncases), *mn = malloc(sizeof(double) * ncases), *fin = malloc(sizeof(double) * ncases);
    uint64_t *mxq = calloc(ncases, 8), *mnq = calloc(ncases, 8), *finq = calloc(ncases, 8), *nb = calloc(ncases, 8);
    for (int i = 0; i < ncases; i++) mx[i] = -1e300, mn[i] = 1e300, fin[i] = 0;
    const double lorig = log(ORIGINE), inv = PAR_DECADE / log(10.0);

    unsigned char *seg = malloc(S + 1);
    unsigned char dernier = 1;                                    /* l'impair juste avant le segment est-il rayé ? (1 = pas premier) */
    long double I = 0;                                            /* intégrale de dt/ln²t depuis A */
    uint64_t k = 0;
    double prec = (double)A;
    /* jalons : puissances de dix et leurs multiples par 2 et 5 */
    uint64_t jal[64]; int nj = 0, ij = 0;
    for (uint64_t d = 10; d <= B && nj < 60; d *= 10) { if (d > A) jal[nj++] = d; if (2 * d > A && 2 * d <= B) jal[nj++] = 2 * d; if (5 * d > A && 5 * d <= B) jal[nj++] = 5 * d; if (d > B / 10) break; }
    FILE *f = fopen(argv[3], "w");
    fprintf(f, "# A %llu B %llu\n", (unsigned long long)A, (unsigned long long)B);

    for (; base <= B; base += 2ull * S) {
        memset(seg, 0, S);
        for (uint32_t j = 0; j < np; j++) {
            if (saut[j]) { saut[j]--; continue; }
            uint32_t p = pr[j], i = suiv[j];
            for (; i < S; i += p) seg[i] = 1;
            i -= S;
            if (i >= S) { saut[j] = i / S; i %= S; }
            suiv[j] = i;
        }
        uint32_t lim = S;
        if (base + 2ull * (S - 1) > B) lim = (uint32_t)((B - base) / 2 + 1);
        for (uint32_t i = 0; i < lim; i++) {
            if (seg[i]) continue;
            unsigned char avant = i ? seg[i - 1] : dernier;
            if (avant) continue;
            uint64_t q = base + 2ull * i;                          /* q - 2 et q sont premiers */
            if (q <= A) continue;
            while (ij < nj && q > jal[ij]) { fprintf(f, "jalon %llu %llu\n", (unsigned long long)jal[ij], (unsigned long long)k); ij++; }
            double x = (double)q, h = x - prec, l1 = log(prec + h * G1), l2 = log(prec + h * G2), lq = log(x);
            I += (long double)(0.5 * h * (1.0 / (l1 * l1) + 1.0 / (l2 * l2)));
            double Dm = (double)((long double)k - 2 * C2 * (I - (long double)(1.0 / (lq * lq))));   /* en x = q - 1 */
            k++;
            double Dp = (double)((long double)k - 2 * C2 * I);                                      /* en x = q */
            int b = (int)((lq - lorig) * inv);
            if (b < 0) b = 0;
            if (Dp > mx[b]) mx[b] = Dp, mxq[b] = q;
            if (Dm < mn[b]) mn[b] = Dm, mnq[b] = q - 1;
            fin[b] = Dp; finq[b] = q; nb[b]++;
            prec = x;
        }
        dernier = seg[S - 1];
    }
    while (ij < nj) { fprintf(f, "jalon %llu %llu\n", (unsigned long long)jal[ij], (unsigned long long)k); ij++; }
    fprintf(f, "fin %llu %.6Lf %.0f\n", (unsigned long long)k, I, prec);
    for (int b = 0; b < ncases; b++) if (nb[b])
        fprintf(f, "case %d %llu %.6f %llu %.6f %llu %.6f %llu\n", b, (unsigned long long)nb[b], mx[b], (unsigned long long)mxq[b], mn[b], (unsigned long long)mnq[b], fin[b], (unsigned long long)finq[b]);
    fclose(f);
    return 0;
}
