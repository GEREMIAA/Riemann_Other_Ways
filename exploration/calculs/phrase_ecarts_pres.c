/* phrase_ecarts_pres.c : le même programme que phrase_ecarts.c, à quatre lignes près (cherchez SEUIL et fz). Il écrit la même sortie, octet pour octet,
   et en plus, dans un fichier « sortie.pres », chaque paire où D_h passe à moins de 2e-5 de zéro : l'écart h, le nombre q, le compte pi_h(q), puis D_h
   avant et après avoir compté la paire. phrase_ecarts.py recalcule ces valeurs-là avec trente chiffres, pour que le signe ne dépende pas de l'arrondi.

   cc -O2 -o phrase_ecarts_pres phrase_ecarts_pres.c -lm */
/* La « phrase » pour trois écarts à la fois (jumeaux, cousins, écart 6), et la course des jumeaux contre les cousins.

   pi_h(x) compte les paires de nombres premiers (q - h, q) avec q <= x (les deux nombres n'ont pas à être voisins parmi les
   nombres premiers). Hardy et Littlewood prévoient HL_h(x) = S_h * intégrale de 2 à x de dt/ln²t, avec S_2 = S_4 = 2 C2 et
   S_6 = 4 C2. On suit, sur TOUS les x de A à B :
     D_h(x) = pi_h(x) - HL_h(x)  pour h = 2, 4, 6. Entre deux paires, D_h ne fait que descendre : son maximum est juste après une
              paire (x = q) et son minimum juste avant la suivante (x = q - 1) ;
     R(x) = pi_2(x) - pi_4(x)             la course des jumeaux contre les cousins : des entiers, aucune intégrale ;
     T(x) = pi_6(x) - pi_2(x) - pi_4(x)   l'écart 6 contre les jumeaux et les cousins réunis (S_6 = S_2 + S_4).
   Pour chaque case de 0,005 en log10(x), le programme garde le plus grand et le plus petit de chacune de ces cinq quantités, avec
   l'endroit, sa valeur en fin de case, et les extrêmes de la même quantité multipliée par ln x / racine(x). Il compte aussi les changements de signe de D_h (à la manière de M. Wolf, arXiv:1107.2809),
   les fois où la course change de meneur, les égalités, le temps (mesuré en ln x) passé devant par chacun, et le temps passé
   par chaque D_h au-dessus de zéro.

   Les valeurs sont « globales » : le programme lit dans un petit fichier d'état, écrit par phrase_ecarts.py, les comptes pi_h(A),
   les valeurs D_h(A), le signe de D_h après la dernière paire avant A, et le dernier meneur de chaque course. Sans fichier d'état,
   tout est compté à partir de A (« local ») : les extrêmes restent justes à une constante près, pas les signes.

   cc -O2 -o phrase_ecarts phrase_ecarts.c -lm
   ./phrase_ecarts 10000 500000000000 morceau_a.txt etat_a.txt            (A, B, sortie, état en A ; A pair, A >= 100)  */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>

#define S (1u << 18)                 /* impairs par segment */
#define ORIGINE 1e4                  /* les cases de log10 partent de 10^4 */
#define PAR_DECADE 200
#define SEUIL 2e-5                   /* phrase_ecarts_pres.c : on note à part chaque paire où |D_h| passe sous ce seuil */
#define C2 0.66016181584686957392781211001455577843L
static const double G1 = 0.21132486540518711775, G2 = 0.78867513459481288225;   /* les deux points de Gauss sur [0, 1] */

typedef struct { double mx, mn, fin, nmx, nmn; uint64_t mxq, mnq, finq, nmxq, nmnq, nb; } CaseD;       /* nmx, nmn : extrêmes de D ln x / racine(x) */
typedef struct { int64_t mx, mn, fin; double nmx, nmn; uint64_t mxq, mnq, finq, nmxq, nmnq, nb; } CaseE;

static int cmp64(const void *a, const void *b) { uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b; return x < y ? -1 : x > y; }

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage : %s A B sortie [etat]\n", argv[0]); return 1; }
    uint64_t A = strtoull(argv[1], 0, 10), B = strtoull(argv[2], 0, 10);
    if (A < 100 || (A & 1) || B <= A) { fprintf(stderr, "il faut A pair, A >= 100, B > A\n"); return 1; }
    const long double SH[3] = { 2 * C2, 2 * C2, 4 * C2 };
    /* l'état en A */
    uint64_t K0[3] = { 0, 0, 0 }, k[3] = { 0, 0, 0 };
    long double off[3] = { 0, 0, 0 };
    double Dp0[3] = { 0, 0, 0 };
    int sR = 0, sT = 0, local = 1;
    if (argc > 4) {
        FILE *e = fopen(argv[4], "r"); unsigned long long a, k2, k4, k6;
        if (!e || fscanf(e, "%llu %llu %llu %llu %Lf %Lf %Lf %lf %lf %lf %d %d", &a, &k2, &k4, &k6, &off[0], &off[1], &off[2], &Dp0[0], &Dp0[1], &Dp0[2], &sR, &sT) != 12 || a != A) {
            fprintf(stderr, "fichier d'état illisible, ou écrit pour un autre A\n"); return 1; }
        fclose(e); K0[0] = k2; K0[1] = k4; K0[2] = k6; local = 0;
    }
    int64_t R = (int64_t)K0[0] - (int64_t)K0[1], T = (int64_t)K0[2] - (int64_t)K0[0] - (int64_t)K0[1];
    int pA[3], pB[3];                                             /* signe de D_h juste après, et juste avant de compter, la dernière paire */
    for (int g = 0; g < 3; g++) pA[g] = Dp0[g] > 0 ? 1 : (Dp0[g] < 0 ? -1 : 0), pB[g] = Dp0[g] - 1 > 0 ? 1 : (Dp0[g] - 1 < 0 ? -1 : 0);
    if (local) for (int g = 0; g < 3; g++) pA[g] = pB[g] = 0;
    uint64_t nA[3] = { 0, 0, 0 }, nB[3] = { 0, 0, 0 }, nC[3] = { 0, 0, 0 }, premier[3] = { 0, 0, 0 }, qd[3] = { 0, 0, 0 };
    double Dpd[3] = { Dp0[0], Dp0[1], Dp0[2] };
    double pres[3] = { 1e300, 1e300, 1e300 };                    /* le plus près de zéro que D_h soit passé à une paire (avant ou après l'avoir comptée) */
    long double haut[3] = { 0, 0, 0 };                            /* le temps (en ln x) passé par D_h au-dessus de zéro */
    double tq[3], tl[3], tD[3];                                   /* début du tronçon en cours pour ce décompte : l'endroit, son logarithme, la valeur de D_h */
    uint64_t meneR = 0, meneT = 0, egalR = 0, egalT = 0;
    long double posR = 0, negR = 0, posT = 0, negT = 0;

    /* les nombres premiers impairs jusqu'à racine de B */
    uint32_t r = (uint32_t)sqrtl((long double)B) + 2;
    unsigned char *petit = calloc(r + 1, 1);
    uint32_t np = 0, *pr = malloc(sizeof(uint32_t) * (r / 2 + 10));
    for (uint32_t i = 3; i <= r; i += 2) if (!petit[i]) { pr[np++] = i; for (uint64_t j = (uint64_t)i * i; j <= r; j += 2 * i) petit[j] = 1; }
    free(petit);
    uint32_t *suiv = malloc(sizeof(uint32_t) * np), *saut = malloc(sizeof(uint32_t) * np);
    uint64_t base = A - 5;                                        /* premier impair criblé : q - 6 est connu pour tout q > A */
    for (uint32_t j = 0; j < np; j++) {                           /* le premier multiple impair de p à rayer : dans quel segment, à quel indice */
        uint64_t p = pr[j], m = p * p;
        if (m < base) { m = (base + p - 1) / p * p; if (!(m & 1)) m += p; }
        saut[j] = (uint32_t)((m - base) / 2 / S);
        suiv[j] = (uint32_t)((m - base) / 2 % S);
    }

    int ncases = (int)(log10((double)B / ORIGINE) * PAR_DECADE) + 2;
    CaseD *cd[3]; CaseE *ce[2];
    for (int g = 0; g < 3; g++) { cd[g] = calloc(ncases, sizeof(CaseD)); for (int i = 0; i < ncases; i++) cd[g][i].mx = cd[g][i].nmx = -1e300, cd[g][i].mn = cd[g][i].nmn = 1e300; }
    for (int g = 0; g < 2; g++) { ce[g] = calloc(ncases, sizeof(CaseE)); for (int i = 0; i < ncases; i++) ce[g][i].mx = INT64_MIN, ce[g][i].mn = INT64_MAX, ce[g][i].nmx = -1e300, ce[g][i].nmn = 1e300; }
    const double lorig = log(ORIGINE), inv = PAR_DECADE / log(10.0);

    /* jalons : 1, 2 et 5 fois les puissances de dix, les puissances de deux, et le milieu du morceau */
    uint64_t jal[200]; int nj = 0, ij = 0;
    for (uint64_t d = 10; ; d *= 10) { jal[nj++] = d; jal[nj++] = 2 * d; jal[nj++] = 5 * d; if (d > B / 10) break; }
    for (int e = 4; e < 63; e++) jal[nj++] = 1ull << e;
    jal[nj++] = A + (B - A) / 2;
    qsort(jal, nj, sizeof(uint64_t), cmp64);
    { int m = 0; for (int i = 0; i < nj; i++) if (jal[i] > A && jal[i] <= B && !(jal[i] & 1) && (m == 0 || jal[i] != jal[m - 1])) jal[m++] = jal[i]; nj = m; }

    FILE *f = fopen(argv[3], "w");
    char nz[4096]; snprintf(nz, sizeof nz, "%s.pres", argv[3]); FILE *fz = fopen(nz, "w");
    fprintf(fz, "# A %llu B %llu seuil %.1e\n", (unsigned long long)A, (unsigned long long)B, SEUIL);
    fprintf(f, "# A %llu B %llu %s etat %llu %llu %llu %.12Lf %.12Lf %.12Lf %.12f %.12f %.12f %d %d\n", (unsigned long long)A, (unsigned long long)B, local ? "local" : "global",
            (unsigned long long)K0[0], (unsigned long long)K0[1], (unsigned long long)K0[2], off[0], off[1], off[2], Dp0[0], Dp0[1], Dp0[2], sR, sT);

    unsigned char *tampon = malloc(S + 3), *seg = tampon + 3;     /* les trois impairs d'avant le segment restent sous la main */
    tampon[0] = tampon[1] = tampon[2] = 1;
    long double I = 0;                                            /* intégrale de dt/ln²t depuis A */
    double prec = (double)A, lnprec = log((double)A);
    for (int g = 0; g < 3; g++) tq[g] = prec, tl[g] = lnprec, tD[g] = (double)off[g];

#define AVANCE(xx) do { double x_ = (xx), h_ = x_ - prec, l1_ = log(prec + h_ * G1), l2_ = log(prec + h_ * G2); lq = log(x_); \
        I += (long double)(0.5 * h_ * (1.0 / (l1_ * l1_) + 1.0 / (l2_ * l2_))); \
        double dl_ = lq - lnprec; if (R > 0) posR += dl_; else if (R < 0) negR += dl_; if (T > 0) posT += dl_; else if (T < 0) negT += dl_; \
        prec = x_; lnprec = lq; } while (0)
#define TEMPS(g, xfin, lfin, dfin) do { if (tD[g] > 0) { double fin__ = (dfin); \
        if (fin__ >= 0) haut[g] += (lfin) - tl[g]; else haut[g] += log(tq[g] + ((xfin) - tq[g]) * tD[g] / (tD[g] - fin__)) - tl[g]; } } while (0)
#define JALON(X) do { double lq; AVANCE((double)(X)); \
        for (int g_ = 0; g_ < 3; g_++) { double d_ = (double)(off[g_] + (long double)k[g_] - SH[g_] * I); TEMPS(g_, prec, lq, d_); tq[g_] = prec; tl[g_] = lq; tD[g_] = d_; } \
        fprintf(f, "jalon %llu %llu %llu %llu  %llu %llu %llu  %llu %llu %llu  %llu %llu %llu  %llu %llu %llu %llu  %.12Lf %.12Lf %.12Lf %.12Lf  %.9Lf  %llu %llu %llu  %.12Lf %.12Lf %.12Lf\n", (unsigned long long)(X), \
            (unsigned long long)k[0], (unsigned long long)k[1], (unsigned long long)k[2], (unsigned long long)nA[0], (unsigned long long)nB[0], (unsigned long long)nC[0], \
            (unsigned long long)nA[1], (unsigned long long)nB[1], (unsigned long long)nC[1], (unsigned long long)nA[2], (unsigned long long)nB[2], (unsigned long long)nC[2], \
            (unsigned long long)meneR, (unsigned long long)egalR, (unsigned long long)meneT, (unsigned long long)egalT, posR, negR, posT, negT, I, (unsigned long long)qd[0], (unsigned long long)qd[1], (unsigned long long)qd[2], haut[0], haut[1], haut[2]); } while (0)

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
            unsigned m = (unsigned)(!seg[(int)i - 1]) | ((unsigned)(!seg[(int)i - 2]) << 1) | ((unsigned)(!seg[(int)i - 3]) << 2);
            if (!m) continue;
            uint64_t q = base + 2ull * i;                          /* q est premier, et q - 2, q - 4 ou q - 6 aussi */
            if (q <= A) continue;
            while (ij < nj && q > jal[ij]) { JALON(jal[ij]); ij++; }
            double lq;
            AVANCE((double)q);
            int b = (int)((lq - lorig) * inv);
            if (b < 0) b = 0;
            double inv2 = 1.0 / (lq * lq), w = lq / sqrt((double)q);              /* w : pour lire les écarts à l'échelle racine(x) / ln x */
            for (int g = 0; g < 3; g++) if (m & (1u << g)) {
                long double gauche = off[g] + (long double)k[g] - SH[g] * I;      /* D_h quand x arrive sur q, la paire pas encore comptée */
                double Dg = (double)gauche, Dm = (double)(gauche + SH[g] * inv2), Dp = (double)(gauche + 1);   /* Dm : en x = q - 1 ; Dp : en x = q */
                k[g]++;
                if (fabs(Dp) < SEUIL || fabs(Dg) < SEUIL)                         /* le seul ajout : noter les paires où D_h frôle zéro */
                    fprintf(fz, "pres %d %llu %llu %.6e %.6e\n", 2 * g + 2, (unsigned long long)q, (unsigned long long)(K0[g] + k[g]), Dg, Dp);
                TEMPS(g, (double)q, lq, Dg); tq[g] = (double)q; tl[g] = lq; tD[g] = Dp;
                if (fabs(Dp) < pres[g]) pres[g] = fabs(Dp);
                if (fabs(Dg) < pres[g]) pres[g] = fabs(Dg);
                CaseD *c = &cd[g][b];
                if (Dp > c->mx) c->mx = Dp, c->mxq = q;
                if (Dm < c->mn) c->mn = Dm, c->mnq = q - 1;
                if (Dp * w > c->nmx) c->nmx = Dp * w, c->nmxq = q;
                if (Dm * w < c->nmn) c->nmn = Dm * w, c->nmnq = q - 1;
                c->fin = Dp; c->finq = q; c->nb++;
                int s = Dp > 0 ? 1 : (Dp < 0 ? -1 : 0);
                if (s) { if (pA[g] && s != pA[g]) nA[g]++; pA[g] = s; if (s > 0 && !premier[g]) premier[g] = q; }
                s = Dg > 0 ? 1 : (Dg < 0 ? -1 : 0);
                if (s) { if (pB[g] && s != pB[g]) nB[g]++; pB[g] = s; }
                if (Dg < 0 && Dp >= 0) nC[g]++;
                qd[g] = q; Dpd[g] = Dp;
            }
            int64_t Rn = R + (int64_t)(m & 1) - (int64_t)((m >> 1) & 1), Tn = T + (int64_t)((m >> 2) & 1) - (int64_t)(m & 1) - (int64_t)((m >> 1) & 1);
            if (Rn != R) { if (Rn == 0) egalR++; else { int s = Rn > 0 ? 1 : -1; if (sR && s != sR) meneR++; sR = s; } R = Rn; }
            if (Tn != T) { if (Tn == 0) egalT++; else { int s = Tn > 0 ? 1 : -1; if (sT && s != sT) meneT++; sT = s; } T = Tn; }
            CaseE *c = &ce[0][b];
            if (R > c->mx) c->mx = R, c->mxq = q;
            if (R < c->mn) c->mn = R, c->mnq = q;
            if (R * w > c->nmx) c->nmx = R * w, c->nmxq = q;
            if (R * w < c->nmn) c->nmn = R * w, c->nmnq = q;
            c->fin = R; c->finq = q; c->nb++;
            c = &ce[1][b];
            if (T > c->mx) c->mx = T, c->mxq = q;
            if (T < c->mn) c->mn = T, c->mnq = q;
            if (T * w > c->nmx) c->nmx = T * w, c->nmxq = q;
            if (T * w < c->nmn) c->nmn = T * w, c->nmnq = q;
            c->fin = T; c->finq = q; c->nb++;
        }
        tampon[0] = seg[S - 3]; tampon[1] = seg[S - 2]; tampon[2] = seg[S - 1];
    }
    while (ij < nj) { JALON(jal[ij]); ij++; }
    { double lq = lnprec; if ((double)B > prec) AVANCE((double)B);
      for (int g = 0; g < 3; g++) { double d_ = (double)(off[g] + (long double)k[g] - SH[g] * I); TEMPS(g, prec, lq, d_); } }
    for (int g = 0; g < 3; g++)
        fprintf(f, "fin %d %llu %llu %.9f %llu %llu %llu %llu %.12Lf %.3e\n", 2 * g + 2, (unsigned long long)k[g], (unsigned long long)qd[g], Dpd[g], (unsigned long long)premier[g],
                (unsigned long long)nA[g], (unsigned long long)nB[g], (unsigned long long)nC[g], haut[g], pres[g]);
    fprintf(f, "course R %lld %d %llu %llu %.12Lf %.12Lf\n", (long long)R, sR, (unsigned long long)meneR, (unsigned long long)egalR, posR, negR);
    fprintf(f, "course T %lld %d %llu %llu %.12Lf %.12Lf\n", (long long)T, sT, (unsigned long long)meneT, (unsigned long long)egalT, posT, negT);
    fprintf(f, "integrale %.9Lf\n", I);
    for (int b = 0; b < ncases; b++) {
        for (int g = 0; g < 3; g++) if (cd[g][b].nb)
            fprintf(f, "case %d %d %llu %.4f %llu %.4f %llu %.4f %llu %.6f %llu %.6f %llu\n", b, 2 * g + 2, (unsigned long long)cd[g][b].nb, cd[g][b].mx, (unsigned long long)cd[g][b].mxq,
                    cd[g][b].mn, (unsigned long long)cd[g][b].mnq, cd[g][b].fin, (unsigned long long)cd[g][b].finq, cd[g][b].nmx, (unsigned long long)cd[g][b].nmxq, cd[g][b].nmn, (unsigned long long)cd[g][b].nmnq);
        for (int g = 0; g < 2; g++) if (ce[g][b].nb)
            fprintf(f, "case %d %c %llu %lld %llu %lld %llu %lld %llu %.6f %llu %.6f %llu\n", b, g ? 'T' : 'R', (unsigned long long)ce[g][b].nb, (long long)ce[g][b].mx, (unsigned long long)ce[g][b].mxq,
                    (long long)ce[g][b].mn, (unsigned long long)ce[g][b].mnq, (long long)ce[g][b].fin, (unsigned long long)ce[g][b].finq, ce[g][b].nmx, (unsigned long long)ce[g][b].nmxq, ce[g][b].nmn, (unsigned long long)ce[g][b].nmnq);
    }
    fprintf(fz, "fini\n"); fclose(fz);
    fclose(f);
    return 0;
}
