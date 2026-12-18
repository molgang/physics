"""Projected public score relative to VQCC06. All ratios are new/old."""
import math
def project(q=900, rt=1., inv=1., loaders=3224, chem_other=1.):
    if not isinstance(q,int) or q<840 or not isinstance(loaders,int) or loaders<0:
        raise ValueError('Ongeldig aantal qubits of poorten')
    if not all(math.isfinite(x) and x>0 for x in (rt,inv,chem_other)):
        raise ValueError('Ongeldige verhouding')
    dqi=(q/900)**2*rt
    chem=(6422+2*loaders)/12870*chem_other
    return 33.62516/(inv*dqi*chem)**(1/3)
if __name__=='__main__':
    assert project()==33.62516
    assert project(q=893)>33.78901>project(q=894)
    assert project(loaders=3130)>33.78901>project(loaders=3131)
    try:project(q=839)
    except ValueError:pass
    else:raise AssertionError
    for name,args in [
      ('basis',{}),('alleen breedte theoretisch',dict(q=840)),
      ('eerste stap',dict(q=893,loaders=3130)),
      ('combinatie',dict(q=880,rt=.98,inv=.97,loaders=3000)),
      ('ambitie',dict(q=870,rt=.93,inv=.93,loaders=2700))]:
        print(name,args,round(project(**args),5))
