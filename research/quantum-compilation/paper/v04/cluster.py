"""Capacity and ideal traffic bounds, decimal TB and Gb/s. No deployment."""
import argparse,math
def estimate(tb,q=38,complex_bytes=16,gbps=100,reserve=0.1):
    if not tb or any(not math.isfinite(x) or x<=0 for x in tb+[gbps]) or not 0<=reserve<1 or not 0<=q<=900 or complex_bytes not in (8,16):
        raise ValueError('Check capacity, link, precision and qubit count')
    available=[x*1e12*(1-reserve) for x in tb]
    m=complex_bytes*2**q
    limits=[math.floor(math.log2(x/complex_bytes)) for x in (sum(available),min(available)*len(tb))]
    return dict(raw_TB=m/1e12,usable_TB=sum(available)/1e12,capacity_only_q=limits[0],
       equal_split_q=limits[1],equal_fit=limits[1]>=q,
       equal_shard_TB=m/len(tb)/1e12,headroom_TB=[(x-m/len(tb))/1e12 for x in available],
       ideal_half_exchange_seconds=m*.5/len(tb)*8/(gbps*1e9))
if __name__=='__main__':
    assert estimate([5/3]*3)['equal_fit']
    assert not estimate([2,2,1])['equal_fit']
    assert estimate([2,2,1])['capacity_only_q']==38
    assert estimate([5/3]*3,reserve=.15)['capacity_only_q']==37
    parser=argparse.ArgumentParser()
    parser.add_argument('tb',type=float,nargs='+')
    parser.add_argument('--q',type=int,default=38)
    parser.add_argument('--bytes',type=int,default=16)
    parser.add_argument('--gbps',type=float,default=100)
    parser.add_argument('--reserve',type=float,default=.10)
    a=parser.parse_args()
    for k,v in estimate(a.tb,a.q,a.bytes,a.gbps,a.reserve).items():print(k,v)
