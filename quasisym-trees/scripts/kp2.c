/* General fingerprints for tree posets.
   mode "free":   every orientation of every free tree (bit v-1 = 1: par[v] < v), all relations strict.
   mode "rooted": every strict/weak labelling of every rooted tree, root the unique minimum (par[v] < v always;
                  bit v-1 = 1: that cover is strict f(par) < f(v), else weak f(par) <= f(v)).
   Per configuration: FULL = K(x_1..x_n) at random x (mod 2^61-1), and PS_m = K(1,q,...,q^(m-1)) at random q
   for each m given on the command line.  Records: full, ps[0..K-1], tree, orient; merged per tree by FULL.
   usage: kp2 mode treefile n chunk nchunks out m1 m2 ...                                                   */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64; typedef uint32_t u32;
#define P61 ((1ULL<<61)-1)
static inline u64 mulm(u64 a, u64 b){ __uint128_t z=(__uint128_t)a*b; u64 r=((u64)z&P61)+(u64)(z>>61); return r>=P61?r-P61:r; }
static inline u64 addm(u64 a, u64 b){ u64 r=a+b; return r>=P61?r-P61:r; }
static u64 sm_state=20261209ULL;
static u64 splitmix(void){ u64 z=(sm_state+=0x9E3779B97F4A7C15ULL); z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; return z^(z>>31); }
#define MAXN 24
#define MAXK 12
static int rooted;
static u64 eval(int n, const int *par, u32 o, int m, const u64 *w){
  static u64 acc[MAXN][MAXN]; u64 T[MAXN];
  for(int v=0;v<n;v++) memcpy(acc[v], w, m*sizeof(u64));
  for(int v=n-1; v>=1; v--){
    u64 *g=acc[v]; int bit=(o>>(v-1))&1;
    if(!rooted){
      if(bit){ u64 s=0; for(int c=m-1;c>=0;c--){ T[c]=s; s=addm(s,g[c]); } }      /* f(par) < f(v) */
      else   { u64 s=0; for(int c=0;c<m;c++){ T[c]=s; s=addm(s,g[c]); } }        /* f(par) > f(v) */
    } else {
      if(bit){ u64 s=0; for(int c=m-1;c>=0;c--){ T[c]=s; s=addm(s,g[c]); } }      /* strict: f(v) > f(par) */
      else   { u64 s=0; for(int c=m-1;c>=0;c--){ s=addm(s,g[c]); T[c]=s; } }      /* weak:   f(v) >= f(par) */
    }
    u64 *h=acc[par[v]]; for(int c=0;c<m;c++) h[c]=mulm(h[c],T[c]);
  }
  u64 s=0; for(int c=0;c<m;c++) s=addm(s,acc[0][c]); return s;
}
typedef struct { u64 f[1+MAXK]; u32 tree, orient; } rec;
static int K;
static int cmprec(const void*a,const void*b){ u64 x=((const rec*)a)->f[0], y=((const rec*)b)->f[0]; return x<y?-1:x>y; }
int main(int argc, char **argv){
  rooted = !strcmp(argv[1],"rooted"); FILE *ft=fopen(argv[2],"r"); int n=atoi(argv[3]), chunk=atoi(argv[4]), nch=atoi(argv[5]);
  FILE *fo=fopen(argv[6],"wb"); K=argc-7; int ms[MAXK]; for(int i=0;i<K;i++) ms[i]=atoi(argv[7+i]);
  if(n<1||n>MAXN||K>MAXK){ fprintf(stderr,"need 1 <= n <= %d and at most %d values of m\n",MAXN,MAXK); return 1; }
  for(int i=0;i<K;i++) if(ms[i]<0||ms[i]>n){ fprintf(stderr,"each m must satisfy 0 <= m <= n\n"); return 1; }
  u64 x[MAXN], w[MAXK][MAXN]; for(int c=0;c<n;c++) x[c]=splitmix()%P61;
  for(int i=0;i<K;i++){ u64 q=splitmix()%P61; w[i][0]=1; for(int c=1;c<n;c++) w[i][c]=mulm(w[i][c-1],q); }
  u32 NO=1u<<(n-1); rec *R=malloc(sizeof(rec)*NO); int par[MAXN]; char line[1024]; u32 ti=0; u64 nrec=0;
  size_t rsz = sizeof(u64)*(1+K);
  while(fgets(line,sizeof line,ft)){
    if((int)(ti%nch)!=chunk){ ti++; continue; }
    char *p=line; for(int v=0;v<n;v++) par[v]=(int)strtol(p,&p,10);
    for(u32 o=0;o<NO;o++){ R[o].f[0]=eval(n,par,o,n,x); for(int i=0;i<K;i++) R[o].f[1+i]=eval(n,par,o,ms[i],w[i]); R[o].tree=ti; R[o].orient=o; }
    qsort(R,NO,sizeof(rec),cmprec);
    for(u32 o=0;o<NO;o++) if(o==0||R[o].f[0]!=R[o-1].f[0]){ fwrite(R[o].f,rsz,1,fo); fwrite(&R[o].tree,4,1,fo); fwrite(&R[o].orient,4,1,fo); nrec++; }
    ti++;
  }
  fclose(fo); fprintf(stderr,"chunk %d: %llu records\n",chunk,(unsigned long long)nrec); return 0;
}
