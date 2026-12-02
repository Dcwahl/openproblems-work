/* Same split as split2.c but with 1_P(n) replaced by its expected value (d/phi(d))/log n for n = 1 mod d.
   If the model's shares match the prime data at the same X, the gap to the limit is a finite-size effect. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int argc, char **argv) {
    int K = atoi(argv[1]); unsigned long X = 1; for (int i = 0; i < K; i++) X *= 10;
    unsigned *phi = malloc((X + 1) * sizeof(unsigned));
    for (unsigned long i = 0; i <= X; i++) phi[i] = i;
    for (unsigned long i = 2; i <= X; i++) if (phi[i] == i) for (unsigned long j = i; j <= X; j += i) phi[j] -= phi[j] / i;
    double T = 0, H = 0, Sq = 0;
    for (unsigned long d = 1; d <= X; d++) {
        double w = 1.0 / phi[d];
        double c = sqrt((double)X / d); if (c > d - 1) c = d - 1;
        for (unsigned long a = 1; d * a <= X; a++) {
            double ua = 1.0 / (a * log((double)(d * a + 1)));
            unsigned long bmax = X / (d * a);
            for (unsigned long b = 1; b <= bmax; b++) {
                double v = w * ua / (b * log((double)(d * b + 1)));
                T += v;
                if (d > a && d > b) { H += v; if (a <= c && b <= c) Sq += v; }
            }
        }
    }
    printf("model X=10^%d  T/logX=%.4f  hard=%.4f  squares=%.4f\n", K, T / log((double)X), H / T, Sq / T);
    return 0;
}
