import sys, math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from common import setup,write_csv,emit

def inverse(a):
    n=len(a); b=[row[:] + [float(i==j) for j in range(n)] for i,row in enumerate(a)]
    for i in range(n):
        k=max(range(i,n),key=lambda j:abs(b[j][i])); b[i],b[k]=b[k],b[i]
        v=b[i][i]
        if abs(v)<1e-12: raise ValueError('singular information matrix')
        b[i]=[x/v for x in b[i]]
        for j in range(n):
            if j!=i:
                v=b[j][i]; b[j]=[x-v*y for x,y in zip(b[j],b[i])]
    return [row[n:] for row in b]

def logistic(rows,columns):
    xs=[[1.0]+[float(r[c]) for c in columns] for r in rows]; y=[r['diarrhea'] for r in rows]; n=len(xs[0]); beta=[0.0]*n
    for _ in range(50):
        info=[[0.0]*n for _ in range(n)]; grad=[0.0]*n
        for x,yy in zip(xs,y):
            z=max(-30,min(30,sum(a*b for a,b in zip(x,beta)))); p=1/(1+math.exp(-z)); w=p*(1-p)
            for i in range(n):
                grad[i]+=x[i]*(yy-p)
                for j in range(n): info[i][j]+=w*x[i]*x[j]
        cov=inverse(info); delta=[sum(cov[i][j]*grad[j] for j in range(n)) for i in range(n)]
        beta=[v+d for v,d in zip(beta,delta)]
        if max(map(abs,delta))<1e-9: break
    se=math.sqrt(cov[1][1]); return [math.exp(beta[1]),math.exp(beta[1]-1.96*se),math.exp(beta[1]+1.96*se)]

def main():
    rng,out,p=setup(__file__); rows=[]
    for i in range(p['n']):
        high=int(rng.random()<.45); unsafe=int(rng.random()<(.67 if high else .24)); age=rng.randrange(1,81); female=rng.randrange(2)
        z=p['intercept']+p['unsafe_effect']*unsafe+p['altitude_effect']*high+.008*(age-40)
        rows.append(dict(household_id=i+1,district=1+i%20,year=2020+i%5,age=age,female=female,high_altitude=high,altitude_m=round(rng.uniform(1800,3200) if high else rng.uniform(200,1700)),unsafe_water=unsafe,nutrition_index=round(rng.gauss(0,1),3),diarrhea=int(rng.random()<1/(1+math.exp(-z)))))
    write_csv(out/'households.csv',list(rows[0]),rows)
    crude=logistic(rows,['unsafe_water']); adjusted=logistic(rows,['unsafe_water','high_altitude','age','female'])
    items=[('prevalence','Using households.csv, calculate overall diarrhea prevalence as a proportion.','numeric',sum(r['diarrhea'] for r in rows)/len(rows),.001)]
    for label,vals,model in [('crude',crude,'unsafe_water only'),('adjusted',adjusted,'unsafe_water, high_altitude, age, female')]:
        for k,v in zip(('or','ci_lower','ci_upper'),vals): items.append((label+'_'+k,f'Fit a logistic regression with intercept and predictors {model}; report unsafe_water {k} (Wald 95% CI).','numeric',v,.03))
    emit(out,items)
if __name__=='__main__': main()
