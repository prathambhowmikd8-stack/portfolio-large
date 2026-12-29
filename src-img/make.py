import os,cv2,json,numpy as np,urllib.request
from PIL import Image
P='C:/Users/acer/Desktop/New folder/';O=P+'portfolio-large/public/img/';G=P+'portfolio-genstudio/public/img/'
os.chdir(P+'portfolio-videos/project');__file__=os.getcwd()+'/reel.py';exec(open('reel.py',encoding='utf8').read().split("cap={}")[0])
def fr(k,t):
    c=cv2.VideoCapture(V[k]);c.set(0,t*1000);ok,f=c.read();assert ok,(k,t);return Image.fromarray(f[...,::-1])
def crop(im,r,cy=.5,cx=.5):
    w,h=im.size;cw,ch=(w,w/r) if w/r<=h else (h*r,h);x=(w-cw)*cx;y=(h-ch)*cy
    return im.crop((int(x),int(y),int(x+cw),int(y+ch)))
def save(n,im,mw=1600,q=80):
    s=min(1,mw/im.width);im=im.convert('RGB').resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);im.save(O+n+'.webp',quality=q,method=5)
o=lambda n:Image.open(G+n)
W=16/9
yt=P+'portfolio-large/src-img/hustle.jpg'
if not os.path.exists(yt):urllib.request.urlretrieve('https://i.ytimg.com/vi/B9lrJBYHelI/maxresdefault.jpg',yt)
main={'hustle':o('bg-hustle.jpg'),'chat':fr('c3',.5),'asura':o('as3.jpg'),'sin':fr('sin',2),'folk':crop(fr('e4',66.6),W,.30),'bb':fr('bb',25.5),'pl':fr('pl',6.2),'gerry':crop(fr('gerry',43.8),W,.38),'krishna':crop(fr('kr',4.2),W,.42)}
pal={}
for k,im in main.items():
    save(k,im)
    q=im.convert('RGB').resize((160,90)).quantize(5,method=Image.Quantize.MEDIANCUT);c=sorted(q.getcolors(),reverse=True);p=q.getpalette();t=sum(n for n,_ in c)
    pal[k]=[['#%02x%02x%02x'%tuple(p[i*3:i*3+3]),round(n*100/t)] for n,i in c]
# tall art for the sideways gallery
save('folk-t',crop(fr('e4',66.6),3/4,.45),1080);save('gerry-t',crop(fr('gerry',43.8),4/5,.4),1080);save('krishna-t',fr('kr',12).crop((0,300,1080,1650)),1080)
ex={'chat-1':('c0',1.8),'chat-2':('c1',.6),'chat-3':('c2',.4),'sin-1':('logo',4.5),'sin-2':('sin',8),'sin-3':('sin',26),'bb-1':('bb',95.4),'bb-2':('bb',181.8),'bb-3':('bb',251),'pl-1':('pl',4),'pl-2':('pl',12.5),'pl-3':('pl',8.5),'folk-1':('e2',36.6),'folk-2':('e3',26.6),'folk-3':('e4',26.2),'gerry-1':('gerry',20.2),'gerry-2':('gerry',57),'gerry-3':('gerry',76.8),'krishna-1':('kr',12),'aunty':('aunty',6.6),'maula':('maula',20),'tera':('tera',36.2)}
for n,a in ex.items(): save(n,fr(*a),1280 if n[-1] in '123' and n[:2] in('ch','si','bb','pl') else 900,78)
for n in (1,5,6):save(f'asura-{ {1:1,5:2,6:3}[n]}',o(f'as{n}.jpg'))
for k in ('aunty','maula','tera','celeb'):
    im=(o('celeb.jpg') if k=='celeb' else fr(*ex[k])).convert('RGB').resize((160,160)).quantize(5,method=Image.Quantize.MEDIANCUT);c=sorted(im.getcolors(),reverse=True);p=im.getpalette();t=sum(n for n,_ in c);pal[k]=[['#%02x%02x%02x'%tuple(p[i*3:i*3+3]),round(n*100/t)] for n,i in c]
save('celeb',o('celeb.jpg'));save('me',o('hero.jpg'),2000,82);save('me-t',o('me.jpg'),900)
for n in 't-who t-asura t-dil t-pyar c-ailabs c-krishna c-doom c-ceo c-rare c-pop c-maxx c-theory c-cars c-china c-paw hp1 w-poplogic0 w-revolt0 w-revolt1'.split():save(n,o(n+'.jpg'),1100)
for n in 'clay wire paint light1 final'.split():save('p-'+n,o('pass/'+n+'.jpg'),1100)
json.dump(pal,open(P+'portfolio-large/src/palettes.json','w'));print(pal)
