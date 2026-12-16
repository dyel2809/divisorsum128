from math import gcd
import os
B=2,3,5,7,11,13,17,19,23,29,31,37
def P(n):
 if n<38:return n in B
 d=n-1;s=0
 while~d&1:d>>=1;s+=1
 for a in B:
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return 0
 return 1
def F(n):
 if P(n):return[n]
 for p in B:
  if n%p<1:return[p]+F(n//p)
 c=1
 while 1:
  x=y=c+1;d=1
  while d<2:
   x=(x*x+c)%n;y=(y*y+c)%n;y=(y*y+c)%n;d=gcd(x-y,n)
  if d<n:return F(d)+F(n//d)
  c+=1
def S(n):
 l=F(n);s=1
 for p in set(l):s*=(p**(l.count(p)+1)-1)//(p-1)
 return s
i=os.listdir('/input')[0]
a=map(int,open('/input/'+i).read().split()[1:])
open('/output/'+i[:-3]+'.out','w').write('\n'.join(str(S(x))for x in a))
