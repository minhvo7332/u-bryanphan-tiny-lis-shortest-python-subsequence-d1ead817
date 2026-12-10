from bisect import*
import os
f=os.listdir('/input')[0]
a=map(int,open('/input/'+f).read().split())
o=''
for _ in range(next(a)):
 d=[]
 for _ in range(next(a)):
  x=next(a);j=bisect_left(d,x);d[j:j+1]=x,
 o+=f'{len(d)}\n'
open(f'/output/{f[:-3]}.out','w').write(o)
