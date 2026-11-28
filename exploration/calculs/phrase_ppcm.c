// phrase_ppcm.c : l'hypothèse de Riemann en une phrase sur les entiers, testée entier par entier.
//
//     Pour tout n ≥ 3 :   | ln ppcm(1, 2, …, n) − n |  <  √n · (ln n)²
//
// ppcm(1, …, n) est le plus petit nombre divisible par tous les entiers de 1 à n ; son logarithme est la fonction ψ(n)
// de Tchebychev (la somme des ln p sur les puissances de nombres premiers p^k ≤ n). La phrase équivaut à l'hypothèse
// de Riemann : si elle est vraie, ψ(x) = x + O(x^(½ + ε)), ce qui est l'hypothèse (von Koch, 1901) ; réciproquement,
// Schoenfeld (1976) a montré que l'hypothèse entraîne |ψ(x) − x| < √x·ln²x / 8π dès x ≥ 73,2, et l'on contrôle ici
// les entiers de 3 à 73 un par un.
//
// Le programme crible tous les nombres premiers jusqu'à N et suit d(n) = ψ(n) − n :
//   - pour chaque entier n ≤ 10⁷, il calcule exactement |d(n)| / (√n·ln²n) et retient le plus grand ;
//   - au-delà, il retient par petites tranches (2000 par décade) le plus grand et le plus petit d(n).
// d(n) ne change de sens qu'aux puissances de nombres premiers : juste après (maximum local), juste avant (minimum).
//
// Compilation : gcc -O2 -fopenmp -o phrase_ppcm phrase_ppcm.c -lm
// Usage       : ./phrase_ppcm 100000000000 > phrase_ppcm.txt        (deux cœurs : quelques minutes)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <omp.h>

#define CH 100000000LL            /* taille d'un bloc */
#define SEG (1 << 18)             /* nombres impairs par segment de crible */
#define BPD 2000                  /* tranches par décade */
typedef struct { long long q; double w; } evt;                    /* puissance de premier p^k (k ≥ 2), poids ln p */
typedef struct { int bin; double dmax, dmin; long long nmax, nmin; } rec;
static int cmp(const void *a, const void *b) { long long x = ((const evt *)a)->q, y = ((const evt *)b)->q; return (x > y) - (x < y); }

int main(int argc, char **argv) {
    long long N = argc > 1 ? atoll(argv[1]) : 100000000000LL;
    long long R = (long long)sqrtl((long double)N) + 2;
    char *pet = calloc(R + 1, 1); int np = 0; int *P = malloc(sizeof(int) * (R / 2 + 10));
    for (long long i = 2; i <= R; i++) if (!pet[i]) { P[np++] = (int)i; for (long long j = i * i; j <= R; j += i) pet[j] = 1; }
    int ne = 0; evt *E = malloc(sizeof(evt) * (np * 2 + 200));
    for (int i = 0; i < np; i++) { double w = log((double)P[i]); for (long long q = (long long)P[i] * P[i]; q <= N; q *= P[i]) { E[ne].q = q; E[ne++].w = w; if (q > N / P[i]) break; } }
    qsort(E, ne, sizeof(evt), cmp);
    int nb = (int)(BPD * log10((double)N)) + 2;
    long long *bord = malloc(sizeof(long long) * (nb + 2));       /* la tranche b contient les n avec bord[b] ≤ n < bord[b+1] */
    for (int b = 0; b <= nb + 1; b++) bord[b] = (long long)ceil(pow(10.0, (double)b / BPD));
    int nch = (int)((N + CH - 1) / CH);
    long double *somme = calloc(nch, sizeof(long double)); rec **T = calloc(nch, sizeof(rec *)); int *nt = calloc(nch, sizeof(int));
    /* ------------------------------------------------ 1. les petits entiers, un par un */
    { long long M = N < 10000000 ? N : 10000000; char *c = calloc(M + 1, 1); long double psi = 0; double r1 = 0, r2 = 0; long long n1 = 0, n2 = 0; int pire73 = 0;
      double *lp = calloc(M + 1, sizeof(double));
      for (long long i = 2; i <= M; i++) if (!c[i]) { for (long long j = 2 * i; j <= M; j += i) c[j] = 1; double w = log((double)i); for (long long q = i; q <= M; q *= i) lp[q] = w; }
      printf("# n   ln ppcm(1..n) - n   borne sqrt(n) ln^2 n   rapport        (les premiers entiers)\n");
      for (long long n = 1; n <= M; n++) { psi += lp[n]; if (n < 3) continue;
          double d = (double)(psi - n), den = sqrt((double)n) * log((double)n) * log((double)n), r = fabs(d) / den;
          if (n <= 12 || n == 73 || n == 74) printf("# %lld %.6f %.6f %.4f\n", n, d, den, r);
          if (r > r1) { r1 = r; n1 = n; }
          if (n >= 74 && r * 8 * M_PI > r2) { r2 = r * 8 * M_PI; n2 = n; }
          if (n <= 73 && r >= 1) pire73++; }
      printf("entiers de 3 à %lld, un par un : plus grand rapport |ln ppcm(1..n) - n| / (sqrt(n) ln^2 n) = %.6f, en n = %lld ; entiers de 3 à 73 en défaut : %d\n", M, r1, n1, pire73);
      printf("entiers de 74 à %lld : plus grande part de la borne de Schoenfeld, 8 pi |psi(n) - n| / (sqrt(n) ln^2 n) = %.6f, en n = %lld\n", M, r2, n2);
      free(c); free(lp); }
    /* ------------------------------------------------ 2. tous les nombres premiers jusqu'à N, par blocs */
    double t0 = omp_get_wtime(); long long npremiers = 0;
    #pragma omp parallel reduction(+:npremiers)
    {
        unsigned char *crible = malloc(SEG);
        #pragma omp for schedule(dynamic, 1)
        for (int c = 0; c < nch; c++) {
            long long base = (long long)c * CH, fin = base + CH; if (fin > N) fin = N;       /* entiers base+1 … fin */
            int b = 0; { long long n0 = base + 1; int lo = 0, hi = nb; while (lo < hi) { int m = (lo + hi + 1) / 2; if (bord[m] <= n0) lo = m; else hi = m - 1; } b = lo; }
            int cap = 64, k = 0; rec *t = malloc(sizeof(rec) * cap); t[0].bin = b; t[0].dmax = -1e300; t[0].dmin = 1e300; t[0].nmax = t[0].nmin = 0;
            int ie = 0; { int lo = 0, hi = ne; while (lo < hi) { int m = (lo + hi) / 2; if (E[m].q <= base) lo = m + 1; else hi = m; } ie = lo; }
            long double s = 0;
            #define EVENEMENT(q, w) do { \
                long long q_ = (q); double avant = (double)(s - (long double)(q_ - 1 - base)); \
                if (q_ - 1 > base) { int bb = b; while (bb > t[0].bin && bord[bb] > q_ - 1) bb--; \
                    rec *u = &t[k - (b - bb) < 0 ? 0 : k - (b - bb)]; if (u->bin == bb && avant < u->dmin) { u->dmin = avant; u->nmin = q_ - 1; } } \
                while (bord[b + 1] <= q_) { b++; if (++k >= cap) { cap *= 2; t = realloc(t, sizeof(rec) * cap); } t[k].bin = b; t[k].dmax = -1e300; t[k].dmin = 1e300; t[k].nmax = t[k].nmin = 0; } \
                s += (w); double apres = (double)(s - (long double)(q_ - base)); \
                if (apres > t[k].dmax) { t[k].dmax = apres; t[k].nmax = q_; } } while (0)
            if (c == 0) EVENEMENT(2, log(2.0));
            for (long long lo = base + 1 + ((base & 1) ? 1 : 0); lo <= fin; lo += 2LL * SEG) {   /* lo impair : segment des impairs lo, lo+2, … */
                long long hi = lo + 2LL * SEG; if (hi > fin + 1) hi = fin + 1;
                int len = (int)((hi - lo + 1) / 2); memset(crible, 0, len);
                for (int i = 1; i < np; i++) { long long p = P[i]; if (p * p >= hi) break;
                    long long m = (lo + p - 1) / p * p; if (m < p * p) m = p * p; if (!(m & 1)) m += p;
                    for (long long j = (m - lo) / 2; j < len; j += p) crible[j] = 1; }
                for (int j = 0; j < len; j++) if (!crible[j]) { long long n = lo + 2LL * j; if (n < 3) continue;
                    while (ie < ne && E[ie].q < n) { EVENEMENT(E[ie].q, E[ie].w); ie++; }
                    EVENEMENT(n, log((double)n)); npremiers++; }
            }
            while (ie < ne && E[ie].q <= fin) { EVENEMENT(E[ie].q, E[ie].w); ie++; }
            { double finale = (double)(s - (long double)(fin - base)); int bb = b; while (bord[bb + 1] <= fin) bb++;   /* la valeur en fin de bloc, minimum de sa tranche */
              while (b < bb) { b++; if (++k >= cap) { cap *= 2; t = realloc(t, sizeof(rec) * cap); } t[k].bin = b; t[k].dmax = -1e300; t[k].dmin = 1e300; t[k].nmax = t[k].nmin = 0; }
              if (finale < t[k].dmin) { t[k].dmin = finale; t[k].nmin = fin; } }
            somme[c] = s - (long double)(fin - base); T[c] = t; nt[c] = k + 1;
        }
        free(crible);
    }
    /* ------------------------------------------------ 3. on recolle les blocs */
    double *gmax = malloc(sizeof(double) * (nb + 2)), *gmin = malloc(sizeof(double) * (nb + 2)); long long *amax = calloc(nb + 2, sizeof(long long)), *amin = calloc(nb + 2, sizeof(long long));
    for (int b = 0; b <= nb + 1; b++) { gmax[b] = -1e300; gmin[b] = 1e300; }
    long double D = 0;
    for (int c = 0; c < nch; c++) { for (int i = 0; i < nt[c]; i++) { rec *u = &T[c][i]; int b = u->bin;
            if (u->nmax && (double)D + u->dmax > gmax[b]) { gmax[b] = (double)D + u->dmax; amax[b] = u->nmax; }
            if (u->nmin && (double)D + u->dmin < gmin[b]) { gmin[b] = (double)D + u->dmin; amin[b] = u->nmin; } }
        D += somme[c]; }
    printf("\nnombres premiers jusqu'à %lld : %lld (%.0f s)\n", N, npremiers + 1, omp_get_wtime() - t0);
    printf("psi(%lld) - %lld = %.6Lf\n", N, N, D);
    double sup = 0, supS = 0, supB = 0; long long nsup = 0, nS = 0;
    for (int b = 0; b <= nb; b++) { for (int s2 = 0; s2 < 2; s2++) { long long n = s2 ? amin[b] : amax[b]; double d = s2 ? gmin[b] : gmax[b]; if (!n || n < 3) continue;
            double rn = sqrt((double)n), l = log((double)n);
            if (fabs(d) / rn > sup) { sup = fabs(d) / rn; nsup = n; }
            if (n > 10000000) { double r = fabs(d) / (rn * l * l); if (r > supB) supB = r; if (r * 8 * M_PI > supS) { supS = r * 8 * M_PI; nS = n; } } } }
    printf("plus grand |psi(n) - n| / sqrt(n) pour 3 <= n <= %lld : %.4f, vers n = %lld\n", N, sup, nsup);
    printf("au-delà de 10^7 : rapport à sqrt(n) ln^2 n au plus %.6f ; part de la borne de Schoenfeld au plus %.4f (vers n = %lld)\n", supB, supS, nS);
    printf("\n# tranche : n du maximum, (psi(n) - n)/sqrt(n) ; n du minimum, (psi(n) - n)/sqrt(n)\n");
    for (int b = 0; b <= nb; b += 1) { if (!amax[b] && !amin[b]) continue; if (bord[b] < 100 && 0) continue;
        if (b % 20 && bord[b] > 1000) { /* on regroupe 20 tranches (100 par décade) pour la sortie */ }
    }
    for (int g = 0; g * 20 <= nb; g++) { double mx = -1e300, mn = 1e300; long long nx = 0, nn = 0;
        for (int b = g * 20; b < g * 20 + 20 && b <= nb; b++) { if (amax[b] >= 3) { double v = gmax[b] / sqrt((double)amax[b]); if (v > mx) { mx = v; nx = amax[b]; } }
                                                              if (amin[b] >= 3) { double v = gmin[b] / sqrt((double)amin[b]); if (v < mn) { mn = v; nn = amin[b]; } } }
        if (nx || nn) printf("@ %lld %.5f %lld %.5f\n", nx, nx ? mx : 0.0, nn, nn ? mn : 0.0); }
    return 0;
}
