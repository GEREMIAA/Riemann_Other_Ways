// godel_textes.c : on essaie tous les textes, un par un. Combien sont des démonstrations ?
//
// Le système minuscule de godel.py : sept signes  0 S + = ( ) ;  codés 1 à 7.
//   termes : 0 | S t | (t+u)        axiomes : (t+0)=t  et  (t+Su)=S(t+u)
//   règles : de a=b on tire Sa=Sb ; de a=b et b=c on tire a=c
// Une démonstration est une suite de lignes séparées par « ; », chacune étant un axiome ou tirée de lignes précédentes.
//
// Le programme écrit tous les textes de 1 à L signes (7 + 7² + … + 7^L textes) et soumet chacun au vérificateur.
// C'est la recherche « à l'aveugle » d'une démonstration : vérifier un texte est immédiat, mais il y en a trop.
//
// Compilation : gcc -O2 -fopenmp -o godel_textes godel_textes.c
// Usage       : ./godel_textes 12 > godel_textes.txt        (16 milliards de textes ; deux cœurs : quelques minutes)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>

enum { ZERO = 1, SUIV = 2, PLUS = 3, EGAL = 4, PO = 5, PF = 6, PV = 7 };
static const char *SIGNES = " 0S+=();";
#define LMAX 64

static int terme(const unsigned char *s, int i, int n) {            /* fin du terme qui commence en i, ou −1 */
    if (i >= n) return -1;
    switch (s[i]) {
    case ZERO: return i + 1;
    case SUIV: return terme(s, i + 1, n);
    case PO: { int j = terme(s, i + 1, n); if (j < 0 || j >= n || s[j] != PLUS) return -1;
               int k = terme(s, j + 1, n); if (k < 0 || k >= n || s[k] != PF) return -1; return k + 1; }
    default: return -1; }
}
static int pareil(const unsigned char *s, int a1, int b1, int a2, int b2) { return b1 - a1 == b2 - a2 && !memcmp(s + a1, s + a2, b1 - a1); }

static int demonstration(const unsigned char *s, int n) {           /* le texte s[0..n) est-il une démonstration correcte ? */
    int g0[LMAX], g1[LMAX], d0[LMAX], d1[LMAX], nl = 0, a = 0;       /* lignes déjà acceptées : gauche [g0, g1), droite [d0, d1) */
    while (a < n) {
        int b = a; while (b < n && s[b] != PV) b++;
        int e = terme(s, a, b); if (e < 0 || e >= b || s[e] != EGAL || terme(s, e + 1, b) != b) return 0;
        int ok = 0;
        if (s[a] == PO) {                                           /* axiomes : gauche = (t+u) */
            int p = terme(s, a + 1, e);                             /* t = [a+1, p), u = [p+1, e−1) */
            if (e - 1 - (p + 1) == 1 && s[p + 1] == ZERO) ok = pareil(s, a + 1, p, e + 1, b);
            else if (s[p + 1] == SUIV) {                            /* droite doit être S(t+u′), u = Su′ */
                int lt = p - (a + 1), lu = e - 1 - (p + 2);
                ok = b - (e + 1) == lt + lu + 4 && s[e + 1] == SUIV && s[e + 2] == PO && !memcmp(s + e + 3, s + a + 1, lt)
                     && s[e + 3 + lt] == PLUS && !memcmp(s + e + 4 + lt, s + p + 2, lu) && s[b - 1] == PF;
            }
        }
        if (!ok && s[a] == SUIV && s[e + 1] == SUIV)                /* règle C */
            for (int i = 0; i < nl && !ok; i++) ok = pareil(s, g0[i], g1[i], a + 1, e) && pareil(s, d0[i], d1[i], e + 2, b);
        if (!ok)                                                    /* règle T */
            for (int i = 0; i < nl && !ok; i++) if (pareil(s, g0[i], g1[i], a, e))
                for (int k = 0; k < nl && !ok; k++) ok = pareil(s, d0[k], d1[k], e + 1, b) && pareil(s, d0[i], d1[i], g0[k], g1[k]);
        if (!ok) return 0;
        g0[nl] = a; g1[nl] = e; d0[nl] = e + 1; d1[nl] = b; nl++;
        if (b == n) return 1;
        a = b + 1; if (a == n) return 0;                            /* un « ; » final ne ferme rien */
    }
    return 0;
}

int main(int argc, char **argv) {
    int L = argc > 1 ? atoi(argv[1]) : 12;
    { /* contrôle : la démonstration de 1 + 1 = 2, et la même avec une faute */
      const char *t = "(S0+0)=S0;(S0+S0)=S(S0+0);S(S0+0)=SS0;(S0+S0)=SS0"; unsigned char s[LMAX]; int n = (int)strlen(t);
      for (int i = 0; i < n; i++) s[i] = (unsigned char)(strchr(SIGNES, t[i]) - SIGNES);
      int bon = demonstration(s, n); s[n - 1] = SUIV; int faux = demonstration(s, n);
      printf("contrôle : la démonstration de 1 + 1 = 2 est acceptée : %s ; avec un signe changé : %s\n", bon ? "oui" : "non", faux ? "oui" : "non");
      if (!bon || faux) return 1; }
    double t0 = omp_get_wtime(); long long total = 0, trouvees = 0;
    for (int l = 1; l <= L; l++) {
        long long nb = 1; for (int i = 0; i < l; i++) nb *= 7;
        long long bonnes = 0; char liste[64][LMAX]; int nliste = 0;
        #pragma omp parallel for schedule(dynamic, 1) reduction(+:bonnes)
        for (int tete = 0; tete < (l >= 2 ? 49 : 7); tete++) {       /* on répartit selon les deux premiers signes */
            unsigned char s[LMAX]; int fixe = l >= 2 ? 2 : 1;
            if (l >= 2) { s[0] = 1 + tete / 7; s[1] = 1 + tete % 7; } else s[0] = 1 + tete;
            for (int i = fixe; i < l; i++) s[i] = 1;
            for (;;) {
                if (demonstration(s, l)) { bonnes++;
                    #pragma omp critical
                    { if (nliste < 64) { for (int i = 0; i < l; i++) liste[nliste][i] = SIGNES[s[i]]; liste[nliste][l] = 0; nliste++; } } }
                int i = l - 1; while (i >= fixe && s[i] == 7) s[i--] = 1;
                if (i < fixe) break;
                s[i]++;
            }
        }
        total += nb; trouvees += bonnes;
        printf("%2d signes : %15lld textes, %lld démonstration%s", l, nb, bonnes, bonnes > 1 ? "s" : "");
        for (int i = 0; i < nliste; i++) printf("   %s", liste[i]);
        printf("\n"); fflush(stdout);
    }
    printf("en tout : %lld textes essayés un par un, %lld démonstrations (%.0f s)\n", total, trouvees, omp_get_wtime() - t0);
    return 0;
}
