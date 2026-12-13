/* unite_ecarts.c : les comptes de paires de nombres premiers (q - h, q) pour tous les écarts pairs h = 2, 4, ..., 2G à la fois.

   À quoi ça sert. Les sections « phrase des jumeaux » et « cousins » comparent l'écart D_h(x) = pi_h(x) - HL_h(x) à la taille qu'aurait un
   tirage au hasard. Pour savoir ce que vaut vraiment cette taille, il ne suffit pas de trois écarts : il en faut des centaines, suivis de
   la même façon. Ce programme les compte tous d'un coup ; unite_de_hasard.py fait le reste.

   Comment. Les impairs sont rangés dans des mots de 64 bits : le mot k porte les nombres 128 k + 1, 128 k + 3, ..., 128 k + 127, un bit par
   nombre, à 1 s'il est premier. La paire (q - 2g, q) est alors « le bit de q et le bit g rangs plus bas » : pour chaque écart, un décalage,
   un ET, et le compte des bits. Le crible travaille par segments de 2^21 impairs ; les multiples de 3, 5, 7, 11 et 13 sont posés d'un coup
   par un motif recopié.

   Les jalons. On donne une liste croissante de multiples de 128 (un par ligne). Pour chaque jalon x, le programme écrit une ligne :
       x  c_1  c_2  ...  c_G        où c_g = nombre de paires (q - 2g, q), toutes deux premières, avec  jalon précédent < q <= x
   (le premier intervalle part de A). Les comptes s'ajoutent d'un morceau à l'autre : aucun état à transmettre.
   Les jalons du calcul du dépôt sont la première colonne de unite_ecarts_paires.txt : 200 par décade de 10^5 à 10^13, plus les bornes
   des 28 morceaux du calcul (de 10^11 en 10^11 jusqu'à 10^12, puis de 5 * 10^11 en 5 * 10^11).

   Les nombres premiers eux-mêmes. Si l'on donne un sixième argument, le programme y écrit, pour chaque jalon :
       x  n  s        où n = nombre de nombres premiers impairs p avec  jalon précédent < p <= x,  et s = somme des 1 / ln p sur ces p.
   Cette somme sert à dire où est le centre du nuage des écarts (voir unite_de_hasard.py). En dessous de 2^32 elle est faite nombre par
   nombre. Au-dessus, mot par mot : (nombre de premiers du mot) fois 1 / ln (milieu du mot), le logarithme étant pris au milieu d'un bloc de
   512 mots et prolongé en ligne droite ; l'erreur sur une somme de dix milliards est de l'ordre du dix-millième (vérifié contre le calcul
   nombre par nombre). Avec G = 0, le programme ne compte pas les paires : il n'écrit que ce second fichier.

   cc -O3 -march=native -o unite_ecarts unite_ecarts.c -lm
   ./unite_ecarts A B G jalons.txt sortie.txt [premiers.txt]       (A, B multiples de 128 ; le dernier jalon doit être B)  */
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
static uint64_t acc[2049];
static int G;
#ifndef SEUIL
#define SEUIL (1ULL << 25)           /* en mots : en dessous de 128 * 2^25 = 2^32, la somme des 1 / ln p se fait nombre par nombre */
#endif
static uint64_t np_acc;              /* nombre de premiers de l'intervalle en cours */
static long double s_acc;            /* somme des 1 / ln p de l'intervalle en cours */

static void premiers(long w0, long w1, uint64_t ks) {      /* les premiers des mots w0 .. w1 - 1 (le mot k du segment est le mot ks + k) */
    for (long b0 = w0; b0 < w1; b0 += BLOC) {
        long b1 = b0 + BLOC < w1 ? b0 + BLOC : w1;
        if (ks + (uint64_t)b0 < SEUIL) {                    /* nombre par nombre */
            double s = 0;
            for (long k = b0; k < b1; k++) {
                uint64_t w = W[k], base = 128 * (ks + (uint64_t)k) + 1;
                np_acc += (uint64_t)__builtin_popcountll(w);
                while (w) { s += 1.0 / log((double)(base + 2 * (uint64_t)__builtin_ctzll(w))); w &= w - 1; }
            }
            s_acc += s;
        } else {                                            /* mot par mot : 1 / ln t en ligne droite autour du milieu du bloc */
            uint64_t s0 = 0, s1 = 0;
            for (long k = b0; k < b1; k++) { uint64_t c = (uint64_t)__builtin_popcountll(W[k]); s0 += c; s1 += c * (uint64_t)(k - b0); }
            double demi = 0.5 * (double)(b1 - b0);                                   /* le milieu du bloc, en mots comptés depuis b0 */
            long double c = 128.0L * ((long double)(ks + (uint64_t)b0) + demi);      /* le nombre au milieu du bloc */
            long double l = logl(c), f0 = 1.0L / l, f1 = -128.0L / (c * l * l);      /* 1 / ln, et sa pente par mot */
            /* le milieu du mot k est à (k - b0) + 1/2 - demi mots du milieu du bloc */
            s_acc += f0 * (long double)s0 + f1 * ((long double)s1 + (long double)s0 * (0.5L - demi));
            np_acc += s0;
        }
    }
}

static void compte(long w0, long w1) {           /* ajoute à acc[g] les paires dont le grand nombre est dans les mots w0 .. w1 - 1 */
    for (long b0 = w0; b0 < w1; b0 += BLOC) {
        long b1 = b0 + BLOC < w1 ? b0 + BLOC : w1;
        for (int g = 1; g <= G; g++) {
            int d = g >> 6, s = g & 63;
            uint64_t c = 0;
            const uint64_t *x = W, *y = W - d;
            if (s == 0) for (long k = b0; k < b1; k++) c += (uint64_t)__builtin_popcountll(x[k] & y[k]);
            else        for (long k = b0; k < b1; k++) c += (uint64_t)__builtin_popcountll(x[k] & ((y[k] << s) | (y[k - 1] >> (64 - s))));
            acc[g] += c;
        }
    }
}

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage : %s A B G jalons.txt sortie.txt [premiers.txt]\n", argv[0]); return 1; }
    uint64_t A = strtoull(argv[1], 0, 10), B = strtoull(argv[2], 0, 10);
    G = atoi(argv[3]);
    if ((A & 127) || (B & 127) || B <= A || G < 0 || G > 64 * (LB - 1) || (G == 0 && argc < 7)) {
        fprintf(stderr, "A, B multiples de 128, A < B, 0 <= G <= %d (G = 0 : seulement avec le fichier des premiers)\n", 64 * (LB - 1)); return 1; }
    /* les jalons, en numéros de mot */
    FILE *fj = fopen(argv[4], "r"); if (!fj) { perror(argv[4]); return 1; }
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
    FILE *f = NULL, *fp = NULL;
    if (argc > 6) {
        fp = fopen(argv[6], "w"); if (!fp) { perror(argv[6]); return 1; }
        fprintf(fp, "# unite_ecarts, les premiers, A %llu B %llu : chaque ligne : jalon x, nombre de premiers impairs p avec jalon precedent < p <= x, somme des 1/ln p sur ces p\n",
                (unsigned long long)A, (unsigned long long)B);
    }
    if (G > 0) { f = fopen(argv[5], "w"); if (!f) { perror(argv[5]); return 1; } }
    if (f) fprintf(f, "# unite_ecarts A %llu B %llu G %d : chaque ligne : jalon x, puis pour g = 1..G le nombre de paires (q - 2g, q) avec jalon precedent < q <= x\n",
            (unsigned long long)A, (unsigned long long)B, G);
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
            if (f) {
                compte(w0, wj);
                fprintf(f, "%llu", (unsigned long long)(jal[ij] * 128));
                for (int g = 1; g <= G; g++) { fprintf(f, " %llu", (unsigned long long)acc[g]); acc[g] = 0; }
                fprintf(f, "\n");
            }
            if (fp) {
                premiers(w0, wj, ks);
                fprintf(fp, "%llu %llu %.17Lg\n", (unsigned long long)(jal[ij] * 128), (unsigned long long)np_acc, s_acc);
                np_acc = 0; s_acc = 0;
            }
            w0 = wj; ij++;
        }
        if (f) compte(w0, wfin);
        if (fp) premiers(w0, wfin, ks);
        memcpy(tampon, W + NW - LB, sizeof(uint64_t) * LB);
    }
    if (f) { fprintf(f, "fini\n"); fclose(f); }
    if (fp) { fprintf(fp, "fini\n"); fclose(fp); }
    return 0;
}
