"""Small-effect planning calculations. Values below are not leaderboard predictions."""
from math import ceil,log,log1p,exp,sqrt
from statistics import NormalDist
from cluster import estimate
N=NormalDist()
def pairs(sd,log_gain,k=1):
 return ceil(((N.inv_cdf(1-.05/k)+N.inv_cdf(.8))*sd/log_gain)**2)
def sign_required(k):
 return ceil(log(k/.05,2))
for k in (1,3,5,15):
 print('tests',k,'minimum all-positive pairs',sign_required(k),'sample size sd/effect = 2',pairs(2,1,k))
print('zero fails to rule out p >= 1%',ceil(log(.05)/log1p(-.01)))
assert ceil(log(.05)/log1p(-.01))==299
for k in (0,1,2,3,4):
 n=8
 from math import comb
 print('nonpositive',k,'p one-sided',sum(comb(n,j) for j in range(k+1))/2**n)
for tb,reserve in [([5/3]*3,.1),([5/3]*3,.15),([2,2,1],.1)]:
 print(tb,reserve,estimate(tb,reserve=reserve))
for q in (37,38):
 print('two 2 TiB nodes',q,estimate([2*2**40/1e12]*2,q=q))
