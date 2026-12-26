"""Rational tests for the two constructions. No third-party libraries."""
from fractions import Fraction as F
from math import gcd

def mediant(left,right):
    a,b=left.numerator,left.denominator
    c,d=right.numerator,right.denominator
    assert c*b-a*d==1
    return F(a+c,b+d)

def address(x):
    # Invert insertion by the Euclidean algorithm on endpoint weights.
    u=2*x.denominator-x.numerator
    v=x.numerator-x.denominator
    w=''
    while u!=v:
        if u>v:
            u-=v
            w+='L'
        else:
            v-=u
            w+='R'
    assert u==1
    return w

selected={F(1),F(2)}
tested=0
def descend(left,right,k):
    global tested
    if k==16:return
    mid=mediant(left,right)
    word=address(mid)
    assert len(word)==k
    tested+=1
    if 'LLL' not in word and 'RRR' not in word:
        selected.add(mid)
        assert left in selected and right in selected
        for parent in left,right:
            q=parent.denominator
            Q=mid.denominator
            # The worst allowed ratio uses 3/4 for a parent and 1 for a child.
            # Bound e from below by the first five Taylor terms, 65/24.
            assert F(4*Q,3*q)*F(24,65)**(Q-q)<1
    descend(left,mid,k+1)
    descend(mid,right,k+1)
descend(F(1),F(2),0)
nodes=sorted(selected)
for a,b in zip(nodes,nodes[1:]):
    assert b-a>=max(F(1,4*c.denominator**2) for c in (a,b))
    assert b-a>sum(F(1,20*c.denominator**2) for c in (a,b))
# Negative controls at the root.
assert F(5,4) in nodes and F(6,5) not in nodes
assert address(F(6,5))=="LLL" and F(6,5)-1<F(1,4)
assert F(2,1)/F(1,2)/3>1 # parent at half amplitude and child at full amplitude fail since e<3
print(tested,'mediants,',len(nodes),'positive nodes including endpoints.')
print('Band separation, ancestral closure and strict worst-case ordering passed.')

# Test both rays of the analytic example, including their fixed common parent.
delta=F(1,2**100)
r=F(3,2)
smallest=None
for end in [1,2]:
    a=F(end)
    for j in range(1,35):
        n=2*j+1
        m=end+3*j
        assert gcd(m,n)==1 and abs(F(m,n)-r)==F(1,2*n)
        assert mediant(min(a,r),max(a,r))==F(m,n)
        a=F(m,n)
        gain=delta*F(1,4*n*2**n)
        loss=delta**2*F(n*(2+13*n)**2,2)
        if n<=67:
            assert gain>loss
            smallest=gain-loss if smallest is None else min(smallest,gain-loss)
        else:
            assert gain<loss # this finite test is inconclusive at 69
print('Both rays certified for odd denominators 3 through 67 with delta=2^-100.')
print('Smallest lower bound on the pinned difference:',smallest)
print('Lower test correctly inconclusive at 69, beyond its certified range.')
