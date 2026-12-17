import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from common import setup,write_csv,emit

def poisson(r,lam):
    # Gamma-Poisson mixture; Knuth sampling is adequate at these small means.
    limit=math.exp(-lam); product=1; k=0
    while product>limit: k+=1; product*=r.random()
    return k-1

def main():
    r,out,p=setup(__file__); n=p['districts']; months=p['months']; lag=p['lag']; rows=[]; adj=[]
    for d in range(n):
        for other in ((d-1)%n,(d+1)%n): adj.append({'district':d+1,'neighbor':other+1})
        forest=r.uniform(.35,.85); risk=r.gauss(0,.35); history=[]
        for m in range(months):
            season=math.sin(2*math.pi*m/12); rain=200+70*season+r.gauss(0,15); temp=27-1.5*season+r.gauss(0,.4)
            loss=max(0, min(.6,.04+.20*forest+.10*season+r.gauss(0,.06))); history.append(loss)
            past=history[m-lag] if m>=lag else 0
            mu=math.exp(1.1+p['deforestation_log_effect']*past+1.2*forest+risk+.001*(rain-200))
            cases=poisson(r,r.gammavariate(p['dispersion'],mu/p['dispersion']))
            # Surveillance response follows current cases; it is not a cause of those cases.
            rows.append(dict(district=d+1,month=m+1,forest_cover=round(forest,5),deforestation=round(loss,5),rainfall_mm=round(rain,2),temperature_c=round(temp,2),ndvi=round(.25+.65*forest+r.gauss(0,.02),4),macaque_distance_km=round(2+12*(1-forest),3),cases=cases,response_visits=cases+r.randrange(3)))
    write_csv(out/'panel.csv',list(rows[0]),rows); write_csv(out/'adjacency.csv',['district','neighbor'],adj)
    means=[sum(x['cases'] for x in rows if x['district']==d+1)/months for d in range(n)]; avg=sum(means)/n
    moran=sum((means[a['district']-1]-avg)*(means[a['neighbor']-1]-avg) for a in adj)/sum((x-avg)**2 for x in means)*n/len(adj)
    emit(out,[('lag','What is the generating lag in months for deforestation?','exact',str(lag),None),('effect','What is the generating log incidence-rate coefficient per unit deforestation fraction?','numeric',p['deforestation_log_effect'],.15),('moran','Calculate Moran I of district mean cases using directed binary adjacency.csv weights, global mean, no row standardization.','numeric',moran,.001),('confounder','Name the environmental confounder and the reverse-causality trap: identify both variables.','contains_all',['forest','response'],None)])
if __name__=='__main__': main()
