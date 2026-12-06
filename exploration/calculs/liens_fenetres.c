/* liens_fenetres.c : compte, fenêtre par fenêtre, les nombres premiers et les paires de nombres premiers (q - h, q) pour h = 2, 4, ..., 12.

   On crible tous les impairs de ]X, X + R], découpés en fenêtres de largeur w. Pour chaque fenêtre, sept comptes : les nombres premiers q de la
   fenêtre, puis, pour h = 2, 4, 6, 8, 10, 12, les q de la fenêtre tels que q - h soit premier aussi (la paire est rangée dans la fenêtre de son
   plus grand nombre ; q - h et q n'ont pas besoin d'être des nombres premiers voisins). La sortie est un fichier binaire : sept entiers de
   16 bits par fenêtre, dans l'ordre. liens_entre_ecarts.py regroupe ensuite les fenêtres et compare leurs covariances au modèle.

   cc -O2 -o liens_fenetres liens_fenetres.c -lm
   ./liens_fenetres 1000000000000 100000000000 10000 fenetres_1e12.bin         (X, R, w pairs ; w divise R ; X >= 100)  */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>

#define S (1u << 18)                 /* impairs par segment */
#define NH 6                         /* écarts 2, 4, ..., 2 NH */

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage : %s X R w sortie\n", argv[0]); return 1; }
    uint64_t X = strtoull(argv[1], 0, 10), R = strtoull(argv[2], 0, 10), w = strtoull(argv[3], 0, 10), B = X + R;
    if ((X & 1) || (R & 1) || (w & 1) || R % w || X < 100) { fprintf(stderr, "X, R, w pairs, w divise R, X >= 100\n"); return 1; }
    uint64_t nwin = R / w;
    uint32_t rac = (uint32_t)sqrt((double)B) + 2;
    unsigned char *petit = calloc(rac + 1, 1);
    uint32_t *pr = malloc(sizeof(uint32_t) * (rac / 2 + 10)), np = 0;
    for (uint32_t i = 3; i <= rac; i += 2) if (!petit[i]) { pr[np++] = i; for (uint64_t j = (uint64_t)i * i; j <= rac; j += 2 * i) petit[j] = 1; }
    uint64_t base = X - 2 * NH - 1;                                /* impair, assez bas pour que q - 12 soit toujours dans le crible */
    uint32_t *suiv = malloc(sizeof(uint32_t) * np);
    uint64_t *saut = calloc(np, sizeof(uint64_t));
    for (uint32_t j = 0; j < np; j++) {                            /* premier multiple impair de p à partir de base (p < base : ce n'est jamais p lui-même) */
        uint64_t p = pr[j], m = (base + p - 1) / p * p; if (!(m & 1)) m += p;
        uint64_t d = (m - base) / 2; saut[j] = d / S; suiv[j] = (uint32_t)(d % S);
    }
    unsigned char *tampon = malloc(S + NH), *seg = tampon + NH;
    memset(tampon, 1, NH);
    uint16_t *cpt = calloc(nwin * (NH + 1), sizeof(uint16_t));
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
            uint64_t q = base + 2ull * i;
            if (q <= X) continue;
            uint16_t *c = cpt + ((q - X - 1) / w) * (NH + 1);
            c[0]++;
            for (int g = 1; g <= NH; g++) if (!seg[(int)i - g]) c[g]++;
        }
        memcpy(tampon, seg + S - NH, NH);
    }
    FILE *f = fopen(argv[4], "wb");
    fwrite(cpt, sizeof(uint16_t) * (NH + 1), nwin, f);
    fclose(f);
    uint64_t tot[NH + 1] = { 0 };
    for (uint64_t i = 0; i < nwin; i++) for (int g = 0; g <= NH; g++) tot[g] += cpt[i * (NH + 1) + g];
    printf("X %llu R %llu w %llu fenetres %llu premiers %llu paires", (unsigned long long)X, (unsigned long long)R, (unsigned long long)w, (unsigned long long)nwin, (unsigned long long)tot[0]);
    for (int g = 1; g <= NH; g++) printf(" %llu", (unsigned long long)tot[g]);
    printf("\n");
    return 0;
}
