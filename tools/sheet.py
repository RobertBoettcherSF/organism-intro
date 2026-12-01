import sys,subprocess,glob
from PIL import Image
vp,times,tag,out=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4]
subprocess.run(['python3','shoot.py',vp,times,tag],check=True)
ts=[float(x) for x in times.split(',')]
w,h=map(int,vp.split('x'))
sc=min(1.0, 640/w if w>=h else 420/h*1.0)
cw,ch=int(w*sc),int(h*sc);cols=3 if w>=h else 6
ims=[Image.open(f'shots/{tag}_t{t}.png').resize((cw,ch)) for t in ts]
rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(cw*cols,ch*rows))
for i,im in enumerate(ims):S.paste(im,((i%cols)*cw,(i//cols)*ch))
S.save(out)
