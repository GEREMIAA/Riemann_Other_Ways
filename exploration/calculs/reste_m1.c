/* reste_m1.c : le reste R_1(x) de la preuve de novembre 2026, pour le module 1, sur TOUS les nombres premiers jusqu'à 10^E.
 *
 * La preuve en Lean (lsernau/grh-lean, New.Endgame.PrimeError) définit, pour un nombre premier d et un module M,
 *
 *     primeError d M x = somme, sur les nu <= x congrus à 1 modulo M, de Lambda(nu) (1 - (nu/d)) (1/nu - 1/x)
 *                        - ln x / phi(M) - Re logDerivMean(1)
 *
 * où Lambda est la fonction de von Mangoldt et (nu/d) le symbole de Legendre. Le dossier a déjà calculé le cas M = 18480
 * (critere_premiers.c). Ici M = 1 : aucun tri par classe, tous les nombres premiers comptent. C'est le terme que le lemme
 * Data.remainder_eq écrit « primeError P.d 1 » ; il ne met en jeu que deux fonctions : zêta et L(s, (./d)).
 *
 * Ce programme ne calcule que la part des nombres premiers eux-mêmes (les puissances sont ajoutées par pourquoi_un_demi.py) :
 * pour chaque intervalle ]T(j-1), T(j)], avec T(j) = partie entière de 10^(j/200), il écrit
 *     j   T(j)   somme des w ln p / p   somme des w ln p   nombre de p avec w non nul   nombre de p
 * où w = 1 - (p/d) vaut 2 si p n'est pas un carré modulo d, 1 si p = d, 0 sinon.
 *
 * usage : gcc -O3 -march=native -o reste_m1 reste_m1.c -lm
 *         ./reste_m1 12 9239 > reste_m1_d9239.txt                 (tout l'intervalle, un seul processus)
 *         ./reste_m1 12 9239 0 500000000000 > partie_a.txt        (les nombres premiers p avec 0 <= p < 5.10^11)
 *         ./reste_m1 12 9239 500000000000 1000000000001 > partie_b.txt
 *         (les deux parties s'additionnent intervalle par intervalle : voir reste_m1_assemble.py)
 *         jusqu'à 10^10 : vingt secondes ; jusqu'à 10^12 : une quarantaine de minutes de calcul, en deux moitiés.
 *
 * HONNÊTETÉ : ce calcul ne démontre rien. Il montre, jusqu'à une borne finie, une grandeur que la démonstration majore pour x grand.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
typedef uint64_t u64;
#define SEG (1u << 19)              /* nombres impairs par segment */
#define PAR_DECADE 200

int main(int argc, char **argv) {
    int e = argc > 1 ? atoi(argv[1]) : 10;
    u64 d = argc > 2 ? strtoull(argv[2], 0, 10) : 9239;
    u64 xmax = 1; for (int i = 0; i < e; i++) xmax *= 10;
    u64 lo = argc > 3 ? strtoull(argv[3], 0, 10) : 0, hi = argc > 4 ? strtoull(argv[4], 0, 10) : xmax + 1;
    if (hi > xmax + 1) hi = xmax + 1;

    /* les jalons T(j) = partie entière de 10^(j/200), j = 0 .. 200 E ; exacts aux puissances de dix */
    int nj = PAR_DECADE * e + 1; u64 *T = malloc(nj * sizeof(u64));
    for (int j = 0; j < nj; j++) {
        if (j % PAR_DECADE == 0) { u64 t = 1; for (int i = 0; i < j / PAR_DECADE; i++) t *= 10; T[j] = t; }
        else T[j] = (u64)floorl(powl(10.0L, (long double)j / PAR_DECADE));
    }

    /* le symbole de Legendre modulo d, par les carrés ; poids w = 1 - (r/d), rangé sur deux périodes */
    signed char *leg = malloc(d); memset(leg, -1, d); leg[0] = 0;
    for (u64 a = 1; a < d; a++) leg[(a * a) % d] = 1;
    unsigned char *w2 = malloc(2 * d); for (u64 r = 0; r < 2 * d; r++) w2[r] = (unsigned char)(1 - leg[r % d]);
    uint16_t *off = malloc(SEG * sizeof(uint16_t)); for (u64 i = 0; i < SEG; i++) off[i] = (uint16_t)((2 * i + 1) % d);

    /* les petits nombres premiers impairs, jusqu'à la racine de hi */
    u64 rac = (u64)sqrtl((long double)hi) + 2; unsigned char *petit = calloc(rac + 1, 1); u64 np = 0;
    for (u64 i = 2; i * i <= rac; i++) if (!petit[i]) for (u64 k = i * i; k <= rac; k += i) petit[k] = 1;
    for (u64 i = 3; i <= rac; i += 2) if (!petit[i]) np++;
    u64 *pp = malloc(np * sizeof(u64)), *suiv = malloc(np * sizeof(u64)); np = 0;
    for (u64 i = 3; i <= rac; i += 2) if (!petit[i]) pp[np++] = i;

    int j = 0; long double s0 = 0, s1 = 0; u64 n1 = 0, n2 = 0;
    #define VIDE(p) while (j < nj && (p) > T[j]) { if (n2 || s1 != 0) printf("%d %llu %.21Lg %.21Lg %llu %llu\n", j, (unsigned long long)T[j], s0, s1, (unsigned long long)n1, (unsigned long long)n2); s0 = s1 = 0; n1 = n2 = 0; j++; }
    #define PREND(p, w) { u64 p_ = (p); VIDE(p_); n2++; if (w) { double t_ = log((double)p_); long double u_ = (long double)(w) * t_; s1 += u_; s0 += u_ / (long double)p_; n1++; } }

    if (lo <= 2 && 2 < hi) PREND(2, w2[2 % d]);
    u64 debut = lo < 3 ? 3 : lo | 1;                      /* premier impair traité */
    unsigned char *seg = malloc(SEG + 8);
    for (u64 k = 0; k < np; k++) {                        /* premier multiple impair de p, au moins p*p, à partir de debut */
        u64 p = pp[k], m = p * p;
        if (m < debut) { m = ((debut + p - 1) / p) * p; if (!(m & 1)) m += p; }
        suiv[k] = m;
    }
    for (u64 bas = debut; bas < hi; bas += 2ULL * SEG) {
        u64 n = SEG; if (bas + 2 * n > hi) n = (hi - bas + 1) / 2;
        memset(seg, 0, n + 8);
        for (u64 k = 0; k < np; k++) {
            u64 p = pp[k], m = suiv[k]; if (m >= bas + 2 * n) { if (p * p >= bas + 2 * n) break; continue; }
            u64 i = (m - bas) >> 1; for (; i < n; i += p) seg[i] = 1;
            suiv[k] = bas + 2 * i;
        }
        u64 base = (bas - 1) % d;                         /* p = bas + 2 i = (bas - 1) + (2 i + 1) */
        for (u64 i = 0; i < n; i++) if (!seg[i]) { u64 p = bas + 2 * i; if (p >= hi) break; PREND(p, w2[base + off[i]]); }
    }
    VIDE(hi > xmax ? xmax + 1 : hi);                       /* l'intervalle en cours, s'il n'est pas vide */
    if (n2 || s1 != 0) printf("%d %llu %.21Lg %.21Lg %llu %llu\n", j < nj ? j : nj - 1, (unsigned long long)(j < nj ? T[j] : T[nj - 1]), s0, s1, (unsigned long long)n1, (unsigned long long)n2);
    return 0;
}
