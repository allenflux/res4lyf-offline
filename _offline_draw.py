"""Plot scheduler previews directly with Pillow, without a window or Matplotlib state."""
from PIL import Image, ImageDraw, ImageFont
import numpy as np


def plot_series(tensors, labels, colors, plot_min=None, plot_max=None, params=None):
    simple=params is None
    size=(640,480) if simple else (2048,2048)
    fg,bg=('black','white') if simple else ('white','black')
    image=Image.new('RGB',size,bg)
    draw=ImageDraw.Draw(image)
    width,height=size
    font=ImageFont.load_default(size=14 if simple else 24)
    x0,y0,x1,y1=int(.15*width),int(.12*height),int(.94*width),int(.86*height)
    arrays=[np.nan_to_num(t.detach().float().cpu().numpy().reshape(-1)) for t in tensors]
    nonempty=[x for x in arrays if x.size]
    if not nonempty:
        raise ValueError('RES4LYF 曲线预览至少需要一项 sigma 数据。')
    hi=max(float(x.max()) for x in nonempty)
    lo=min(float(x.min()) for x in nonempty)
    if plot_max is not None and plot_max>0:
        hi,lo=plot_max,plot_min
    if hi<=lo:hi=lo+1.
    n=max(map(len,nonempty))
    def xy(j,v):
        x=x0+round((x1-x0)*j/max(1,n-1))
        y=y1-round((y1-y0)*float(np.clip((v-lo)/(hi-lo),0,1)))
        return (x,y)
    draw.rectangle((x0,y0,x1,y1),outline=fg,width=2)
    for value in np.linspace(lo,hi,7):
        x,y=xy(0,value)
        draw.text((x-10,y),f'{value:.4g}',fill=fg,font=font,anchor='rm')
    for j in np.unique(np.linspace(0,n-1,min(9,n),dtype=int)):
        x,y=xy(j,lo)
        draw.text((x,y+12),str(j),fill=fg,font=font,anchor='mt')
    draw.text((width//2,int(height*.95)),'Step Number' if simple else 'Step',fill=fg,font=font,anchor='mm')
    title='Graph from Tensor  |  Sigma Value' if simple else '   '.join(f'{k}={v}' for k,v in params.items())
    draw.text((width//2,int(height*.05)),title,fill=fg,font=font,anchor='mm')
    if not simple and lo<=1<=hi:
        x,y=xy(0,1.)
        draw.line((x,y,x1,y),fill='gray',width=2)
    for i,(data,color) in enumerate(zip(arrays,colors)):
        points=[xy(j,v) for j,v in enumerate(data)]
        if len(points)>1:draw.line(points,fill=color,width=2 if simple else 5)
        if simple:
            for x,y in points:draw.ellipse((x-3,y-3,x+3,y+3),fill=color)
        else:
            draw.text((x1-20,y0+20+i*36),str(labels[i]),fill=color,font=font,anchor='rt')
    return image
