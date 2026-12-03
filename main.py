import os,json,statistics as s
#onset
E=os.environ.get;I=E('MAKEFUN_INPUT_DIR','/input');O=E('MAKEFUN_OUTPUT_DIR','/output');M=s.median
for f in os.listdir(I):
 if f[-1]!='n':continue
 d=json.load(open(I+'/'+f));t,v=d.values()
 m=M(v);p=[x for x in zip(t,v) if x[1]>m/7];n=len(p)
 lab,on='insufficient_data',None
 if n>=15 and p[-1][0]-p[0][0]>=14:
  c=[M([x[1] for x in p[i*n//10:(i+1)*n//10]])for i in range(10)]
  b=M(c[:5]);l=M(c[-3:]);pk=max(c);pi=c.index(pk);k=0
  while k<6 and p[-1-k][1]>b*1.4:k+=1
  if not(2<=k<=5 and p[-1][0]-(p[-k-1][0]+p[-k][0])/2<7 and max(c[:7])<b*1.4):
   if pk>b*1.49 and pk>l*1.3 and pi<8:lab='spike_recovery'
   elif l<b*1.1:lab='no_change'
   elif c[-1]>c[-3]*1.1 and c[-1]>c[-2]:lab='sustained_rise'
   else:lab='step_stable'
   if lab!='no_change':
    q=lab[1]=='p';thr=max(b,l)*1.16 if q else b*max(1.1,(l/b)**.15)
    u=thr/1.03 if q else b*1.17
    i=next(i for i in range(10) if c[i]>thr and(i>8 or c[i+1]>thr/1.2))
    on=p[-1][0]
    for j in range(max(0,(i-2)*n//10),n-4):
     if M([x[1] for x in p[j:j+5]])>u:on=p[j][0];break
 json.dump({'label':lab,'onset_time':on},open(O+'/'+f[:-3]+'.out','w'))
