/* phrase_motifs_pres.c : le même programme que phrase_motifs.c, à quatre lignes près (cherchez SEUIL et fz). Il écrit la même sortie, octet pour octet,
   et en plus, dans un fichier « sortie.pres », chaque motif où D passe à moins de 2e-5 de zéro : la sorte (A, B ou Q), le nombre q, le compte en q, puis D
   avant et après avoir compté le motif. phrase_motifs.py recalcule ces valeurs-là avec soixante chiffres, pour que le signe ne dépende pas de l'arrondi.

   cc -O2 -o phrase_motifs_pres phrase_motifs_pres.c -lm */
/* La « phrase » pour les triplets et les quadruplets de nombres premiers, et la course des deux sortes de triplets.

   Trois motifs, comptés par leur plus grand nombre q <= x :
     A : les triplets (q - 6, q - 4, q),        c'est-à-dire (p, p + 2, p + 6) ;
     B : les triplets (q - 6, q - 2, q),        c'est-à-dire (p, p + 4, p + 6) ;
     Q : les quadruplets (q - 8, q - 6, q - 2, q), c'est-à-dire (p, p + 2, p + 6, p + 8).
   Hardy et Littlewood prévoient C3 * intégrale de 2 à x de dt/ln³t pour A comme pour B (la même constante), et
   C4 * intégrale de 2 à x de dt/ln⁴t pour Q. On suit, sur TOUS les x de A à B :
     D_A, D_B, D_Q : le compte moins la prévision. Entre deux motifs, D ne fait que descendre : son maximum est juste après un
                     motif (x = q) et son minimum juste avant le suivant (x = q - 1) ;
     U(x) = pi_A(x) - pi_B(x) : la course des deux sortes de triplets, des entiers, aucune intégrale.
   Pour chaque case de 0,005 en log10(x) : le plus grand et le plus petit de chaque quantité, avec l'endroit, sa valeur en fin de
   case, et les extrêmes de la même quantité à sa « vraie échelle » : multipliée par ln^(3/2) x / racine(x) pour les triplets et
   pour la course, par ln² x / racine(x) pour les quadruplets (l'écart-type d'un tirage au hasard de même densité est alors une
   constante : racine(C3) ou racine(C4)). Le programme compte aussi les changements de signe de D, les changements de meneur de
   la course, les égalités, et le temps (mesuré en ln x) passé au-dessus de zéro.

   Les valeurs sont « globales » : un petit fichier d'état, écrit par phrase_motifs.py, donne les comptes en A, les valeurs de D
   en A, D après le dernier motif avant A, et le dernier meneur. Sans fichier d'état, tout est compté à partir de A (« local »).

   cc -O2 -o phrase_motifs phrase_motifs.c -lm
   ./phrase_motifs 10000 500000000000 morceau_a.txt etat_a.txt            (A, B, sortie, état en A ; A pair, A >= 100)  */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>

#define S (1u << 18)                 /* impairs par segment */
#define ORIGINE 1e4                  /* les cases de log10 partent de 10^4 */
#define PAR_DECADE 200
#define SEUIL 2e-5                   /* phrase_motifs_pres.c : on note à part chaque motif où |D| passe sous ce seuil */
#define C3 2.8582485957192204324301346607263821707663L      /* (9/2) produit sur p >= 5 de p² (p - 3) / (p - 1)³ */
#define C4 4.1511808632374157571652855619596284117734L      /* (27/2) produit sur p >= 5 de p³ (p - 4) / (p - 1)⁴ */
static const double G1 = 0.21132486540518711775, G2 = 0.78867513459481288225;   /* les deux points de Gauss sur [0, 1] */

typedef struct { double mx, mn, fin, nmx, nmn; uint64_t mxq, mnq, finq, nmxq, nmnq, nb; } CaseD;
typedef struct { int64_t mx, mn, fin; double nmx, nmn; uint64_t mxq, mnq, finq, nmxq, nmnq, nb; } CaseE;

static int cmp64(const void *a, const void *b) { uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b; return x < y ? -1 : x > y; }

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage : %s A B sortie [etat]\n", argv[0]); return 1; }
    uint64_t A = strtoull(argv[1], 0, 10), B = strtoull(argv[2], 0, 10);
    if (A < 100 || (A & 1) || B <= A) { fprintf(stderr, "il faut A pair, A >= 100, B > A\n"); return 1; }
    const long double SH[3] = { C3, C3, C4 };
    static const char NOM[3] = { 'A', 'B', 'Q' };
    /* l'état en A */
    uint64_t K0[3] = { 0, 0, 0 }, k[3] = { 0, 0, 0 };
    long double off[3] = { 0, 0, 0 };
    double Dp0[3] = { 0, 0, 0 };
    int sU = 0, local = 1;
    if (argc > 4) {
        FILE *e = fopen(argv[4], "r"); unsigned long long a, k0, k1, k2;
        if (!e || fscanf(e, "%llu %llu %llu %llu %Lf %Lf %Lf %lf %lf %lf %d", &a, &k0, &k1, &k2, &off[0], &off[1], &off[2], &Dp0[0], &Dp0[1], &Dp0[2], &sU) != 11 || a != A) {
            fprintf(stderr, "fichier d'état illisible, ou écrit pour un autre A\n"); return 1; }
        fclose(e); K0[0] = k0; K0[1] = k1; K0[2] = k2; local = 0;
    }
    int64_t U = (int64_t)K0[0] - (int64_t)K0[1];
    int pA[3];                                                    /* signe de D juste après le dernier motif */
    for (int g = 0; g < 3; g++) pA[g] = local ? 0 : (Dp0[g] > 0 ? 1 : (Dp0[g] < 0 ? -1 : 0));
    uint64_t nA[3] = { 0, 0, 0 }, nC[3] = { 0, 0, 0 }, premier[3] = { 0, 0, 0 }, qd[3] = { 0, 0, 0 };
    double Dpd[3] = { Dp0[0], Dp0[1], Dp0[2] };
    double pres[3] = { 1e300, 1e300, 1e300 };                    /* le plus près de zéro que D soit passé à un motif */
    long double haut[3] = { 0, 0, 0 };                            /* le temps (en ln x) passé par D au-dessus de zéro */
    double tq[3], tl[3], tD[3];
    uint64_t meneU = 0, egalU = 0;
    long double posU = 0, negU = 0;

    /* les nombres premiers impairs jusqu'à racine de B */
    uint32_t r = (uint32_t)sqrtl((long double)B) + 2;
    unsigned char *petit = calloc(r + 1, 1);
    uint32_t np = 0, *pr = malloc(sizeof(uint32_t) * (r / 2 + 10));
    for (uint32_t i = 3; i <= r; i += 2) if (!petit[i]) { pr[np++] = i; for (uint64_t j = (uint64_t)i * i; j <= r; j += 2 * i) petit[j] = 1; }
    free(petit);
    uint32_t *suiv = malloc(sizeof(uint32_t) * np), *saut = malloc(sizeof(uint32_t) * np);
    uint64_t base = A - 7;                                        /* premier impair criblé : q - 8 est connu pour tout q > A */
    for (uint32_t j = 0; j < np; j++) {
        uint64_t p = pr[j], m = p * p;
        if (m < base) { m = (base + p - 1) / p * p; if (!(m & 1)) m += p; }
        saut[j] = (uint32_t)((m - base) / 2 / S);
        suiv[j] = (uint32_t)((m - base) / 2 % S);
    }

    int ncases = (int)(log10((double)B / ORIGINE) * PAR_DECADE) + 2;
    CaseD *cd[3]; CaseE *ce;
    for (int g = 0; g < 3; g++) { cd[g] = calloc(ncases, sizeof(CaseD)); for (int i = 0; i < ncases; i++) cd[g][i].mx = cd[g][i].nmx = -1e300, cd[g][i].mn = cd[g][i].nmn = 1e300; }
    ce = calloc(ncases, sizeof(CaseE)); for (int i = 0; i < ncases; i++) ce[i].mx = INT64_MIN, ce[i].mn = INT64_MAX, ce[i].nmx = -1e300, ce[i].nmn = 1e300;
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
    fprintf(f, "# A %llu B %llu %s etat %llu %llu %llu %.12Lf %.12Lf %.12Lf %.12f %.12f %.12f %d\n", (unsigned long long)A, (unsigned long long)B, local ? "local" : "global",
            (unsigned long long)K0[0], (unsigned long long)K0[1], (unsigned long long)K0[2], off[0], off[1], off[2], Dp0[0], Dp0[1], Dp0[2], sU);

    unsigned char *tampon = malloc(S + 4), *seg = tampon + 4;     /* les quatre impairs d'avant le segment restent sous la main */
    tampon[0] = tampon[1] = tampon[2] = tampon[3] = 1;
    long double I3 = 0, I4 = 0;                                   /* intégrales de dt/ln³t et de dt/ln⁴t depuis A */
    double prec = (double)A, lnprec = log((double)A);
    for (int g = 0; g < 3; g++) tq[g] = prec, tl[g] = lnprec, tD[g] = (double)off[g];

/* avance les deux intégrales de prec à xx (deux points de Gauss par tronçon ; les longs tronçons, aux petits x, sont recoupés) */
#define AVANCE(xx) do { double x_ = (xx), h_ = x_ - prec; int n_ = 1 + (int)(5000.0 * h_ / prec); double pas_ = h_ / n_, s3_ = 0, s4_ = 0; \
        for (int j_ = 0; j_ < n_; j_++) { double a_ = prec + j_ * pas_, l1_ = log(a_ + pas_ * G1), l2_ = log(a_ + pas_ * G2), u1_ = 1.0 / (l1_ * l1_ * l1_), u2_ = 1.0 / (l2_ * l2_ * l2_); \
            s3_ += u1_ + u2_; s4_ += u1_ / l1_ + u2_ / l2_; } \
        I3 += (long double)(0.5 * pas_ * s3_); I4 += (long double)(0.5 * pas_ * s4_); lq = log(x_); \
        double dl_ = lq - lnprec; if (U > 0) posU += dl_; else if (U < 0) negU += dl_; \
        prec = x_; lnprec = lq; } while (0)
#define TEMPS(g, xfin, lfin, dfin) do { if (tD[g] > 0) { double fin__ = (dfin); \
        if (fin__ >= 0) haut[g] += (lfin) - tl[g]; else haut[g] += log(tq[g] + ((xfin) - tq[g]) * tD[g] / (tD[g] - fin__)) - tl[g]; } } while (0)
#define INTEG(g) ((g) < 2 ? I3 : I4)
#define JALON(X) do { double lq; AVANCE((double)(X)); \
        for (int g_ = 0; g_ < 3; g_++) { double d_ = (double)(off[g_] + (long double)k[g_] - SH[g_] * INTEG(g_)); TEMPS(g_, prec, lq, d_); tq[g_] = prec; tl[g_] = lq; tD[g_] = d_; } \
        fprintf(f, "jalon %llu %llu %llu %llu  %llu %llu  %llu %llu  %llu %llu  %llu %llu  %.12Lf %.12Lf  %.9Lf %.9Lf  %llu %llu %llu  %.12Lf %.12Lf %.12Lf\n", (unsigned long long)(X), \
            (unsigned long long)k[0], (unsigned long long)k[1], (unsigned long long)k[2], (unsigned long long)nA[0], (unsigned long long)nC[0], \
            (unsigned long long)nA[1], (unsigned long long)nC[1], (unsigned long long)nA[2], (unsigned long long)nC[2], \
            (unsigned long long)meneU, (unsigned long long)egalU, posU, negU, I3, I4, (unsigned long long)qd[0], (unsigned long long)qd[1], (unsigned long long)qd[2], haut[0], haut[1], haut[2]); } while (0)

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
            if (seg[i] || seg[(int)i - 3]) continue;               /* q et q - 6 sont premiers */
            unsigned m = (unsigned)(!seg[(int)i - 2]) | ((unsigned)(!seg[(int)i - 1]) << 1);       /* q - 4 premier : A ; q - 2 premier : B */
            if (!m) continue;
            if ((m & 2) && !seg[(int)i - 4]) m |= 4;               /* B et q - 8 premier : quadruplet */
            uint64_t q = base + 2ull * i;
            if (q <= A) continue;
            while (ij < nj && q > jal[ij]) { JALON(jal[ij]); ij++; }
            double lq;
            AVANCE((double)q);
            int b = (int)((lq - lorig) * inv);
            if (b < 0) b = 0;
            double rq = sqrt((double)q), w3 = lq * sqrt(lq) / rq, w4 = lq * lq / rq, i3 = 1.0 / (lq * lq * lq), i4 = i3 / lq;
            for (int g = 0; g < 3; g++) if (m & (1u << g)) {
                double w = g < 2 ? w3 : w4;
                long double gauche = off[g] + (long double)k[g] - SH[g] * INTEG(g);      /* D quand x arrive sur q, le motif pas encore compté */
                double Dg = (double)gauche, Dm = (double)(gauche + SH[g] * (g < 2 ? i3 : i4)), Dp = (double)(gauche + 1);   /* Dm : en x = q - 1 ; Dp : en x = q */
                k[g]++;
                if (fabs(Dp) < SEUIL || fabs(Dg) < SEUIL)                         /* le seul ajout : noter les motifs où D frôle zéro */
                    fprintf(fz, "pres %c %llu %llu %.6e %.6e\n", NOM[g], (unsigned long long)q, (unsigned long long)(K0[g] + k[g]), Dg, Dp);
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
                if (Dg < 0 && Dp >= 0) nC[g]++;
                qd[g] = q; Dpd[g] = Dp;
            }
            int64_t Un = U + (int64_t)(m & 1) - (int64_t)((m >> 1) & 1);
            if (Un != U) { if (Un == 0) egalU++; else { int s = Un > 0 ? 1 : -1; if (sU && s != sU) meneU++; sU = s; } U = Un; }
            CaseE *c = &ce[b];
            if (U > c->mx) c->mx = U, c->mxq = q;
            if (U < c->mn) c->mn = U, c->mnq = q;
            if (U * w3 > c->nmx) c->nmx = U * w3, c->nmxq = q;
            if (U * w3 < c->nmn) c->nmn = U * w3, c->nmnq = q;
            c->fin = U; c->finq = q; c->nb++;
        }
        tampon[0] = seg[S - 4]; tampon[1] = seg[S - 3]; tampon[2] = seg[S - 2]; tampon[3] = seg[S - 1];
    }
    while (ij < nj) { JALON(jal[ij]); ij++; }
    { double lq = lnprec; if ((double)B > prec) AVANCE((double)B);
      for (int g = 0; g < 3; g++) { double d_ = (double)(off[g] + (long double)k[g] - SH[g] * INTEG(g)); TEMPS(g, prec, lq, d_); } }
    for (int g = 0; g < 3; g++)
        fprintf(f, "fin %c %llu %llu %.9f %llu %llu %llu %.12Lf %.3e\n", NOM[g], (unsigned long long)k[g], (unsigned long long)qd[g], Dpd[g], (unsigned long long)premier[g],
                (unsigned long long)nA[g], (unsigned long long)nC[g], haut[g], pres[g]);
    fprintf(f, "course U %lld %d %llu %llu %.12Lf %.12Lf\n", (long long)U, sU, (unsigned long long)meneU, (unsigned long long)egalU, posU, negU);
    fprintf(f, "integrale %.9Lf %.9Lf\n", I3, I4);
    for (int b = 0; b < ncases; b++) {
        for (int g = 0; g < 3; g++) if (cd[g][b].nb)
            fprintf(f, "case %d %c %llu %.4f %llu %.4f %llu %.4f %llu %.6f %llu %.6f %llu\n", b, NOM[g], (unsigned long long)cd[g][b].nb, cd[g][b].mx, (unsigned long long)cd[g][b].mxq,
                    cd[g][b].mn, (unsigned long long)cd[g][b].mnq, cd[g][b].fin, (unsigned long long)cd[g][b].finq, cd[g][b].nmx, (unsigned long long)cd[g][b].nmxq, cd[g][b].nmn, (unsigned long long)cd[g][b].nmnq);
        if (ce[b].nb)
            fprintf(f, "case %d U %llu %lld %llu %lld %llu %lld %llu %.6f %llu %.6f %llu\n", b, (unsigned long long)ce[b].nb, (long long)ce[b].mx, (unsigned long long)ce[b].mxq,
                    (long long)ce[b].mn, (unsigned long long)ce[b].mnq, (long long)ce[b].fin, (unsigned long long)ce[b].finq, ce[b].nmx, (unsigned long long)ce[b].nmxq, ce[b].nmn, (unsigned long long)ce[b].nmnq);
    }
    fprintf(fz, "fini\n"); fclose(fz);
    fclose(f);
    return 0;
}
