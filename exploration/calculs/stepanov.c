/* stepanov.c : la méthode de Stepanov, exécutée, pour la courbe y² = f(x) sur le corps à p éléments (p premier impair, f de degré impair d)
 *
 * On note g = f^((p−1)/2). Pour x dans F_p, g(x) vaut 1 (f(x) est un carré non nul), −1 (f(x) n'est pas un carré) ou 0 (f(x) = 0).
 * S_e = { x : g(x) = e }. Le nombre N de solutions de y² = f(x) vaut 2·|S_1| + |S_0|.
 *
 * Le polynôme auxiliaire :   F = f^l · Σ_{j<J} ( r_j(x) + s_j(x)·g(x) ) · x^(p·j),   avec deg r_j, deg s_j < K  et  2K + d ≤ p + 1.
 * On cherche les r_j, s_j pour que F s'annule l fois en chaque point de S_e (e = +1 ou −1) et de S_0 : comme (x^(pj))' = 0 et
 * x^p = x sur F_p, il suffit que les polynômes
 *        Q_k(x) = Σ_j ( f^k · r_j^(k) + e · s_j^<k> ) · x^j      (k = 0 … l−1)
 * soient identiquement nuls, où r^(k) est la dérivée k-ième et s^<k+1> = f·(s^<k>)' − (k + 1/2)·f'·s^<k>   (s^<0> = s).
 * C'est un système linéaire en les coefficients des r_j, s_j. Ses équations ne dépendent pas de l : on les ajoute ordre par ordre.
 * Alors F n'est pas nul (c'est là que servent 2K + d ≤ p + 1 et le degré impair), et  l·(|S_e| + |S_0|) ≤ deg F.
 *
 * Le programme : pour l = 1, 2, …, lmax, il ajoute les équations de l'ordre k = l − 1, tient à jour une forme échelonnée,
 * prend la solution de plus petit degré, construit F, et VÉRIFIE DIRECTEMENT, par divisions successives, que chaque point
 * de S_e et de S_0 est racine au moins l fois. Il affiche le rang, le degré de F et la borne obtenue.
 *
 * usage : stepanov p lmax e f0 f1 … fd [J]        (coefficients de f par degré croissant ; e = 1 ou −1)
 * compilation : gcc -O3 -march=native -fopenmp -o stepanov stepanov.c      (sans -fopenmp, le même calcul sur un seul cœur)
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef uint32_t u32;
typedef uint64_t u64;

static u32 p;
static inline u32 mulmod(u32 a, u32 b) { return (u32)((u64)a * b % p); }
static u32 powmod(u32 a, u64 e) { u32 r = 1; while (e) { if (e & 1) r = mulmod(r, a); a = mulmod(a, a); e >>= 1; } return r; }

typedef struct { int t, j, i; long contrib; } Col;
static int cmpcol(const void *a, const void *b) {
    const Col *x = a, *y = b;
    if (x->contrib != y->contrib) return x->contrib < y->contrib ? -1 : 1;
    if (x->t != y->t) return x->t - y->t;
    return x->j - y->j;
}

/* produit de polynômes modulo p ; renvoie la longueur */
static int pmul(const u32 *a, int na, const u32 *b, int nb, u32 *r) {
    if (na == 0 || nb == 0) return 0;
    int n = na + nb - 1;
    u64 *acc = calloc(n, sizeof(u64));
    for (int i = 0; i < na; i++) if (a[i]) {
        u64 x = a[i];
        for (int j = 0; j < nb; j++) { acc[i + j] += x * b[j]; if (acc[i + j] >> 63) acc[i + j] %= p; }
    }
    for (int i = 0; i < n; i++) r[i] = (u32)(acc[i] % p);
    free(acc);
    return n;
}

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage : stepanov p lmax e f0 f1 … fd [J=…]\n"); return 1; }
    p = (u32)atol(argv[1]);
    int lmax = atoi(argv[2]);
    int eps = atoi(argv[3]);
    int Jforce = 0, nf = 0;
    u32 f[64];
    for (int a = 4; a < argc; a++) {
        if (!strncmp(argv[a], "J=", 2)) Jforce = atoi(argv[a] + 2);
        else { long c = atol(argv[a]); f[nf++] = (u32)(((c % (long)p) + p) % p); }
    }
    int d = nf - 1;
    if (d % 2 == 0 || f[d] == 0 || p % 2 == 0 || p >= 65536) { fprintf(stderr, "il faut p premier impair < 65536 et f de degré impair\n"); return 1; }
    int K = ((int)p - d) / 2;                              /* le plus grand K avec 2K + d ≤ p + 1 */
    if (lmax >= 2 * K || lmax > (int)p) { fprintf(stderr, "lmax trop grand (il faut lmax < 2K = %d)\n", 2 * K); return 1; }
    /* J garanti par le compte des équations, pour lmax */
    long num = (long)lmax * (2L * (K - 1) + (long)(d - 1) * (lmax - 1)), den = 2L * (2 * K - lmax);
    int J = (int)(1 + num / den);
    if (Jforce) J = Jforce;
    int U = 2 * J * K;
    u32 half = (p + 1) / 2;                                /* 1/2 modulo p */
    long dg = (long)(p - 1) / 2 * d;                       /* degré de g */

    /* les colonnes, rangées par degré apporté à F */
    Col *cols = malloc((size_t)U * sizeof(Col));
    int *colof = malloc((size_t)U * sizeof(int));          /* (t, j, i) -> colonne */
    { int n = 0;
      for (int t = 0; t < 2; t++) for (int j = 0; j < J; j++) for (int i = 0; i < K; i++) {
          cols[n].t = t; cols[n].j = j; cols[n].i = i; cols[n].contrib = (long)p * j + i + (t ? dg : 0); n++; }
      qsort(cols, U, sizeof(Col), cmpcol);
      for (int c = 0; c < U; c++) colof[(cols[c].t * J + cols[c].j) * K + cols[c].i] = c; }

    /* les polynômes courants : pour chaque (t, i), R = f^k (x^i)^(k) ou S^<k> ; longueur ≤ K + lmax(d−1) */
    int L = K + lmax * (d - 1) + 2;
    u32 *cur = calloc((size_t)2 * K * L, sizeof(u32));
    int *len = calloc((size_t)2 * K, sizeof(int));
    for (int t = 0; t < 2; t++) for (int i = 0; i < K; i++) { cur[((size_t)(t * K + i)) * L + i] = 1; len[t * K + i] = i + 1; }
    u32 fp[64]; for (int i = 1; i <= d; i++) fp[i - 1] = mulmod((u32)i, f[i]);      /* f' */

    /* g, et les ensembles S */
    u32 *g = malloc((size_t)(dg + 1) * sizeof(u32)); int ng = 1; g[0] = 1;
    { u32 *tmp = malloc((size_t)(dg + 1) * sizeof(u32));
      for (u32 n = 0; n < (p - 1) / 2; n++) { ng = pmul(g, ng, f, d + 1, tmp); memcpy(g, tmp, (size_t)ng * sizeof(u32)); }
      free(tmp); }
    int *pts = malloc((size_t)p * sizeof(int)); int npts = 0, n1 = 0, nm1 = 0, n0 = 0;
    for (u32 x = 0; x < p; x++) {
        u32 fx = 0; for (int i = d; i >= 0; i--) fx = (u32)(((u64)fx * x + f[i]) % p);
        u32 gx = powmod(fx, (p - 1) / 2);
        if (gx == 1) n1++; else if (gx == p - 1) nm1++; else n0++;
        if (gx == 0 || (eps == 1 && gx == 1) || (eps == -1 && gx == p - 1)) pts[npts++] = (int)x;
    }
    long N = 2L * n1 + n0;
    printf("# p = %u ; d = %d ; e = %+d ; K = %d ; J = %d ; inconnues = %d ; |S_1| = %d ; |S_-1| = %d ; |S_0| = %d ; N = %ld ; N - p = %ld\n",
           p, d, eps, K, J, U, n1, nm1, n0, N, N - (long)p);
    printf("# l  equations_comptees  rang  equations_liees  degre_F  multiplicite_verifiee  points  borne_certifiee  J_garanti  borne_garantie  blocs_utilises\n");

    u32 **piv = calloc((size_t)U, sizeof(u32 *));
    int rank = 0; long Ecount = 0;
    int *pc = malloc((size_t)U * sizeof(int));
    u32 *fk = malloc((size_t)(lmax * d + 2) * sizeof(u32)); int nfk = 1; fk[0] = 1;   /* f^k */
    u32 *v = malloc((size_t)U * sizeof(u32));
    long maxdeg = (long)p * (J - 1) + K + dg + (long)lmax * d + 4;
    u32 *G = malloc((size_t)maxdeg * sizeof(u32)), *F = malloc((size_t)maxdeg * sizeof(u32)), *W = malloc((size_t)maxdeg * sizeof(u32));
    u32 *fl = malloc((size_t)(lmax * d + 2) * sizeof(u32));
    u32 *tmp1 = malloc((size_t)(L + 64) * sizeof(u32)), *tmp2 = malloc((size_t)(L + 64) * sizeof(u32));

    for (int k = 0; k < lmax; k++) {
        int l = k + 1;
        /* --- les équations de l'ordre k : coefficients de Q_k --- */
        int nrows = K + J - 1 + k * (d - 1);
        Ecount += nrows;
        u64 *rows = calloc((size_t)nrows * U, sizeof(u64));
        if (!rows) { fprintf(stderr, "mémoire\n"); return 1; }
        for (int t = 0; t < 2; t++) for (int i = 0; i < K; i++) {
            const u32 *R = cur + ((size_t)(t * K + i)) * L; int n = len[t * K + i];
            for (int j = 0; j < J; j++) {
                int c = colof[(t * J + j) * K + i];
                for (int e = 0; e < n; e++) if (R[e]) {
                    if (e + j >= nrows) { fprintf(stderr, "degré inattendu\n"); return 1; }
                    rows[(size_t)(e + j) * U + c] = (t == 0 || eps == 1) ? R[e] : p - R[e];
                }
            }
        }
        /* --- réduction : d'abord contre les pivots déjà là (en parallèle), puis ligne après ligne --- */
        int m0 = 0; for (int c = 0; c < U; c++) if (piv[c]) pc[m0++] = c;
#ifdef _OPENMP
        #pragma omp parallel for schedule(dynamic, 4)
#endif
        for (int r = 0; r < nrows; r++) {
            u64 *row = rows + (size_t)r * U;
            for (int q = 0; q < m0; q++) {
                int c = pc[q]; u64 x = row[c] % p; if (!x) continue;
                u64 m = p - x; const u32 *pv = piv[c];
                for (int i = c; i < U; i++) row[i] += m * pv[i];
            }
        }
        for (int r = 0; r < nrows; r++) {
            u64 *row = rows + (size_t)r * U;
            for (int c = 0; c < U; c++) if (piv[c]) {
                u64 x = row[c] % p; if (!x) continue;
                u64 m = p - x; const u32 *pv = piv[c];
                for (int i = c; i < U; i++) row[i] += m * pv[i];
            }
            int c0 = -1; for (int c = 0; c < U; c++) if (row[c] % p) { c0 = c; break; }
            if (c0 < 0) continue;
            u32 inv = powmod((u32)(row[c0] % p), p - 2);
            u32 *pr = calloc((size_t)U, sizeof(u32));
            if (!pr) { fprintf(stderr, "mémoire\n"); return 1; }
            for (int i = c0; i < U; i++) pr[i] = mulmod((u32)(row[i] % p), inv);
            piv[c0] = pr; rank++;
        }
        free(rows);

        /* --- la solution de plus petit degré : première colonne sans pivot --- */
        int cs = -1; for (int c = 0; c < U; c++) if (!piv[c]) { cs = c; break; }
        long Jg = 1 + ((long)l * (2L * (K - 1) + (long)(d - 1) * (l - 1))) / (2L * (2 * K - l));
        long Dg = (long)l * d + K - 1 + dg + (long)p * (Jg - 1);
        if (cs < 0) { printf("%d %ld %d %ld - - - - %ld %ld   # J trop petit : plus de solution\n", l, Ecount, rank, Ecount - rank, Jg, Dg / l); fflush(stdout); }
        else {
            memset(v, 0, (size_t)U * sizeof(u32)); v[cs] = 1;
            for (int c = cs - 1; c >= 0; c--) if (piv[c]) {
                const u32 *pv = piv[c]; u64 s = 0;
                for (int i = c + 1; i <= cs; i++) if (v[i]) { s += (u64)pv[i] * v[i]; if (s >> 63) s %= p; }
                v[c] = (u32)((p - s % p) % p);
            }
            /* G = Σ (r_j + s_j g) x^(pj) ; F = f^l G */
            long nG = (long)p * (J - 1) + K + dg;
            memset(G, 0, (size_t)nG * sizeof(u32));
            for (int j = 0; j < J; j++) {
                for (int i = 0; i < K; i++) { u32 a = v[colof[(0 * J + j) * K + i]]; if (a) G[(long)p * j + i] = (G[(long)p * j + i] + a) % p; }
                u32 *sj = tmp1; int ns = 0;
                for (int i = 0; i < K; i++) { sj[i] = v[colof[(1 * J + j) * K + i]]; if (sj[i]) ns = i + 1; }
                if (ns) {
                    u32 *prod = malloc((size_t)(ns + ng) * sizeof(u32)); int np_ = pmul(sj, ns, g, ng, prod);
                    for (int e = 0; e < np_; e++) G[(long)p * j + e] = (G[(long)p * j + e] + prod[e]) % p;
                    free(prod);
                }
            }
            while (nG > 0 && G[nG - 1] == 0) nG--;
            int nfl = 1; fl[0] = 1;
            for (int q = 0; q < l; q++) { nfl = pmul(fl, nfl, f, d + 1, W); memcpy(fl, W, (size_t)nfl * sizeof(u32)); }
            long nF = 0;
            if (nG > 0) {                                   /* F = fl · G, par accumulation */
                nF = nG + nfl - 1;
                u64 *acc = calloc((size_t)nF, sizeof(u64));
                for (int a = 0; a < nfl; a++) if (fl[a]) { u64 x = fl[a]; for (long b = 0; b < nG; b++) acc[a + b] += x * G[b]; }
                for (long e = 0; e < nF; e++) F[e] = (u32)(acc[e] % p);
                free(acc);
                while (nF > 0 && F[nF - 1] == 0) nF--;
            }
            if (nF == 0) { printf("%d : F est nul, ce qui ne devrait pas arriver\n", l); return 2; }
            long degF = nF - 1;
            /* vérification directe : chaque point est racine au moins l fois */
            int mmin = 1 << 30;
#ifdef _OPENMP
            #pragma omp parallel
#endif
            {
                u32 *w = malloc((size_t)nF * sizeof(u32));
#ifdef _OPENMP
                #pragma omp for schedule(dynamic, 8) reduction(min : mmin)
#endif
                for (int q = 0; q < npts; q++) {
                    u32 a = (u32)pts[q]; long n = nF; int mult = 0;
                    memcpy(w, F, (size_t)nF * sizeof(u32));
                    while (mult < l && n > 0) {              /* division de w par (x − a) : schéma de Horner */
                        u64 r = 0;
                        for (long e = n - 1; e >= 0; e--) { r = (r * a + w[e]) % p; w[e] = (u32)r; }
                        /* w[e] contient maintenant le coefficient du quotient de degré e − 1, et w[0] le reste */
                        if (w[0]) break;
                        memmove(w, w + 1, (size_t)(n - 1) * sizeof(u32)); n--; mult++;
                    }
                    if (mult < mmin) mmin = mult;
                }
                free(w);
            }
            int vrais = npts, jmax = 0;
            for (int c = 0; c <= cs; c++) if (v[c] && cols[c].j > jmax) jmax = cols[c].j;
            printf("%d %ld %d %ld %ld %s %d %ld %ld %ld %d%s\n", l, Ecount, rank, Ecount - rank, degF, mmin >= l ? "oui" : "NON", vrais, degF / l, Jg, Dg / l,
                   jmax + 1, jmax + 1 == J ? "   # dernier bloc atteint : J est peut-être trop petit" : "");
            fflush(stdout);
            if (mmin < l || (long)vrais * l > degF) { printf("ÉCHEC de la vérification\n"); return 3; }
        }

        /* --- passage à l'ordre suivant --- */
        /* r : f^(k+1) (x^i)^(k+1) = f · [f^k (x^i)^(k)]' − k f' · [f^k (x^i)^(k)]   (car (f^k u)' = k f^(k−1) f' u + f^k u')  */
        /* s : S^<k+1> = f S' − (k + 1/2) f' S */
        nfk = pmul(fk, nfk, f, d + 1, W); memcpy(fk, W, (size_t)nfk * sizeof(u32));
        for (int t = 0; t < 2; t++) for (int i = 0; i < K; i++) {
            u32 *R = cur + ((size_t)(t * K + i)) * L; int n = len[t * K + i];
            if (n == 0) continue;
            u32 coef = t == 0 ? (u32)((p - (u32)(k % p)) % p) : (u32)((p - ((u32)(k % p) + half) % p) % p);   /* −k  ou  −(k + 1/2) */
            int nd = 0; for (int e = 1; e < n; e++) { tmp1[e - 1] = mulmod((u32)(e % p), R[e]); } nd = n - 1;
            int na = nd ? pmul(f, d + 1, tmp1, nd, tmp2) : 0;                 /* f R' */
            u32 *tb = malloc((size_t)(n + d + 2) * sizeof(u32));
            int nb = pmul(fp, d, R, n, tb);                                     /* f' R */
            int nn = na > nb ? na : nb;
            if (nn > L) { fprintf(stderr, "dépassement\n"); return 1; }
            for (int e = 0; e < nn; e++) {
                u32 x = e < na ? tmp2[e] : 0, y = e < nb ? mulmod(coef, tb[e]) : 0;
                R[e] = (x + y) % p;
            }
            free(tb);
            while (nn > 0 && R[nn - 1] == 0) nn--;
            for (int e = nn; e < n; e++) R[e] = 0;
            len[t * K + i] = nn;
        }
    }
    return 0;
}
