"""Backgrounds, the 8-bit chart and the small charts for the interface.
  python3 uiassets.py <project folder> <shots folder> <raw map folder>
Shots come from shoot-scene.mjs. The raw folder holds fine.npz, which bake.py writes. positions.mjs writes at.json into the shots folder first."""
import cv2,numpy as np,json,sys,os
if len(sys.argv)<4: raise SystemExit(__doc__)
ROOT,S,RAW=sys.argv[1],sys.argv[2].rstrip('/')+'/',sys.argv[3]
U=f'{ROOT}/reference/ui/img'; os.makedirs(U,exist_ok=True); AT=json.load(open(f'{S}at.json'))
for n in AT: cv2.imwrite(f'{U}/bg_{n}.jpg',cv2.imread(f'{S}{n}.png'),[cv2.IMWRITE_JPEG_QUALITY,88])
# chart: 16 m a pixel, one colour per kind of ground. The window in the corner is 8 m a pixel
d=np.load(f'{RAW}/fine.npz'); Sd,Sf,B,h,bd=d['Sd'].astype(np.float32),d['Sf'].astype(np.float32),d['B'],d['h'].astype(np.float32),d['bd']; roads=json.load(open(f'{ROOT}/public/world/roads.json')); rails=json.load(open(f'{ROOT}/public/world/rails.json'))
col={1:'CDD0A6',2:'B3BF90',3:'D3B79A',4:'8FB56A',5:'C6CCA2',6:'EDE6D0',7:'D9BFA8',8:'C2CBA6',9:'A9C27E'}; L=np.zeros((256,3),np.uint8)
for k,v in col.items(): L[k]=[int(v[i:i+2],16) for i in (4,2,0)]
hx=lambda s:np.array([int(s[i:i+2],16) for i in (4,2,0)],np.uint8)
def chart(step,level=.55):
    k=step//4; sh=(Sd.shape[0]-16)//k,(Sd.shape[1]-16)//k; f=lambda a:a[8+k//2:8+sh[0]*k:k,8+k//2:8+sh[1]*k:k]; im=L[f(B)].copy(); s=f(Sd)+(f(Sf)-f(Sd))*level
    im[s>0]=hx('5FA6A0'); im[s>step*.9]=hx('4C9690'); e=f(bd)==0; im[e]=(im[e]*.62+hx('9AA79A')*.2).astype(np.uint8)
    for r in roads:
        if r['c']=='lane' and step>8: continue
        p=(np.array(r['p'])/step*16-8).astype(np.int32); cv2.polylines(im,[p],False,{'main':hx('F6EFD9'),'road':hx('E7DBBB'),'lane':hx('D8C9A2')}[r['c']].tolist(),1 if step>8 or r['c']!='main' else 2,shift=4)
    for r in rails: p=(np.array(r)/step*16-8).astype(np.int32); cv2.polylines(im,[p],False,hx('6E5B4C').tolist(),1,shift=4)
    be=cv2.morphologyEx(e.astype(np.uint8),cv2.MORPH_GRADIENT,np.ones((2,2),np.uint8))>0; yy,xx=np.nonzero(be); m=(xx+yy)%4<2; im[yy[m],xx[m]]=hx('9C2F18'); return im
c=chart(16); cv2.imwrite(f'{U}/chart_2x.png',cv2.resize(c,None,fx=2,fy=2,interpolation=cv2.INTER_NEAREST)); print('chart',c.shape)
fine=chart(8)
for k,(x,z) in AT.items():
    i,j=int(x/8),int(z/8); q=np.full((62,62,3),hx('B3BF90'),np.uint8); y0,x0=max(0,j-31),max(0,i-31); a=fine[y0:j+31,x0:i+31]; q[y0-(j-31):y0-(j-31)+a.shape[0],x0-(i-31):x0-(i-31)+a.shape[1]]=a; cv2.imwrite(f'{U}/mini_{k}.png',cv2.resize(q,None,fx=2,fy=2,interpolation=cv2.INTER_NEAREST))
# dither edge for the title
by=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16; w,h_=450,405; xx=np.arange(w); t=np.clip(1.28-xx/w*1.42,0,1); D=np.tile(by,(h_//4+1,w//4+1))[:h_,:w]; al=(t[None]>D)*255; al[:, :int(w*.18)]=255; z=np.zeros((h_,w,4),np.uint8); z[...,:3]=(0x2E,0x2A,0x0E); z[...,3]=al; cv2.imwrite(f'{U}/dither.png',cv2.resize(z,None,fx=2,fy=2,interpolation=cv2.INTER_NEAREST))
