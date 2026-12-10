from bisect import*
import os
p=os.getenv('MAKEFUN_INPUT_DIR','/input');f=os.listdir(p)[0]
a=map(int,open(p+'/'+f).read().split())
o=open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w')
for _ in[0]*next(a):
 d=[]
 for v in[next(a)for _ in[0]*next(a)]:
  j=bisect_left(d,v);d[j:j+1]=[v]
 print(len(d),file=o)
