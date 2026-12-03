/* n-positivity check.  A = sum_{n<=X} w*(n)^2,  Xc = sum w*(n) W(n),  Y = sum W(n)^2,
   W(n) = sum_{e|n, e>=1} kappa_z(e)/log(e+1),  kappa_z(e) = prod_{l<=z} (l/(l-1) if l|e else l(l-2)/(l-1)^2).
   Prints A/(X log X), lower bound (2Xc - Y)/(X log X), optimal-scaling bound Xc^2/(Y X log X).
   Usage: npos K z */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int argc, char **argv) {
    int K = atoi(argv[1]); int z = atoi(argv[2]);
    unsigned long X = 1; for (int i = 0; i < K; i++) X *= 10;
    char *comp = calloc(X + 2, 1); comp[0] = comp[1] = 1;
    for (unsigned long i = 2; i * i <= X + 1; i++) if (!comp[i]) for (unsigned long j = i * i; j <= X + 1; j += i) comp[j] = 1;
    int primes[1000]; int np = 0; for (int l = 2; l <= z; l++) if (!comp[l]) primes[np++] = l;
    unsigned short *om = calloc(X + 1, sizeof(unsigned short));
    double *W = calloc(X + 1, sizeof(double));
    for (unsigned long e = 1; e <= X; e++) {
        int isp = !comp[e + 1];
        double k = 1.0;
        for (int i = 0; i < np; i++) { double l = primes[i]; k *= (e % primes[i] == 0) ? l / (l - 1) : l * (l - 2) / ((l - 1) * (l - 1)); }
        double mu = k / log((double)e + 1.0);
        for (unsigned long n = e; n <= X; n += e) { if (isp) om[n]++; W[n] += mu; }
    }
    double A = 0, Xc = 0, Y = 0;
    for (unsigned long n = 1; n <= X; n++) { double o = om[n]; A += o * o; Xc += o * W[n]; Y += W[n] * W[n]; }
    double nl = (double)X * log((double)X);
    printf("X=10^%d z=%d  M2/logX=%.4f  (2<w,W>-|W|^2)/(XlogX)=%.4f  <w,W>^2/|W|^2/(XlogX)=%.4f  <w,W>/(XL)=%.4f |W|^2/(XL)=%.4f\n",
           K, z, A / nl, (2 * Xc - Y) / nl, Xc * Xc / Y / nl, Xc / nl, Y / nl);
    return 0;
}
