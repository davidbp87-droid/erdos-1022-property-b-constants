#include <stdio.h>
#include <stdint.h>
#include <string.h>
// Enumerate all 3-uniform families on 7 labelled vertices with exactly 7 edges
// (m(3)=7 is classical; families with <7 edges are 2-colourable, and the
// ratio condition count(X)<=|X| for X=V forces <=7 edges).
// Count those with count(X)<=|X| for all X and no property B.
static int triples[35][3];
static int edge_mask[7];
static long long total=0, ratio_ok=0, extremal=0;
static void check(void){
    total++;
    // subset ratio condition
    for(int X=1;X<128;X++){
        int cnt=0;
        for(int i=0;i<7;i++) if((edge_mask[i]&~X)==0) cnt++;
        if(cnt>__builtin_popcount(X)) return;
    }
    ratio_ok++;
    // property B: some 2-colouring with no monochromatic edge
    for(int col=0;col<128;col++){
        int bad=0;
        for(int i=0;i<7;i++){
            int m=edge_mask[i];
            if((m&col)==m || (m&col)==0){ bad=1; break; }
        }
        if(!bad) return; // colourable
    }
    extremal++;
}
static void rec(int start,int chosen){
    if(chosen==7){ check(); return; }
    for(int i=start;i<=35-(7-chosen);i++){
        edge_mask[chosen]=(1<<triples[i][0])|(1<<triples[i][1])|(1<<triples[i][2]);
        rec(i+1,chosen+1);
    }
}
int main(void){
    int idx=0;
    for(int a=0;a<7;a++)for(int b=a+1;b<7;b++)for(int c=b+1;c<7;c++){
        triples[idx][0]=a;triples[idx][1]=b;triples[idx][2]=c;idx++;
    }
    rec(0,0);
    printf("{\"families_checked\": %lld, \"ratio_le_1\": %lld, \"extremal_non_2colourable\": %lld}\n",
           total,ratio_ok,extremal);
    return 0;
}
