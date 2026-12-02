/* d-parametrisation via 1/[p-1,q-1] = sum_{d | gcd} phi(d)/((p-1)(q-1)).  With p-1 = d a, q-1 = d b and d a b <= X:
   T = sum phi(d)/((p-1)(q-1)) over all triples; H = part with d > max(a,b); Sq = part with a,b <= min(d-1, sqrt(X/d)).
   Prints T/log X and the shares H/T, Sq/T (heuristic limits 0.162 and 0.140). Usage: split2 K */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int argc, char **argv) {
    int K = atoi(argv[1]); unsigned long X = 1; for (int i = 0; i < K; i++) X *= 10;
    char *comp = calloc(X + 2, 1); comp[0] = comp[1] = 1;
    for (unsigned long i = 2; i * i <= X + 1; i++) if (!comp[i]) for (unsigned long j = i * i; j <= X + 1; j += i) comp[j] = 1;
    unsigned *phi = malloc((X + 1) * sizeof(unsigned));
    for (unsigned long i = 0; i <= X; i++) phi[i] = i;
    for (unsigned long i = 2; i <= X; i++) if (phi[i] == i) for (unsigned long j = i; j <= X; j += i) phi[j] -= phi[j] / i;
    double T = 0, H = 0, Sq = 0;
    for (unsigned long d = 1; d <= X; d++) {
        double w = (double)phi[d] / ((double)d * d);
        double c = sqrt((double)X / d); if (c > d - 1) c = d - 1;
        for (unsigned long a = 1; d * a <= X; a++) {
            if (comp[d * a + 1]) continue;
            unsigned long bmax = X / (d * a);
            for (unsigned long b = 1; b <= bmax; b++) {
                if (comp[d * b + 1]) continue;
                double v = w / ((double)a * b);
                T += v;
                if (d > a && d > b) { H += v; if (a <= c && b <= c) Sq += v; }
            }
        }
    }
    printf("X=10^%d  T/logX=%.4f  hard=%.4f  squares=%.4f  (limits 0.162, 0.140)\n", K, T / log((double)X), H / T, Sq / T);
    return 0;
}
