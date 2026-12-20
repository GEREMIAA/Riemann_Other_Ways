/* constante_erreur.c : la constante de l'erreur que majore la démonstration, calculée à part
 *
 * Dans la preuve en Lean (dépôt lsernau/grh-lean, voir verification/definition_de_l_erreur.md) :
 *     primeError d M x = somme des l(n)/n pour n <= x  -  (somme des l(n) pour n <= x) / x  -  ln x / phi(M)  -  C(d, M)
 *     C(d, M) = partie réelle de logDerivMean d M 1
 *             = ( somme sur les caractères xi modulo M de [ L'/L(1, xi·(·/d)) - L~'/L~(1, xi) ]  -  1 ) / phi(M)
 * où (·/d) est le symbole de Legendre, xi·(·/d) un caractère modulo M·d, et L~ = L sauf pour le caractère principal,
 * où L~(s) = (s - 1) L(s) : là, L~'/L~(1) = gamma + somme des ln p / (p - 1) sur les p premiers qui divisent M.
 *
 * Ici M = 18480 = 16·3·5·7·11 (phi = 3840). Le programme calcule les 3839 + 3840 valeurs L(1) et L'(1) par
 *     L(1, chi) = -(1/q) somme des chi(a) psi(a/q),      L'(1, chi) = -ln q · L(1, chi) - (1/q) somme des chi(a) g1(a/q),
 * pour a de 1 à q (q = M ou M·d), où psi est la fonction digamma et g1 la première constante de Stieltjes généralisée :
 *     zeta(s, x) = 1/(s - 1) - psi(x) - g1(x)(s - 1) + …      (fonction zêta de Hurwitz).
 * Les a sont rangés par classe modulo M, puis une transformée de Fourier sur le groupe (Z/M)* donne tous les caractères.
 *
 * Contrôles : psi(1) = -gamma et g1(1) = -0,0728158454836767 ; L(1) et L'/L(1) du caractère modulo 4 (formules closes) ;
 * et, pour le caractère de Legendre, h = L(1, (·/d)) racine(d) / pi doit être un entier : le nombre de classes de Q(racine(-d)).
 *
 * usage : gcc -O2 -o constante_erreur constante_erreur.c -lm ; ./constante_erreur 9239 [46199 …]
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>

typedef long double ld;
#define M 18480
#define PHI 3840
static const int ORD[6] = {2, 4, 2, 4, 6, 10};
static const ld PIl = 3.14159265358979323846264338327950288L;
static const ld GAMMAl = 0.57721566490153286060651209008240243L;

/* nombres de Bernoulli B_2 … B_24 */
static const ld B2K[12] = {1.0L / 6, -1.0L / 30, 1.0L / 42, -1.0L / 30, 5.0L / 66, -691.0L / 2730, 7.0L / 6, -3617.0L / 510,
                           43867.0L / 798, -174611.0L / 330, 854513.0L / 138, -236364091.0L / 2730};

static ld digamma_ld(ld z) {                 /* z > 0 */
    ld s = 0;
    while (z < 40) { s -= 1 / z; z += 1; }
    ld z2 = 1 / (z * z), t = z2, r = logl(z) - 1 / (2 * z);
    for (int k = 1; k <= 12; k++) { r -= B2K[k - 1] / (2 * k) * t; t *= z2; }
    return s + r;
}
static ld stieltjes1_ld(ld z) {              /* g1(z), z > 0 */
    ld s = 0;
    while (z < 40) { s += logl(z) / z; z += 1; }
    ld lz = logl(z), z2 = 1 / (z * z), t = z2, r = -lz * lz / 2 + lz / (2 * z), H = 0;
    for (int k = 1; k <= 12; k++) {
        H += 1.0L / (2 * k - 1);             /* H_(2k-1) = H_(2k-2) + 1/(2k-1) */
        r += B2K[k - 1] / (2 * k) * (lz - H) * t; t *= z2;
        H += 1.0L / (2 * k);
    }
    return s + r;
}

/* approximation de Tchebychev sur [0, 1] de h0(x) = psi(1 + x) et h1(x) = g1(1 + x) */
#define NC 48
static double c0[NC], c1[NC];
static void prepare(void) {
    ld f0[NC], f1[NC];
    for (int j = 0; j < NC; j++) { ld t = cosl(PIl * (j + 0.5L) / NC), x = (t + 1) / 2; f0[j] = digamma_ld(1 + x); f1[j] = stieltjes1_ld(1 + x); }
    for (int k = 0; k < NC; k++) {
        ld a = 0, b = 0;
        for (int j = 0; j < NC; j++) { ld w = cosl(PIl * k * (j + 0.5L) / NC); a += f0[j] * w; b += f1[j] * w; }
        c0[k] = (double)(a * 2 / NC); c1[k] = (double)(b * 2 / NC);
    }
}
static inline void lisses(double x, double *h0, double *h1) {        /* Clenshaw */
    double t = 2 * x - 1, t2 = 2 * t, a1 = 0, a2 = 0, b1 = 0, b2 = 0;
    for (int k = NC - 1; k >= 1; k--) { double a = t2 * a1 - a2 + c0[k]; a2 = a1; a1 = a; double b = t2 * b1 - b2 + c1[k]; b2 = b1; b1 = b; }
    *h0 = t * a1 - a2 + c0[0] / 2; *h1 = t * b1 - b2 + c1[0] / 2;
}

/* coordonnées d'un a premier à M dans (Z/16)* x (Z/3)* x (Z/5)* x (Z/7)* x (Z/11)* */
static int idx_of[M];
static void coordonnees(void) {
    for (int a = 0; a < M; a++) idx_of[a] = -1;
    for (int e0 = 0; e0 < 2; e0++) for (int e1 = 0; e1 < 4; e1++) for (int e2 = 0; e2 < 2; e2++)
    for (int e3 = 0; e3 < 4; e3++) for (int e4 = 0; e4 < 6; e4++) for (int e5 = 0; e5 < 10; e5++) {
        int r16 = 1; for (int i = 0; i < e1; i++) r16 = r16 * 5 % 16; if (e0) r16 = (16 - r16) % 16;
        int r3 = 1; for (int i = 0; i < e2; i++) r3 = r3 * 2 % 3;
        int r5 = 1; for (int i = 0; i < e3; i++) r5 = r5 * 2 % 5;
        int r7 = 1; for (int i = 0; i < e4; i++) r7 = r7 * 3 % 7;
        int r11 = 1; for (int i = 0; i < e5; i++) r11 = r11 * 2 % 11;
        int a = -1;
        for (int x = 1; x < M; x++) if (x % 16 == r16 && x % 3 == r3 && x % 5 == r5 && x % 7 == r7 && x % 11 == r11) { a = x; break; }
        idx_of[a] = ((((e0 * 4 + e1) * 2 + e2) * 4 + e3) * 6 + e4) * 10 + e5;
    }
}
/* transformée de Fourier sur le groupe : T[k] = somme sur r de xi_k(r) G[r] */
static void fourier(const ld *G, complex long double *T) {
    static complex long double A[PHI], Bf[PHI];
    for (int i = 0; i < PHI; i++) A[i] = G[i];
    int stride = PHI;
    for (int ax = 0; ax < 6; ax++) {
        int n = ORD[ax]; stride /= n;
        for (int base = 0; base < PHI; base++) {
            if ((base / stride) % n != 0) continue;          /* un représentant par droite parallèle à l'axe */
            for (int k = 0; k < n; k++) {
                complex long double s = 0;
                for (int j = 0; j < n; j++) s += A[base + j * stride] * cexpl(2 * PIl * I * (ld)(k * j % n) / n);
                Bf[base + k * stride] = s;
            }
        }
        memcpy(A, Bf, sizeof(A));
    }
    memcpy(T, A, sizeof(A));
}

int main(int argc, char **argv) {
    prepare(); coordonnees();
    /* contrôles des deux fonctions */
    double h0, h1; lisses(0.0, &h0, &h1);
    printf("Contrôles\n");
    printf("  psi(1) = %.18Lf   (attendu -0,577215664901532861)   ; par Tchebychev : %.16f\n", digamma_ld(1), h0);
    printf("  g1(1)  = %.18Lf   (attendu -0,072815845483676725)   ; par Tchebychev : %.16f\n", stieltjes1_ld(1), h1);
    { double worst = 0; for (int i = 1; i <= 1000; i++) { double x = i / 1000.0; lisses(x, &h0, &h1);
        double e0 = fabs(h0 - (double)digamma_ld(1 + (ld)x)), e1 = fabs(h1 - (double)stieltjes1_ld(1 + (ld)x)); if (e0 > worst) worst = e0; if (e1 > worst) worst = e1; }
      printf("  écart maximal de l'approximation de Tchebychev sur [0, 1] : %.1e\n", worst); }

    /* --- les caractères modulo M --- */
    static ld G0[PHI], G1[PHI];
    static complex long double A[PHI], Bq[PHI];
    for (int a = 1; a < M; a++) if (idx_of[a] >= 0) { ld x = (ld)a / M; G0[idx_of[a]] = digamma_ld(x); G1[idx_of[a]] = stieltjes1_ld(x); }
    fourier(G0, A); fourier(G1, Bq);
    ld S1 = 0, imS1 = 0; ld lnM = logl((ld)M);
    for (int k = 1; k < PHI; k++) { complex long double q = -lnM + Bq[k] / A[k]; S1 += creall(q); imS1 += cimagl(q); }
    /* le caractère modulo 4 : indices (1,0,0,0,0,0) */
    { int k = 1 * (PHI / 2); complex long double L = -A[k] / M, q = -lnM + Bq[k] / A[k];
      ld Lth = PIl / 4 * (4.0L / 3) * (4.0L / 5) * (8.0L / 7) * (12.0L / 11);
      ld qth = GAMMAl + 2 * logl(2) + 3 * logl(PIl) - 4 * lgammal(0.25L) - logl(3) / 4 + logl(5) / 4 - logl(7) / 8 - logl(11) / 12;
      printf("  caractère modulo 4, vu modulo M : L(1) = %.16Lf (attendu %.16Lf) ; L'/L(1) = %.16Lf (attendu %.16Lf)\n", creall(L), Lth, creall(q), qth); }
    ld principal = GAMMAl + logl(2) / 1 + logl(3) / 2 + logl(5) / 4 + logl(7) / 6 + logl(11) / 10;
    printf("\nCaractères modulo M = %d\n", M);
    printf("  somme des L'/L(1, xi) sur les %d caractères non principaux : %.15Lf   (partie imaginaire : %.1Le)\n", PHI - 1, S1, imS1);
    printf("  caractère principal : gamma + somme des ln p/(p - 1) = %.15Lf\n", principal);

    /* --- pour chaque d : les caractères tordus, modulo M d --- */
    for (int ia = 1; ia < argc; ia++) {
        long d = atol(argv[ia]);
        if (d % M != 9239 % M && d != 9239) fprintf(stderr, "attention : d = %ld n'est pas congru à 9239 modulo %d\n", d, M);
        signed char *leg = calloc((size_t)d, 1);
        for (long x = 1; x < d; x++) leg[x] = -1;
        for (long x = 1; x < d; x++) leg[(long)((unsigned long long)x * x % d)] = 1;
        leg[0] = 0;
        long double q = (long double)M * d; double qd = (double)q;
        long Mmodd = M % d;
        static ld H0[PHI], H1[PHI];
        memset(H0, 0, sizeof(H0)); memset(H1, 0, sizeof(H1));
        long termes = 0;
        for (int r = 1; r < M; r++) {
            int ix = idx_of[r]; if (ix < 0) continue;
            ld s0 = 0, s1 = 0;                               /* parties singulières : -1/x et ln(x)/x */
            double t0 = 0, t1 = 0;                           /* parties lisses, sommées par paquets */
            long amod = r % d; double a = r;
            for (long t = 0; t < d; t++) {
                int s = leg[amod];
                if (s) {
                    double x = a / qd, u0, u1; lisses(x, &u0, &u1);
                    ld xl = (ld)a / q;
                    if (s > 0) { s0 -= 1 / xl; s1 += logl(xl) / xl; t0 += u0; t1 += u1; }
                    else       { s0 += 1 / xl; s1 -= logl(xl) / xl; t0 -= u0; t1 -= u1; }
                    termes++;
                }
                amod += Mmodd; if (amod >= d) amod -= d; a += M;
                if ((t & 4095) == 4095) { s0 += t0; s1 += t1; t0 = t1 = 0; }
            }
            H0[ix] = s0 + t0; H1[ix] = s1 + t1;
        }
        free(leg);
        fourier(H0, A); fourier(H1, Bq);
        ld S2 = 0, imS2 = 0, lnq = logl(q), petit = 1e30L;
        for (int k = 0; k < PHI; k++) { complex long double v = -lnq + Bq[k] / A[k]; S2 += creall(v); imS2 += cimagl(v);
            ld m = cabsl(A[k]) / q; if (m < petit) petit = m; }
        /* le nombre de classes : L(1, (·/d)) = L(1, xi_0 (·/d)) / produit sur p | M de (1 - (p/d)/p) */
        ld L0 = creall(-A[0] / q), prod = 1; int pm[5] = {2, 3, 5, 7, 11};
        for (int i = 0; i < 5; i++) {
            long pp = pm[i] % d; int s = 0; for (long x = 1; x < d && !s; x++) if ((unsigned long long)x * x % d == (unsigned long long)pp) s = 1;
            prod *= 1 - (s ? 1.0L : -1.0L) / pm[i];
        }
        ld h = L0 / prod * sqrtl((ld)d) / PIl;
        ld C = (S2 - S1 - principal - 1) / PHI;
        printf("\nd = %ld   (caractères modulo M·d = %.0Lf ; %ld termes)\n", d, q, termes);
        printf("  somme des L'/L(1, xi·(·/d)) sur les %d caractères : %.15Lf   (partie imaginaire : %.1Le ; plus petit |L(1)| : %.4Lf)\n", PHI, S2, imS2, petit);
        printf("  contrôle : L(1, (·/d)) racine(d)/pi = %.12Lf   (un entier : le nombre de classes de Q(racine(-%ld)))\n", h, d);
        printf("  CONSTANTE C(%ld, %d) = %.15Lf\n", d, M, C);
        fflush(stdout);
    }
    return 0;
}
