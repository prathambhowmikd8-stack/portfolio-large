from PIL import Image
import glob
def sh(f,cols,w,h,o):
    im=Image.new('RGB',(cols*(w+4),-(-len(f)//cols)*(h+4)),'gray')
    for j,p in enumerate(f): im.paste(Image.open(p).resize((w,h)),(j%cols*(w+4),j//cols*(h+4)))
    im.save(o)
f=sorted(glob.glob('h[0-9][0-9].jpg'));sh(f[:8],2,900,562,'H0.png');sh(f[8:],3,620,388,'H1.png')
for n in ('home','work','about','note','ct'):
    f=sorted(glob.glob(f'm_{n}*.jpg'))
    if f: sh(f,9,250,541,f'M_{n}.png')
f=sorted(glob.glob('s_*.jpg'));im=Image.new('RGB',(len(f)*364,1900),'gray')
for j,p in enumerate(f):
    a=Image.open(p);a=a.resize((360,int(a.height*.3)));im.paste(a.crop((0,0,360,min(1900,a.height))),(j*364,0));print(p,a.height)
if f: im.save('S.png')
