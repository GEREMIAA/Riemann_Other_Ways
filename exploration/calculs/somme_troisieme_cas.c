/* somme_troisieme_cas.c : la somme, sur les nombres premiers du « troisième cas » du défaut cristallin, de (2 v + 3) ln l.
 *
 * Dans la preuve de novembre 2026 (lsernau/grh-lean, New.Selmer.CrystallineBound et New.Selmer.DeterminantBound), on pose,
 * pour un nombre premier l :  v(l) = lambdaLoss h b l = la valuation en l de (2b)! fois la puissance h^3 du produit des
 * entiers k avec b - 30 h^3 < k <= b + 30 h^3. Le troisième cas est celui des l avec h/5 <= v(l) < h^3 (division entière).
 * Ce programme parcourt tous les nombres premiers jusqu'à 2b/(h/5) et additionne, pour ceux du troisième cas :
 *     S3 = somme des (2 v + 3) ln l,     S1 = somme des v ln l,     et leur nombre.
 * Il ne se sert d'aucune simplification : v est calculée par la formule de Legendre et par la recherche d'un multiple
 * de l dans la fenêtre. Il compte aussi, parmi les nombres premiers du troisième cas, ceux pour lesquels v n'est pas la
 * partie entière de 2b/l (Lean a démontré qu'il n'y en a pas quand b >= 9801 h^6), et ceux qui dépassent 12,5 b/h.
 *
 * usage : gcc -O3 -march=native -o somme_troisieme_cas somme_troisieme_cas.c -lm
 *         ./somme_troisieme_cas 20 627264000000 [lo hi]        (h, b ; b = 9801 h^6 est le plus petit b permis pour h = 20)
 *         en deux moitiés, [0, 130000000000[ puis le reste : neuf minutes sur deux coeurs. Sortie : somme_troisieme_cas.txt
 *
 * HONNÊTETÉ : un calcul fini, pour une seule paire (h, b). Il ne démontre rien.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
typedef uint64_t u64;
#define SEG (1u << 19)

int main(int argc, char **argv) {
    u64 h = strtoull(argv[1], 0, 10), b = strtoull(argv[2], 0, 10);
    u64 h3 = h * h * h, bas = h / 5, w0 = b - 30 * h3, w1 = b + 30 * h3;      /* fenêtre ]w0, w1] */
    u64 fin = 2 * b / bas + 1;                                                 /* au-delà, floor(2b/l) < h/5 */
    u64 lo = argc > 3 ? strtoull(argv[3], 0, 10) : 0, hi = argc > 4 ? strtoull(argv[4], 0, 10) : fin;
    if (hi > fin) hi = fin;
    u64 rac = (u64)sqrtl((long double)hi) + 2; unsigned char *petit = calloc(rac + 1, 1); u64 np = 0;
    for (u64 i = 2; i * i <= rac; i++) if (!petit[i]) for (u64 k = i * i; k <= rac; k += i) petit[k] = 1;
    for (u64 i = 3; i <= rac; i += 2) if (!petit[i]) np++;
    u64 *pp = malloc(np * sizeof(u64)), *suiv = malloc(np * sizeof(u64)); np = 0;
    for (u64 i = 3; i <= rac; i += 2) if (!petit[i]) pp[np++] = i;
    long double s3 = 0, s1 = 0; u64 n3 = 0, npr = 0, nfen = 0, necart = 0, nhaut = 0;
    #define PREND(p_) { u64 l_ = (p_); npr++; \
        u64 v = 0, q = 2 * b; while (q >= l_) { q /= l_; v += q; }                /* Legendre : valuation de (2b)! */ \
        u64 vf = 0; for (u64 k = (w0 / l_ + 1) * l_; k <= w1; k += l_) { u64 t = k; while (t % l_ == 0) { t /= l_; vf++; } } \
        if (vf) { nfen++; } v += h3 * vf; \
        if (v >= bas && v < h3) { double t = log((double)l_); s3 += (long double)(2 * v + 3) * t; s1 += (long double)v * t; n3++; \
            if (v != 2 * b / l_) { necart++; } if (2 * l_ * h > 25 * b) { nhaut++; } } }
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
    printf("h %llu b %llu lo %llu hi %llu premiers %llu troisieme_cas %llu fenetre %llu ecarts %llu trop_hauts %llu S3 %.18Lg S1 %.18Lg\n",
           (unsigned long long)h, (unsigned long long)b, (unsigned long long)lo, (unsigned long long)hi,
           (unsigned long long)npr, (unsigned long long)n3, (unsigned long long)nfen, (unsigned long long)necart, (unsigned long long)nhaut, s3, s1);
    return 0;
}
