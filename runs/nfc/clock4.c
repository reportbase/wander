/* NFC run 4 kernel (plans/nfc-plan.md, "Run 4"): one chain of the q-state clock model, J = 1, square lattice, periodic.
   A step: one Metropolis sweep (a step of one place either way), then Wolff clusters about a mirror line at pi*j/q,
   j random in 0..2q-1: while settling until L*L magnets have flipped, then a fixed count giving about L*L a step
   (a size-dependent count was found to bias s, by kernel_check.py, before any run-4 output). Places are k, angles 2*pi*k/q.
   After `settle` steps, each of `measure` steps stores cos(q*Phi) in series[t]; *s_out is the root-mean-square
   neighbour difference (radians, wrapped), averaged over the measured steps. wolff = 0 leaves the clusters out,
   for the kernel's own check only. Written before any run-4 output. */
#include <math.h>
#include <stdint.h>
#include <stdlib.h>

static uint64_t st[4];
static inline uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static uint64_t next(void) {                       /* xoshiro256** */
    uint64_t r = rotl(st[1] * 5, 7) * 9, t = st[1] << 17;
    st[2] ^= st[0]; st[3] ^= st[1]; st[1] ^= st[2]; st[0] ^= st[3]; st[2] ^= t; st[3] = rotl(st[3], 45);
    return r;
}
static inline double unif(void) { return (next() >> 11) * 0x1.0p-53; }
static void seedit(uint64_t s) {                    /* splitmix64 */
    for (int i = 0; i < 4; i++) { uint64_t z = (s += 0x9e3779b97f4a7c15ULL);
        z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL; z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL; st[i] = z ^ (z >> 31); }
}

void run_chain(int q, int L, double T, uint64_t seed, int settle, int measure, int wolff, double *series, double *s_out) {
    int N = L * L;
    int *k = calloc(N, sizeof(int)), *mark = calloc(N, sizeof(int)), *stack = malloc(N * sizeof(int));
    double *ct = malloc(q * sizeof(double)), *stt = malloc(q * sizeof(double)), *dw = malloc(q * sizeof(double));
    for (int i = 0; i < q; i++) { double a = 2 * M_PI * i / q; ct[i] = cos(a); stt[i] = sin(a); dw[i] = a > M_PI ? a - 2 * M_PI : a; }
    seedit(seed);
    int stamp = 0; double s2 = 0, fsum = 0, csum = 0; int nclus = 1;
    for (int step = 0; step < settle + measure; step++) {
        for (int i = 0; i < N; i++) {               /* Metropolis sweep */
            int x = i % L, y = i / L, nb[4] = {y * L + (x + 1) % L, y * L + (x + L - 1) % L, ((y + 1) % L) * L + x, ((y + L - 1) % L) * L + x};
            int kn = (k[i] + ((next() & 1) ? 1 : q - 1)) % q;
            double dE = 0;
            for (int m = 0; m < 4; m++) dE -= ct[(kn - k[nb[m]] + q) % q] - ct[(k[i] - k[nb[m]] + q) % q];
            if (dE <= 0 || unif() < exp(-dE / T)) k[i] = kn;
        }
        /* Wolff clusters. While settling, until N have flipped; from the start of measuring, a fixed count, so that
           about N flip a step: a count that hangs on the clusters' sizes would bias what is measured. */
        if (step == settle) nclus = (int)ceil(N / (fsum / csum));
        int flipped = 0, done = 0;
        while (wolff && (step < settle ? flipped < N : done < nclus)) {
            done++;
            int j = next() % (2 * q); double phi = M_PI * j / q, cphi = cos(phi), sphi = sin(phi);
            stamp++;
            int s0 = next() % N, top = 0;
            /* r is square to the mirror line, (-sin phi, cos phi): the mirror changes the sign of a magnet's part along r */
            mark[s0] = stamp; k[s0] = ((j - k[s0]) % q + q) % q; stack[top++] = s0; flipped++;
            while (top) {
                int i = stack[--top], x = i % L, y = i / L;
                double pi_ = -(-ct[k[i]] * sphi + stt[k[i]] * cphi);   /* the projection before i was flipped */
                int nb[4] = {y * L + (x + 1) % L, y * L + (x + L - 1) % L, ((y + 1) % L) * L + x, ((y + L - 1) % L) * L + x};
                for (int m = 0; m < 4; m++) {
                    int n = nb[m]; if (mark[n] == stamp) continue;
                    double pn = -ct[k[n]] * sphi + stt[k[n]] * cphi, e = pi_ * pn;
                    if (e > 0 && unif() < 1 - exp(-2 * e / T)) {
                        mark[n] = stamp; k[n] = ((j - k[n]) % q + q) % q; stack[top++] = n; flipped++;
                    }
                }
            }
        }
        if (step >= settle / 2 && step < settle) { fsum += flipped; csum += done; }
        if (step >= settle) {
            double C = 0, S = 0, d2 = 0;
            for (int i = 0; i < N; i++) {
                C += ct[k[i]]; S += stt[k[i]];
                int x = i % L, y = i / L;
                double u = dw[(k[i] - k[y * L + (x + 1) % L] + q) % q], v = dw[(k[i] - k[((y + 1) % L) * L + x] + q) % q];
                d2 += 0.5 * (u * u + v * v);
            }
            series[step - settle] = cos(q * atan2(S, C));
            s2 += d2 / N;
        }
    }
    *s_out = sqrt(s2 / measure);
    free(k); free(mark); free(stack); free(ct); free(stt); free(dw);
}
