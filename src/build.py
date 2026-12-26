import json,collections as C
from datetime import datetime,timedelta
R=[]
for l in open('raw.txt'):
    i,t,d,k,a,s,p=l.rstrip('\n').split('|')
    d=(datetime.fromisoformat(d)+timedelta(hours=9)).strftime('%Y/%m/%d')
    R.append(dict(i=i,t=t,d=d,l=int(k),a=a,s=s,p=p))
R.sort(key=lambda r:r['d'],reverse=True)
print(len(R),len({r['i'] for r in R}),C.Counter(r['s'][0] for r in R),C.Counter(r['p'] for r in R),C.Counter(r['a'] for r in R))
print(sorted(C.Counter(r['d'][:7] for r in R).items()))
for k in 'HIMGRLSEN':
    z=[r['l'] for r in R if r['s'][0]==k];print(k,round(sum(z)/len(z),1),end=' ')
h=open('page.html').read().replace('__DATA__',json.dumps(R,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
h=h.replace('__RECENT__',str(sum(r['d']>='2026/06' for r in R))).replace('__MEM__',str(sum(r['a'] in('m','v') for r in R))).replace('__MID__',str(sum(r['p']=='mid' for r in R)))
open('../index.html','w').write(h)
