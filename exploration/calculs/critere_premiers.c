/* critere_premiers.c : la somme sur les nombres premiers que majore la démonstration de l'hypothèse de Riemann (novembre 2026).
 *
 * D'après la note d'O. Holtz, « The Riemann Hypothesis for Humans » (arXiv:2612.03144, note datée du 30 novembre 2026), qui résume le début de la
 * démonstration d'Alpöge et Claude : on fixe Q = 18480 et un nombre premier d congru à 9239 modulo Q ; chi_d est le symbole de
 * Legendre modulo d, Lambda la fonction de von Mangoldt (ln p sur les puissances de p, 0 ailleurs). On pose
 *
 *     R_d(y) = somme, sur les a <= y congrus à 1 modulo Q, de Lambda(a) (1 - chi_d(a)) (1/a - 1/y)  -  ln y / phi(Q)  -  c_d
 *
 * où c_d est la constante qui fait tendre R_d(y) vers 0. Le critère : si, pour chaque d admissible, les sommes
 * 4 j^3 R_d(j^4), j <= T, sont majorées (d'un seul côté) par C T^(2 + epsilon), alors l'hypothèse de Riemann est vraie.
 * Ce programme calcule les deux sommes dont R_d est fait, aux quatrièmes puissances et sur une grille :
 *     Psi(y) = somme des Lambda(a) (1 - chi_d(a)),        A(y) = somme des Lambda(a) (1 - chi_d(a)) / a.
 * Les a sont des nombres premiers p congrus à 1 modulo Q avec chi_d(p) = -1 (poids 2 ln p), les puissances impaires de tels
 * nombres premiers quand elles sont congrues à 1 modulo Q, et les puissances paires de d (poids ln d).
 * Méthode : un crible sur les m tels que 1 + Q m soit premier.
 *
 * usage : gcc -O2 -o critere_premiers critere_premiers.c -lm ; ./critere_premiers 15 > critere_premiers.txt
 *         ./critere_premiers 14 46199 : la même chose pour un autre d permis (premier, congru à 9239 modulo 18480), jusqu'à 10^14
 *         (jusqu'à 10^13 : quelques secondes ; jusqu'à 10^15, le fichier publié : un quart d'heure)
 *
 * Depuis le 19 décembre 2026 : la définition lue dans la preuve en Lean (primeError) est cette même grandeur, à la constante près. La preuve la majore
 * point par point pour y assez grand, et pour chaque d permis : voir ../verification/definition_de_l_erreur.md et critere_autres_d.py.
 *
 * HONNÊTETÉ : ce calcul ne démontre rien. Il montre, jusqu'à une borne finie, la grandeur que la démonstration majore pour tout y.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
typedef uint64_t u64;
#define Q 18480ULL
#define SEG (1 << 20)

static int cmp(const void *a, const void *b) { u64 x = *(const u64 *)a, y = *(const u64 *)b; return x < y ? -1 : x > y; }
static int premier(u64 n) { if (n < 2) return 0; for (u64 i = 2; i * i <= n; i++) if (n % i == 0) return 0; return 1; }
static u64 inverse(u64 a, u64 p) { long long t = 0, nt = 1, r = (long long)p, nr = (long long)(a % p); while (nr) { long long q = r / nr, x = t - q * nt; t = nt; nt = x; x = r - q * nr; r = nr; nr = x; } return (u64)(t < 0 ? t + (long long)p : t); }

int main(int argc, char **argv) {
    int e = argc > 1 ? atoi(argv[1]) : 13; u64 ymax = 1; for (int i = 0; i < e; i++) ymax *= 10;
    u64 d = argc > 2 ? strtoull(argv[2], NULL, 10) : 9239;                                  /* par défaut, le plus petit d permis */
    if (!premier(d) || d % Q != 9239) { fprintf(stderr, "d doit être un nombre premier congru à 9239 modulo %llu\n", (unsigned long long)Q); return 1; }
    char *residu = calloc(d, 1); for (u64 i = 1; i < d; i++) residu[i * i % d] = 1;          /* chi_d(a) = 1 si a est un carré modulo d */
    /* les jalons : les quatrièmes puissances, et 100 par décade */
    int nj = 0; u64 *J = malloc(sizeof(u64) * 200000);
    for (u64 j = 1; j * j * j * j <= ymax; j++) J[nj++] = j * j * j * j;
    for (int i = 300;; i++) { u64 g = (u64)llround(pow(10.0, i / 100.0)); if (g > ymax) break; J[nj++] = g; }
    qsort(J, nj, sizeof(u64), cmp); { int w = 1; for (int i = 1; i < nj; i++) if (J[i] != J[w - 1]) J[w++] = J[i]; nj = w; }
    /* les puissances : p^m congru à 1 modulo Q, m impair >= 3 et chi_d(p) = -1 ; et d^(2m) */
    int np = 0; u64 *PA = malloc(sizeof(u64) * 100000); long double *PW = malloc(sizeof(long double) * 100000);
    for (u64 p = 2; p * p * p <= ymax; p++) if (premier(p) && p != d && !residu[p % d]) {
        u64 a = p * p * p;
        for (;;) { if (a % Q == 1) { PA[np] = a; PW[np++] = 2 * logl((long double)p); } if (a > ymax / (p * p)) break; a *= p * p; }
    }
    for (u64 a = d * d; ; a *= d * d) { if (a % Q == 1) { PA[np] = a; PW[np++] = logl((long double)d); } if (a > ymax / (d * d)) break; }
    for (int i = 0; i < np; i++) for (int j = i + 1; j < np; j++) if (PA[j] < PA[i]) { u64 t = PA[i]; PA[i] = PA[j]; PA[j] = t; long double w = PW[i]; PW[i] = PW[j]; PW[j] = w; }
    /* le crible : m tel que n = 1 + Q m n'ait aucun diviseur premier <= racine(ymax) */
    u64 rac = (u64)sqrtl((long double)ymax) + 2; char *c = calloc(rac + 1, 1); int nb = 0; u64 *bp = malloc(sizeof(u64) * (rac / 2 + 10)), *dep = malloc(sizeof(u64) * (rac / 2 + 10));
    for (u64 i = 2; i <= rac; i++) if (!c[i]) { if (Q % i) { bp[nb] = i; dep[nb++] = (i - inverse(Q, i)) % i; } for (u64 j = i * i; j <= rac; j += i) c[j] = 1; }
    printf("# critere_premiers : Q = %llu, d = %llu, jusqu'à 10^%d ; chaque ligne : jalon y, Psi(y), A(y), nombre de termes\n", (unsigned long long)Q, (unsigned long long)d, e);
    char *seg = malloc(SEG); long double psi = 0, A = 0; u64 nt = 0; int ij = 0, ip = 0; u64 mmax = (ymax - 1) / Q;
    for (u64 m0 = 0; m0 <= mmax; m0 += SEG) {
        memset(seg, 0, SEG);
        for (int t = 0; t < nb; t++) {
            u64 p = bp[t], x = dep[t];                                               /* premier m >= m0 avec p | 1 + Q m */
            if (x < m0) x += (m0 - x + p - 1) / p * p;
            for (u64 i = x - m0; i < SEG; i += p) if (1 + Q * (m0 + i) != p) seg[i] = 1;
        }
        for (u64 i = (m0 == 0); i < SEG && m0 + i <= mmax; i++) if (!seg[i]) {
            u64 n = 1 + Q * (m0 + i);
            while (ip < np && PA[ip] < n) {                                          /* une puissance avant ce nombre premier */
                while (ij < nj && J[ij] < PA[ip]) { printf("%llu %.18Lg %.18Lg %llu\n", (unsigned long long)J[ij], psi, A, (unsigned long long)nt); ij++; }
                psi += PW[ip]; A += PW[ip] / (long double)PA[ip]; nt++; ip++;
            }
            if (residu[n % d]) continue;                                             /* chi_d(p) = 1 : poids nul */
            while (ij < nj && J[ij] < n) { printf("%llu %.18Lg %.18Lg %llu\n", (unsigned long long)J[ij], psi, A, (unsigned long long)nt); ij++; }
            long double w = 2 * logl((long double)n); psi += w; A += w / (long double)n; nt++;
        }
    }
    while (ip < np) { while (ij < nj && J[ij] < PA[ip]) { printf("%llu %.18Lg %.18Lg %llu\n", (unsigned long long)J[ij], psi, A, (unsigned long long)nt); ij++; } psi += PW[ip]; A += PW[ip] / (long double)PA[ip]; nt++; ip++; }
    while (ij < nj) { printf("%llu %.18Lg %.18Lg %llu\n", (unsigned long long)J[ij], psi, A, (unsigned long long)nt); ij++; }
    return 0;
}
