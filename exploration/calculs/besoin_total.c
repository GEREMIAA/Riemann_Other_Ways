/* besoin_total.c : le besoin du défaut cristallin, additionné cas par cas sur tous les nombres premiers jusqu'à 2b.
 *
 * Suite de somme_troisieme_cas.c. Pour un nombre premier l, on note v(l) = lambdaLoss h b l : la valuation en l de (2b)! fois
 * la puissance h^3 du produit des entiers k avec b - 30 h^3 < k <= b + 30 h^3 (preuve de novembre 2026, lsernau/grh-lean,
 * New.Selmer.DeterminantBound). Le lemme récrit cas par cas, que Lean a accepté le 24 décembre 2026, demande pour chaque l :
 *     l <= Q                      2.10^4 . rang . K . (log_l(h^3) + 1)         avec K = partie entière de 2v/Q
 *     l > Q et h^3 <= v           4.10^4 . rang . K . (log_l(2b) + 1)
 *     l > Q et h/5 <= v < h^3     11 . (mu . (2v + 3) + rang . (W + 1))
 *     sinon                       rien
 * (log_l est le logarithme entier, h/5 la division entière). Ce programme parcourt tous les nombres premiers de [lo, hi[,
 * calcule chaque valuation sans simplification, et écrit les sommes, pondérées par ln l, dont le besoin total se déduit
 * pour tout choix de rang, mu et W :
 *     A1 = somme, premier cas, des K (log_l(h^3) + 1) ln l           A2 = somme, deuxième cas, des K (log_l(2b) + 1) ln l
 *     A3 = somme, troisième cas, des (2v + 3) ln l                   A3p = somme, troisième cas, des ln l
 *     V  = somme des v                                               LG = somme des v ln l   (c'est ln du grand produit)
 *
 * usage : gcc -O3 -march=native -o besoin_total besoin_total.c -lm
 *         ./besoin_total 20 627264000000 30 [lo hi]      (h, b, Q ; sans lo ni hi : de 0 à 2b + 1)
 *         en deux moitiés sur deux coeurs : une quarantaine de minutes. Sortie : besoin_total.txt
 *
 * HONNÊTETÉ : un calcul fini, pour un seul triplet (h, b, Q). Il ne démontre rien.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
typedef uint64_t u64;
#define SEG (1u << 19)

static u64 nlog(u64 l, u64 H) { u64 c = 0; while (H >= l) { H /= l; c++; } return c; }

int main(int argc, char **argv) {
    u64 h = strtoull(argv[1], 0, 10), b = strtoull(argv[2], 0, 10), Q = strtoull(argv[3], 0, 10);
    u64 h3 = h * h * h, bas = h / 5, w0 = b - 30 * h3, w1 = b + 30 * h3, fin = 2 * b + 1;
    u64 lo = argc > 4 ? strtoull(argv[4], 0, 10) : 0, hi = argc > 5 ? strtoull(argv[5], 0, 10) : fin;
    if (hi > fin) hi = fin;
    u64 rac = (u64)sqrtl((long double)hi) + 2; unsigned char *petit = calloc(rac + 1, 1); u64 np = 0;
    for (u64 i = 2; i * i <= rac; i++) if (!petit[i]) for (u64 k = i * i; k <= rac; k += i) petit[k] = 1;
    for (u64 i = 3; i <= rac; i += 2) if (!petit[i]) np++;
    u64 *pp = malloc(np * sizeof(u64)), *suiv = malloc(np * sizeof(u64)); np = 0;
    for (u64 i = 3; i <= rac; i += 2) if (!petit[i]) pp[np++] = i;
    long double a1 = 0, a2 = 0, a3 = 0, a3p = 0, lg = 0; u64 V = 0, n1 = 0, n2 = 0, n3 = 0, n4 = 0, npr = 0;
    #define PREND(p_) { u64 l_ = (p_); npr++; \
        u64 v = 0, q = 2 * b; while (q >= l_) { q /= l_; v += q; }                /* Legendre : valuation de (2b)! */ \
        u64 vf = 0; for (u64 k = (w0 / l_ + 1) * l_; k <= w1; k += l_) { u64 t = k; while (t % l_ == 0) { t /= l_; vf++; } } \
        v += h3 * vf; long double t_ = logl((long double)l_); V += v; lg += (long double)v * t_; \
        if (l_ <= Q) { a1 += (long double)(2 * v / Q) * (long double)(nlog(l_, h3) + 1) * t_; n1++; } \
        else if (v >= h3) { a2 += (long double)(2 * v / Q) * (long double)(nlog(l_, 2 * b) + 1) * t_; n2++; } \
        else if (v >= bas) { a3 += (long double)(2 * v + 3) * t_; a3p += t_; n3++; } \
        else { n4++; } }
    if (lo <= 2 && 2 < hi) PREND(2);
    u64 debut = lo < 3 ? 3 : lo | 1; unsigned char *seg = malloc(SEG + 8);
    for (u64 k = 0; k < np; k++) { u64 p = pp[k], m = p * p; if (m < debut) { m = ((debut + p - 1) / p) * p; if (!(m & 1)) m += p; } suiv[k] = m; }
    for (u64 base = debut; base < hi; base += 2ULL * SEG) {
        u64 n = SEG; if (base + 2 * n > hi) n = (hi - base + 1) / 2;
        memset(seg, 0, n + 8);
        for (u64 k = 0; k < np; k++) {
            u64 p = pp[k], m = suiv[k]; if (m >= base + 2 * n) { if (p * p >= base + 2 * n) break; continue; }
            u64 i = (m - base) >> 1; for (; i < n; i += p) seg[i] = 1;
            suiv[k] = base + 2 * i;
        }
        for (u64 i = 0; i < n; i++) if (!seg[i]) { u64 p = base + 2 * i; if (p >= hi) break; PREND(p); }
    }
    printf("h %llu b %llu Q %llu lo %llu hi %llu premiers %llu cas1 %llu cas2 %llu cas3 %llu cas4 %llu V %llu A1 %.18Lg A2 %.18Lg A3 %.18Lg A3p %.18Lg LG %.18Lg\n",
           (unsigned long long)h, (unsigned long long)b, (unsigned long long)Q, (unsigned long long)lo, (unsigned long long)hi,
           (unsigned long long)npr, (unsigned long long)n1, (unsigned long long)n2, (unsigned long long)n3, (unsigned long long)n4,
           (unsigned long long)V, a1, a2, a3, a3p, lg);
    return 0;
}
