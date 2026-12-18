// Static lifetime audit for the pinned VQCC06 KMB v2 only.
#include <sys/mman.h>
#include <fcntl.h>
#include <unistd.h>
#include <cstring>
#include <cassert>
#include <cstdio>
#include <cstdint>
#include <algorithm>
using B=const unsigned char*;
template<class T> T get(B p){T v;memcpy(&v,p,sizeof v);return v;}
struct Profile {
 bool live[900]={};
 int count=0,hist[61]={},runs=0,first=-1,previous=-2,over=0;
 void touch(int q){if(!live[q])live[q]=true,++count;}
 void tick(int i,int q,bool release){
  ++hist[count];
  if(count>53)++over;
  if(count==60){
   if(first<0)first=i;
   if(previous+1!=i)++runs;
   previous=i;
  }
  if(release&&live[q])live[q]=false,--count;
 }
 void report(const char* label){
  printf("%s first60=%d runs60=%d ops_above53=%d end=%d\n",label,first,runs,over,count);
  for(int j=0;j<=60;j++)if(hist[j])printf("%d:%d ",j,hist[j]);
  puts("");
 }
};
int main(int argc,char** argv){
 int fd=open(argv[1],O_RDONLY);assert(fd>=0);
 auto len=lseek(fd,0,SEEK_END);
 B b=(B)mmap(nullptr,len,PROT_READ,MAP_PRIVATE,fd,0);assert(b!=(B)MAP_FAILED);
 B p=b+112;
 bool fixed[900]={};int total=0;
 for(int i=0;i<4165;i++){
  int n=get<uint64_t>(p);p+=8;
  int k=get<uint32_t>(p);
  if(p[8]=='S'){
   assert(get<uint32_t>(p+4)==12);
   for(int j=0;j<12;j++){
    unsigned q=get<uint32_t>(p+8+k+4*j)^0x80000000u;
    assert(q<900&&!fixed[q]);fixed[q]=true;total++;
   }
  }
  p+=n+8;
 }
 assert(total==840);
 int n=get<uint64_t>(p);assert(n==132046043);
 B ops=p+8,sec[12]={};p=ops+n;
 while(p<b+len){
  auto tag=get<uint64_t>(p),l=get<uint64_t>(p+8);assert(tag<12);
  sec[tag]=p+16;p+=16+l;
 }
 assert(p==b+len);
 int depth=0,idx[4]={},resets=0,conditional=0,ccx=0,peakccx=0;
 Profile safe,optim;
 for(int i=0;i<n;i++){
  int op=ops[i],a=(op>>4)&3;
  if(!a){depth+=(op==0x81)-(op==1);assert(depth>=0);continue;}
  int t=idx[a]++,q=0;
  for(int j=0;j<a;j++){
   q=get<uint32_t>(sec[(a==3?2:a==2?5:7)+j]+4*t);assert(q<900);
   if(!fixed[q])safe.touch(q),optim.touch(q);
  }
  bool reset=(op==0x12||op==0x50||op==0xd0)&&!fixed[q];
  bool guard=depth||(op&128);
  resets+=reset;conditional+=reset&&guard;
  if(a==3){++ccx;peakccx+=safe.count==60;}
  safe.tick(i,q,reset&&!guard);optim.tick(i,q,reset);
 }
 assert(!depth&&idx[1]==727900&&idx[2]==41187478&&idx[3]==318962);
 printf("quantum_ops=%d resets=%d guarded=%d triple_at_peak=%d/%d\n",idx[1]+idx[2]+idx[3],resets,conditional,peakccx,ccx);
 safe.report("unconditional");optim.report("all_resets");
}
