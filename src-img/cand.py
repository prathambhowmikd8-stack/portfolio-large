import sys,os,cv2,numpy as np
os.chdir('C:/Users/acer/Desktop/New folder/portfolio-videos/project')
src=open('reel.py',encoding='utf8').read().split("cap={}")[0]
__file__=os.getcwd()+'/reel.py';exec(src)
T=dict(sin=[2,8,14,20,26,34],bb=[25.5,61,95.4,181.8,251,320],pl=[1.9,4,6.2,8.5,12.5,14],c0=[1.8,3],c1=[.6,2],c2=[.4,1.5],c3=[.5,1.5],gerry=[12.4,20.2,43.8,57,76.8,88],aunty=[1.2,6.6,17.6,31.4,40,50],maula=[8.8,20,47.8],tera=[36.2,63.4,50],kr=[4.2,12,22],e4=[26.2,66.6,50,80],e2=[36.6,40.3,75.4],e3=[26.6,67.2],e5=[58.4,72.4],logo=[3.2,4.5])
def go(k):
    c=cv2.VideoCapture(V[k]);o=[]
    print(k,c.isOpened(),int(c.get(3)),int(c.get(4)),round(c.get(7)/max(1,c.get(5)),1),flush=True)
    for t in T[k]:
        c.set(cv2.CAP_PROP_POS_MSEC,t*1000);ok,f=c.read()
        if ok:
            h=200;f=cv2.resize(f,(int(f.shape[1]*h/f.shape[0]),h));cv2.putText(f,f'{k} {t}',(4,16),0,.5,(0,0,255),2);o.append(f)
    return o
from concurrent.futures import ThreadPoolExecutor
fs=sum(ThreadPoolExecutor(4).map(go,T),[])
rows=[];r=[];w=0
for f in fs:
    if w+f.shape[1]>1900: rows.append(r);r=[];w=0
    r.append(f);w+=f.shape[1]
rows.append(r);im=np.zeros((len(rows)*204,1900,3),np.uint8)
for i,r in enumerate(rows):
    x=0
    for f in r: im[i*204:i*204+200,x:x+f.shape[1]]=f;x+=f.shape[1]
cv2.imwrite('C:/Users/acer/Desktop/New folder/portfolio-large/src-img/cand.png',im)
