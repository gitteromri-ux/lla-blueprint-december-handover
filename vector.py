"""Recreate the editable artboards from the text sheet and poster renders."""
from project import read,Path,out
from cutlla import base,logo,Image,font
import io,base64
from html import escape
def img(picture,y,height,fmt,name):
 buf=io.BytesIO();picture.save(buf,format=fmt,quality=98,subsampling=0)
 return f'<image id="{name}" x="{540-picture.width/2}" y="{y}" width="{picture.width}" height="{height}" xlink:href="data:image/{fmt};base64,{base64.b64encode(buf.getvalue()).decode()}"/>'
def line(t,y,size,face="regular",fill="#f9f7f2"):
 ft=font(size,face)
 if ft.getlength(t)>1852:ft=font(size*1852/ft.getlength(t),face)
 _,upper,_,lower=ft.getbbox(t,anchor='ls')
 return f'<text x="540" y="{y-(upper+lower)/4}" text-anchor="middle" font-family="{("Lato" if face=="sans" else "Cormorant Garamond")}" font-style="{("italic" if face=="italic" else "normal")}" font-weight="500" font-size="{ft.size/2}" fill="{fill}">{escape(t)}</text>'
folder=Path('SVG');folder.mkdir(exist_ok=True)
bg=img(base.resize((1080,1920)),0,1920,'jpeg','Navy')
brand=img(logo.resize((348,152),Image.Resampling.LANCZOS),268,152,'png','Academy')
for i,(_,_,_,rows) in read().items():
 _,_,_,a,b,_,k=rows[0];y=562 if k==1 else 799
 picture=Image.open(out/f'{i:02}.jpg').crop((0,y,1080,y+540))
 body=bg+brand+img(picture,y,540,'jpeg','Film')+line('Live longevity course',492,79,'regular','#f4d798')
 body+=line(a,1191 if k==1 else 608,111 if k==1 else 115)+line(b,1305 if k==1 else 723,118,'italic','#c3dbff')
 body+=line('$79 first month, then 4 × $169',1430,65,'regular','#f4d798') if i>10 else line('18 live online classes',1431,50,'sans','#eef5ff')
 for name,h,yy in [('vertical',1920,0),('feed',1350,232.5)]:
  (folder/f'{i:02}-{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1080" height="{h}" viewBox="0 {yy} 1080 {h}">{body}</svg>',encoding='utf-8')
