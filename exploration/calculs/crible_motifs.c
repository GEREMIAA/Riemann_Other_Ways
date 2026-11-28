// crible_motifs.c : un seul crible pour toute la musique des paires et des triplets (section « Plus loin » ; article_jumeaux.pdf).
// En un passage jusqu'à N, on relève sur une grille de points x (fichier d'entiers int64 croissants) :
//   ψ(x) = Σ_{n ≤ x} Λ(n) ;
//   pour chaque module q d'une liste, et chaque classe a modulo q : ψ(x ; q, a) = Σ_{n ≤ x, n ≡ a (q)} Λ(n)
//       (de quoi fabriquer ψ(x, χ) pour TOUS les caractères de Dirichlet modulo q) ;
//   pour chaque écart h = 2, 4, …, 60 : C_h(x) = nombre de p ≤ x avec p et p + h premiers, W_h(x) = Σ ln p · ln(p + h) ;
//   pour chaque motif H = (0, a, b, …) d'un fichier : C_H(x) et W_H(x) = Σ Π_i ln(p + h_i) ;
//   et π(x).
// Compilation : gcc -O3 -march=native -fopenmp crible_motifs.c -o crible_motifs -lm
// Usage : ./crible_motifs 1e11 grille.bin motifs_triplets.txt modules.txt sortie.bin
//   grille.bin : python3 -c "import numpy as np, math; np.exp(np.arange(math.log(1e3), math.log(1e11), 0.0005)).astype(np.int64).tofile('grille.bin')"
//   modules.txt : un module par ligne. Deux listes sont fournies : modules_complet.txt (54 modules : les nombres premiers de 3 à 97,
//   les 17 impairs composés sans facteur carré jusqu'à 105, et 13 témoins) et modules_1e12.txt (840, 11, 13, 17, 19 ; les classes
//   modulo 840 donnent celles de tous ses diviseurs).
// Sortie : pour chaque point de la grille, NACC nombres (float64) dans cet ordre :
//   ψ ; les classes de chaque module (q nombres par module, classes 0 … q − 1) ; C_h (30) ; W_h (30) ; C_H ; W_H ; π.
//   Le fichier sortie.bin.txt rappelle cet ordre. Lecture et analyse : musique_plus_loin.py.
// Durée sur deux cœurs : une minute jusqu'à 10¹⁰ et 8 minutes jusqu'à 10¹¹ avec 54 modules ; 33 minutes jusqu'à 10¹² avec 5 modules.
// Mémoire : environ 800 Mo jusqu'à 10¹¹ avec 54 modules (le tableau des résultats). Contrôles : π(10¹¹) = 4 118 054 813,
// π(10¹²) = 37 607 912 018, et 224 376 048 puis 1 870 585 220 paires de jumeaux.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <omp.h>

#define LSEG 21
#define SEG (1u << LSEG)          // nombres impairs par segment (un octet chacun)
#define LA 64                     // marge pour regarder devant (h ≤ 60 : 30 cases)
#define NH 30                     // écarts h = 2, 4, …, 60
#define PER 15015u                // 3 · 5 · 7 · 11 · 13 : motif périodique des petits premiers
#define QMAX 512
#define MMAX 256
#define KMAX 6

static inline uint32_t masque8(uint64_t w) { return (uint32_t)((w * 0x0102040810204080ULL) >> 56); }   // 8 octets 0/1 → 8 bits

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage : %s N grille.bin motifs.txt modules.txt sortie.bin\n", argv[0]); return 1; }
    uint64_t N = (uint64_t)strtod(argv[1], NULL);
    FILE *fg = fopen(argv[2], "rb"); if (!fg) { perror(argv[2]); return 2; }
    fseek(fg, 0, SEEK_END); size_t G = ftell(fg) / 8; fseek(fg, 0, SEEK_SET);
    int64_t *X = malloc(8 * G); if (fread(X, 8, G, fg) != G) return 2; fclose(fg);
    while (G > 0 && (uint64_t)X[G - 1] > N) G--;
    // les motifs
    int nm = 0, km[MMAX], am[MMAX][KMAX]; char ligne[256];
    FILE *fm = fopen(argv[3], "r"); if (!fm) { perror(argv[3]); return 2; }
    while (fgets(ligne, sizeof ligne, fm) && nm < MMAX) {
        int k = 0; char *s = ligne, *e;
        while (k < KMAX) { long v = strtol(s, &e, 10); if (e == s) break; am[nm][k++] = (int)v; s = e; }
        if (k >= 2) { for (int i = 1; i < k; i++) if (am[nm][i] % 2 || am[nm][i] > 2 * NH || am[nm][i] <= am[nm][i - 1]) { fprintf(stderr, "motif refusé : %s", ligne); return 3; } km[nm++] = k; }
    }
    fclose(fm);
    int pidx[12][12]; for (int a = 0; a < 12; a++) for (int b = 0; b < 12; b++) pidx[a][b] = -1;
    int ngen = 0, gen[MMAX]; uint32_t gmask[MMAX];
    for (int m = 0; m < nm; m++) {
        if (km[m] == 3 && am[m][2] <= 24) pidx[am[m][1] / 2 - 1][am[m][2] / 2 - 1] = m;
        else { gen[ngen] = m; gmask[ngen] = 0; for (int i = 1; i < km[m]; i++) gmask[ngen] |= 1u << (am[m][i] / 2 - 1); ngen++; }
    }
    // les modules
    int nq = 0, qi[QMAX], offq[QMAX]; double qd[QMAX], inv[QMAX]; int NC = 0;
    FILE *fq = fopen(argv[4], "r"); if (!fq) { perror(argv[4]); return 2; }
    while (fgets(ligne, sizeof ligne, fq) && nq < QMAX) { int v = atoi(ligne); if (v >= 2) { qi[nq] = v; qd[nq] = v; inv[nq] = 1.0 / v; offq[nq] = NC; NC += v; nq++; } }
    fclose(fq);
    const int iC = 1, iCh = 1 + NC, iWh = iCh + NH, iCm = iWh + NH, iWm = iCm + nm, iPi = iWm + nm, nacc = iPi + 1;
    // petits premiers
    uint64_t lim = (uint64_t)sqrt((double)N + 8.0 * LA + 64) + 2;
    uint8_t *s0 = calloc(lim + 1, 1); uint32_t *P = malloc(sizeof(uint32_t) * (lim / 2 + 16)); size_t NP = 0;
    for (uint64_t i = 2; i <= lim; i++) { if (s0[i]) continue; if (i >= 17) P[NP++] = (uint32_t)i; for (uint64_t j = i * i; j <= lim; j += i) s0[j] = 1; }
    uint8_t *pat = malloc(PER);
    for (uint32_t k = 0; k < PER; k++) { uint32_t v = 2 * k + 1; pat[k] = (v % 3 && v % 5 && v % 7 && v % 11 && v % 13); }
    int T = omp_get_max_threads();
    size_t nseg = (size_t)((N / 2) / SEG) + 1;
    double *out = calloc((size_t)G * nacc, 8); if (!out) { fprintf(stderr, "mémoire insuffisante (%zu Mo)\n", (size_t)G * nacc * 8 >> 20); return 4; }
    double **loc = malloc(sizeof(double *) * T); uint8_t **bufs = malloc(sizeof(uint8_t *) * T); double **rrs = malloc(sizeof(double *) * T);
    for (int t = 0; t < T; t++) { loc[t] = calloc(nacc, 8); bufs[t] = malloc(SEG + LA + 64); rrs[t] = malloc(8 * (nq + 8)); }
    size_t *jlo = calloc(T, sizeof(size_t)), *jhi = calloc(T, sizeof(size_t));
    long double *glob = calloc(nacc, sizeof(long double));
    double t0 = omp_get_wtime();
    fprintf(stderr, "N = %llu, %zu points de grille, %d modules (%d classes), %d motifs, %d nombres par point, %zu segments, %d fils\n",
            (unsigned long long)N, G, nq, NC, nm, nacc, nseg, T);
    for (size_t r0 = 0; r0 < nseg; r0 += T) {
        #pragma omp parallel for schedule(static, 1) num_threads(T)
        for (int t = 0; t < T; t++) {
            size_t sg = r0 + t; double *L = loc[t]; memset(L, 0, 8 * nacc); jlo[t] = jhi[t] = 0;
            if (sg >= nseg) continue;
            uint8_t *isp = bufs[t]; double *rr = rrs[t];
            uint64_t lo = (uint64_t)sg * 2 * SEG, hi = lo + 2 * (uint64_t)SEG; size_t len = SEG + LA;
            // les petits premiers 3, 5, 7, 11, 13 par le motif, les autres un par un
            size_t st = (size_t)((lo / 2) % PER), i = 0;
            while (i < len) { size_t c = PER - st; if (c > len - i) c = len - i; memcpy(isp + i, pat + st, c); i += c; st = 0; }
            if (lo == 0) { isp[0] = 0; isp[1] = isp[2] = isp[3] = isp[5] = isp[6] = 1; }
            uint64_t fin = lo + 2 * (uint64_t)len;
            for (size_t k = 0; k < NP; k++) {
                uint64_t p = P[k], m = p * p; if (m >= fin) break;
                if (m <= lo) { m = ((lo + p) / p) * p; if (!(m & 1)) m += p; }
                for (uint64_t j = (m - lo - 1) / 2; j < len; j += p) isp[j] = 0;
            }
            memset(isp + len, 0, 64);
            // les points de la grille de ce segment
            size_t a = 0, b = G; while (a < b) { size_t m = (a + b) / 2; if ((uint64_t)X[m] < lo) a = m + 1; else b = m; }
            size_t j = a, je = a; while (je < G && (uint64_t)X[je] < hi) je++;
            jlo[t] = a; jhi[t] = je;
            int rapide = lo >= (1ULL << 33); double cen = (double)(lo + SEG), lc = log(cen), ic = 1.0 / cen;
            double *cls = L + iC, *ch = L + iCh, *wh = L + iWh, *cm = L + iCm, *wm = L + iWm;
            for (size_t ii = 0; ii < SEG; ii++) {
                if (!isp[ii]) continue;
                uint64_t n = lo + 2 * ii + 1; if (n > N) break;
                while (j < je && (uint64_t)X[j] < n) { memcpy(out + j * nacc, L, 8 * nacc); j++; }
                double x = (double)n, lp;
                if (rapide) { double u = (x - cen) * ic; lp = lc + u * (1 - u * (0.5 - u * (1.0 / 3 - u * 0.25))); } else lp = log(x);
                L[0] += lp; L[iPi] += 1;
                for (int k = 0; k < nq; k++) { double tq = floor(x * inv[k]); rr[k] = x - tq * qd[k]; }
                for (int k = 0; k < nq; k++) { int r = (int)rr[k]; r -= (r >= qi[k]) ? qi[k] : 0; r += (r < 0) ? qi[k] : 0; cls[offq[k] + r] += lp; }
                uint64_t w0, w1, w2, w3; memcpy(&w0, isp + ii + 1, 8); memcpy(&w1, isp + ii + 9, 8); memcpy(&w2, isp + ii + 17, 8); memcpy(&w3, isp + ii + 25, 8);
                uint32_t mk = (masque8(w0) | (masque8(w1) << 8) | (masque8(w2) << 16) | (masque8(w3) << 24)) & ((1u << NH) - 1);   // bit b : n + 2(b + 1) est premier
                if (!mk) continue;
                double in = 1.0 / x, lg[NH]; uint32_t mm = mk; int exact = n < (1u << 20);
                while (mm) {
                    int bq = __builtin_ctz(mm); mm &= mm - 1; double h = 2.0 * (bq + 1), u = h * in;
                    double lq = exact ? log(x + h) : lp + u * (1 - u * (0.5 - u * (1.0 / 3)));
                    lg[bq] = lq; ch[bq] += 1; wh[bq] += lp * lq;
                }
                uint32_t m12 = mk & 0xFFFu;
                if (m12 & (m12 - 1)) {                                   // au moins deux premiers parmi n + 2, …, n + 24
                    uint32_t m1 = m12;
                    while (m1) {
                        int b1 = __builtin_ctz(m1); m1 &= m1 - 1; uint32_t m2 = m1;
                        while (m2) { int b2 = __builtin_ctz(m2); m2 &= m2 - 1; int id = pidx[b1][b2]; if (id >= 0) { cm[id] += 1; wm[id] += lp * lg[b1] * lg[b2]; } }
                    }
                }
                for (int g = 0; g < ngen; g++) if ((mk & gmask[g]) == gmask[g]) {
                    int id = gen[g]; double pr = lp; for (int i2 = 1; i2 < km[id]; i2++) pr *= lg[am[id][i2] / 2 - 1];
                    cm[id] += 1; wm[id] += pr;
                }
            }
            while (j < je) { memcpy(out + j * nacc, L, 8 * nacc); j++; }
        }
        for (int t = 0; t < T; t++) {                                   // dans l'ordre : sommes cumulées
            for (size_t j = jlo[t]; j < jhi[t]; j++) { double *o = out + j * nacc; for (int k = 0; k < nacc; k++) o[k] = (double)(glob[k] + (long double)o[k]); }
            for (int k = 0; k < nacc; k++) glob[k] += loc[t][k];
        }
        if ((r0 / T) % 2000 == 1999) fprintf(stderr, "%zu / %zu segments, %.0f s\n", r0 + T, nseg, omp_get_wtime() - t0);
    }
    // ce que le crible des impairs ne voit pas : le nombre 2 (pour π et ψ) et les puissances p^k, k ≥ 2 (pour ψ)
    size_t ne = 0, cap = 1 << 20; uint64_t *ev = malloc(8 * cap); double *el = malloc(8 * cap);
    for (uint64_t p = 2; p <= lim && p * p <= N; p++) {
        if (p > 2 && s0[p]) continue;
        double l = log((double)p);
        for (uint64_t v = (p == 2) ? 2 : p * p; v <= N; v *= p) { if (ne == cap) { cap *= 2; ev = realloc(ev, 8 * cap); el = realloc(el, 8 * cap); } ev[ne] = v; el[ne] = l; ne++; if (v > N / p) break; }
    }
    for (size_t i = 1; i < ne; i++) { uint64_t v = ev[i]; double l = el[i]; size_t k = i; while (k > 0 && ev[k - 1] > v) { ev[k] = ev[k - 1]; el[k] = el[k - 1]; k--; } ev[k] = v; el[k] = l; }   // tri (liste courte, presque triée par blocs)
    double *ex = calloc(nacc, 8); size_t e = 0;
    for (size_t j = 0; j < G; j++) {
        while (e < ne && ev[e] <= (uint64_t)X[j]) { ex[0] += el[e]; for (int k = 0; k < nq; k++) ex[iC + offq[k] + (int)(ev[e] % qi[k])] += el[e]; if (ev[e] == 2) ex[iPi] += 1; e++; }
        double *o = out + j * nacc; for (int k = 0; k < nacc; k++) o[k] += ex[k];
    }
    FILE *fo = fopen(argv[5], "wb"); if (!fo) { perror(argv[5]); return 2; }
    fwrite(out, 8, (size_t)G * nacc, fo); fclose(fo);
    char nom[1024]; snprintf(nom, sizeof nom, "%s.txt", argv[5]); FILE *ft = fopen(nom, "w");
    fprintf(ft, "N %llu\npoints %zu\nnombres_par_point %d\nordre psi classes C_h W_h C_H W_H pi\nmodules", (unsigned long long)N, G, nacc);
    for (int k = 0; k < nq; k++) fprintf(ft, " %d", qi[k]);
    fprintf(ft, "\necarts"); for (int h = 1; h <= NH; h++) fprintf(ft, " %d", 2 * h);
    fprintf(ft, "\nmotifs"); for (int m = 0; m < nm; m++) { fprintf(ft, " "); for (int i = 0; i < km[m]; i++) fprintf(ft, "%s%d", i ? "," : "", am[m][i]); }
    fprintf(ft, "\npi_N %.0Lf\njumeaux_N %.0Lf\npsi_impairs_N %.6Lf\nsecondes %.0f\n", glob[iPi] + 1, glob[iCh], glob[0], omp_get_wtime() - t0); fclose(ft);
    fprintf(stderr, "fini : %.0f s ; π(N) = %.0Lf ; paires h = 2, 4, 6 : %.0Lf %.0Lf %.0Lf", omp_get_wtime() - t0, glob[iPi] + 1, glob[iCh], glob[iCh + 1], glob[iCh + 2]);
    if (nm) fprintf(stderr, " ; premier motif : %.0Lf", glob[iCm]);
    fprintf(stderr, "\n");
    return 0;
}
