import os,sys
from math import gcd,isqrt
SMALL=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211,223,227,229,233,239,241,251,257,263,269,271,277,281,283,293,307,311,313,317,331,337,347,349,353,359,367,373,379,383,389,397,401,409,419,421,431,433,439,443,449,457,461,463,467,479,487,491,499,503,509,521,523,541,547,557,563,569,571,577,587,593,599,601,607,613,617,619,631,641,643,647,653,659,661,673,677,683,691,701,709,719,727,733,739,743,751,757,761,769,773,787,797,809,811,821,823,827,829,839,853,857,859,863,877,881,883,887,907,911,919,929,937,941,947,953,967,971,977,983,991,997]
PROD=1
for p in SMALL:PROD*=p
BASES=(2,325,9375,28178,450775,9780504,1795265022)
def is_prime(n):
    if n<2:return False
    d=n-1;r=0
    while d%2==0:d//=2;r+=1
    for a in BASES:
        a%=n
        if a==0:continue
        x=pow(a,d,n)
        if x==1 or x==n-1:continue
        for _ in range(r-1):
            x=x*x%n
            if x==n-1:break
        else:return False
    return True
def rho(n):
    if n%2==0:return 2
    c=1
    while True:
        y=2;r=1;q=1;g=1;m=128
        while g==1:
            x=y
            for _ in range(r):y=(y*y+c)%n
            k=0
            while k<r and g==1:
                ys=y
                for _ in range(min(m,r-k)):
                    y=(y*y+c)%n;q=q*abs(x-y)%n
                g=gcd(q,n);k+=m
            r*=2
        if g==n:
            g=1
            while g==1:
                ys=(ys*ys+c)%n;g=gcd(abs(x-ys),n)
        if g!=n:return g
        c+=1
def factor(n,out):
    if n==1:return
    if is_prime(n):out.append(n);return
    s=isqrt(n)
    if s*s==n:factor(s,out);factor(s,out);return
    d=rho(n);factor(d,out);factor(n//d,out)
def sigma(x):
    fac={}
    n=x
    g=gcd(n,PROD)
    if g>1:
        for p in SMALL:
            if p*p>n:break
            if n%p==0:
                e=0
                while n%p==0:n//=p;e+=1
                fac[p]=e
            if n==1:break
    if n>1:
        if n<1000000:
            fac[n]=fac.get(n,0)+1
            s=1
            for p,e in fac.items():s*=(pow(p,e+1)-1)//(p-1)
            return s
        lst=[];factor(n,lst)
        for p in lst:fac[p]=fac.get(p,0)+1
    s=1
    for p,e in fac.items():s*=(pow(p,e+1)-1)//(p-1)
    return s
def main():
    inp=os.listdir('/input')[0]
    data=open('/input/'+inp,'rb').read().split()
    nums=list(map(int,data[1:]))
    cache={}
    res=[]
    for x in nums:
        v=cache.get(x)
        if v is None:v=cache[x]=sigma(x)
        res.append(str(v))
    out='\n'.join(res)+'\n'
    os.makedirs('/output',exist_ok=True)
    open('/output/'+inp[:-3]+'.out','w').write(out)
main()
