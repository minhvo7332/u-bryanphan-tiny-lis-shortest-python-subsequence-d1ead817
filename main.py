from bisect import*
import os
e=os.getenv
I=e('MAKEFUN_INPUT_DIR','/input');O=e('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
a=map(int,open(I+'/'+f).read().split())
o=''
for _ in range(next(a)):
 d=[]
 for _ in range(next(a)):
  x=next(a);j=bisect_left(d,x);d[j:j+1]=x,
 o+=f'{len(d)}\n'
open(O+'/'+f[:-3]+'.out','w').write(o)
