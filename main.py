import os
from bisect import*
f=os.listdir('/input')[0]
a=[*map(int,open('/input/'+f).read().split())]
t,i=a[0],1
o=[]
for _ in range(t):
 n=a[i];i+=1;d=[]
 for x in a[i:i+n]:
  j=bisect_left(d,x);d[j:j+1]=x,
 i+=n;o+=[len(d)]
open('/output/'+f[:-3]+'.out','w').write('\n'.join(map(str,o))+'\n')
