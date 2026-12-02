/* Pairs of primes (p,q), ordered, with lcm(p-1,q-1) <= X, split by g = gcd(p-1,q-1),
   a = (p-1)/g, b = (q-1)/g:  small: g < min(a,b);  hard: g > max(a,b);  middle: otherwise.
   Prints counts / X at X = 10^k.  Usage: split K   (runs X = 10^K) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static unsigned gcdu(unsigned a, unsigned b) { while (b) { unsigned t = a % b; a = b; b = t; } return a; }
int main(int argc, char **argv) {
    int K = atoi(argv[1]); unsigned long X = 1; for (int i = 0; i < K; i++) X *= 10;
    char *comp = calloc(X + 2, 1); comp[0] = comp[1] = 1;
    for (unsigned long i = 2; i * i <= X + 1; i++) if (!comp[i]) for (unsigned long j = i * i; j <= X + 1; j += i) comp[j] = 1;
    unsigned long n_small = 0, n_mid = 0, n_hard = 0;
    for (unsigned long g = 1; g <= X; g++)
        for (unsigned long a = 1; g * a <= X; a++) {
            if (comp[g * a + 1]) continue;
            unsigned long bmax = X / (g * a);
            for (unsigned long b = 1; b <= bmax; b++) {
                if (comp[g * b + 1] || gcdu((unsigned)a, (unsigned)b) != 1) continue;
                if (g < a && g < b) n_small++; else if (g > a && g > b) n_hard++; else n_mid++;
            }
        }
    double t = (double)(n_small + n_mid + n_hard);
    printf("X=10^%d  S2=%.6f  small=%.4f  middle=%.4f  hard=%.4f   (shares; heuristic limit 0.4548 0.3825 0.1627)\n",
           K, t / X, n_small / t, n_mid / t, n_hard / t);
    return 0;
}
