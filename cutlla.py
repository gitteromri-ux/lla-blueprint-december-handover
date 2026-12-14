from PIL import Image,ImageFont,ImageDraw,ImageOps
import subprocess as sp,sys,os,math,json,numpy as np,io,pathlib,time
from pathlib import Path
tmp=Path('lla-work');tmp.mkdir(exist_ok=True)
out=Path('lla-review/media')
masters=Path('Blueprint-Masters');masters.mkdir(exist_ok=True)
def shot(f,s,d,a,b,c='',style=0):return (str(f),s,d,a,b,c,style)
def end(f,s):return shot(f,s,3.8,'The Longevity','Blueprint','offer')
S=shot
films=[
("Learn how to stay independent as you age.",'Particles',"Staying independent means being able to shop, travel and climb stairs on your own. Build a weekly strength and endurance plan around the things you want to keep doing.",[
 S('a137',0,2.8,"Learn how to stay","independent as you age.","course",0),
 S('34',1.6,1.7,"What would you like","to keep doing at 80?","Start with a goal that matters to you."),
 S('a113',0.25,2,"See how your body","responds to food.","Use the included Abbott Lingo sensor."),
 S('6',1,2.2,"Train for strength","and endurance.","Take home a personal 90-day plan."),
 end('49',6)]),
("Stop guessing which supplements to buy.",'Motion banners',"Before you pay for another bottle, learn to compare the claim on the label with the evidence and your bloodwork.",[
 S('a130',0.4,3.1,"Stop guessing which","supplements to buy.","course",1),
 S('a125',5,2.6,"What does the label","actually promise?","Check the dose used in the research."),
 S('a130',8,2.6,"Is there a gap","worth addressing?","Bring your bloodwork to your doctor."),
 end('a137',4)]),
("Which foods raise my blood sugar most?",'First-person',"A smoothie can look healthy. What happens after you drink it? Run a breakfast experiment with the included glucose sensor and learn to read the result.",[
 S('29',2.4,2.8,"Which foods raise","my blood sugar most?","course",1),
 S('8',4,2.5,"I start with my","usual breakfast.","First, I predict the glucose response."),
 S('23',2.4,2.55,"Was my guess","right?","I check the curve on my phone."),
 end('a113',0.45)]),
("Find out how food affects your blood sugar.",'Reels',"Use a glucose sensor to compare two breakfasts. Bring the readings to class and learn which differences matter.",[
 S('a110',1.7,2.8,"Find out how food","affects your blood sugar.","course",0),
 S('a113',0.35,2.8,"Wear a glucose sensor","between classes.","Abbott Lingo is included in the course."),
 S('23',1.5,2.6,"Compare two","breakfasts.","Read the results with your instructor."),
 end('8',2.2)]),
("Keep your strength after 50.",'Reels',"Carrying groceries and climbing stairs take different kinds of fitness. Learn how to train for both in a week that fits your schedule.",[
 S('49',4.1,2.8,"Keep your strength","after 50.","course",1),
 S('a121',1.1,2.5,"Strength for carrying","the groceries.","Plan resistance training around daily tasks."),
 S('6',4.6,2.5,"Stamina for","the stairs.","Make room for cardio in the same week."),
 end('1',1.8)]),
("Which meals keep my blood sugar steadier?",'First-person',"One reading tells you very little. Learn to compare several days of meals with a glucose monitor included in your tuition.",[
 S('a113',0.85,2.8,"Which meals keep my","blood sugar steadier?","course",1),
 S('a110',4,2.45,"I keep a simple","food diary.","What I ate, how much and when."),
 S('23',3.3,2.7,"Which patterns","keep showing up?","I compare readings across several days."),
 end('34',3)]),
("Turn your bloodwork into a 90-day plan.",'Particles',"Use your lab results and glucose readings to choose what to work on first. Finish the course with a written 90-day plan.",[
 S('34',2,2.7,"Turn your bloodwork","into a 90-day plan.","course",0),
 S('23',2.3,2.4,"Learn what your","numbers mean.","Start with cholesterol and blood sugar."),
 S('27',1.4,2.65,"Choose the habits","to work on first.","Write your personal 90-day plan."),
 end('a137',0)]),
("Will walking alone keep me strong?",'First-person',"Walking is a useful starting point. Learn where strength training and balance fit alongside cardio in a personal weekly plan.",[
 S('27',5.2,2.7,"Will walking alone","keep me strong?","course",1),
 S('49',7,2.5,"I already make","time for cardio.","What about muscle strength?"),
 S('a120',2,2.6,"I add resistance","training.","See how to plan a balanced week."),
 end('6',5.3)]),
("Whose advice on aging can you trust?",'Motion banners',"Bring conflicting advice about nutrition and exercise to a live class of 8 to 15 people. Ask an instructor what the evidence shows.",[
 S('51',0.25,2.8,"Whose advice on aging","can you trust?","course",0),
 S('13',1.4,2.6,"Ask an instructor","face to face.","8 to 15 learners in each live online class."),
 S('8',3,2.65,"Try one change","between classes.","Test how meal timing affects glucose."),
 end('34',1)]),
("Does eating later change blood sugar?",'Reels',"Use the included monitor to test meal timing. Compare your own readings instead of following a universal dinner cutoff.",[
 S('8',0.6,2.75,"Does eating later","change blood sugar?","course",1),
 S('30',1,2.5,"Same meal.","Different time.","Keep the ingredients and portions the same."),
 S('a113',1.2,2.55,"Compare your","blood sugar curves.","Learn to read your sensor data in class."),
 end('a110',3)]),
("Plan for more years of independence.",'Banners',"Learn how to build a personal plan for strength, nutrition and mobility as you age. Leave with 90 days of practical steps.",[
 S('a137',0.73,0,"Plan for more years","of independence.","course",0)]),
("Is that supplement worth the money?",'Banners',"Learn to read a supplement label, check the evidence behind a dose and prepare useful questions for your doctor.",[
 S('a130',1.5,0,"Is that supplement","worth the money?","course",1)]),
("See what meals do to your blood sugar.",'Banners',"Your tuition includes an Abbott Lingo glucose monitor. Use it to compare your meals, then learn to interpret the patterns.",[
 S('a113',1.74,0,"See what meals do","to your blood sugar.","course",0)]),
("Train at 50 for the life you want at 80.",'Banners',"Learn to build a weekly plan for strength, stamina and balance around the activities you want to keep doing.",[
 S('49',2,0,"Train at 50 for the","life you want at 80.","course",1)]),
("Learn to read your own blood tests.",'Banners',"What do ApoB, cholesterol and blood sugar tell you? Learn to read a lab report and turn your questions into a personal 90-day plan.",[
 S('34',2.45,0,"Learn to read your","own blood tests.","course",0)]),
]
def run(args,**kw):
 return sp.run(['ffmpeg','-nostdin','-y','-hide_banner','-loglevel','error','-threads','2']+list(map(str,args)),check=True,**kw)
def font(size,face='regular'):
 return ImageFont.truetype('rawlla/'+face+'.ttf' if face!='sans' else 'rawlla/Lato-Medium.ttf',int(size*2))
logo=Image.open('lla-review/logo.png').convert('RGBA')
def background():
 y,x=np.ogrid[:960,:540]
 v=np.exp(-((x-280)/340)**2-((y-460)/350)**2)
 q=np.exp(-((x-45)/255)**2-((y-280)/210)**2)
 return Image.fromarray(np.stack([2+7*v+1*q,7+20*v+9*q,23+36*v+10*q],axis=2).astype('uint8')).resize((2160,3840),Image.Resampling.BILINEAR)
base=background()
def plate(row,static=False):
 f,s,d,a,b,c,k=row
 im=base.copy();draw=ImageDraw.Draw(im)
 def text(t,y,sz,face='regular',color='#f9f7f2',wide=926):
  ft=font(sz,face)
  if ft.getlength(t)>wide*2:ft=font(sz*wide*2/ft.getlength(t),face)
  box=draw.textbbox((0,0),t,font=ft)
  draw.text((1080-(box[0]+box[2])/2,y*2-(box[1]+box[3])/2),t,font=ft,fill=color)
 def brand(mid,w=343):
  l=logo.resize((2*w,round(2*w*logo.height/logo.width)),Image.Resampling.LANCZOS)
  im.paste(l,((2160-l.width)//2,round(mid*2-l.height/2)),l)
 brand(344,348 if c!='offer' else 382)
 if c=='course':
  text('Live longevity course',492,79,'regular','#f4d798')
  if k==1:
   y=562
   text(a,1191,111);text(b,1305,118,'italic','#c3dbff')
  else:
   y=799
   text(a,608,115);text(b,723,118,'italic','#c3dbff')
  if static:text('$79 first month, then 4 × $169',1430,65,'regular','#f4d798')
  else:text('18 live online classes',1431,50,'sans','#eef5ff')
  return im,y*2
 if k==1:
  y=456
  text(a,1092,121);text(b,1207,122,'italic','#c3dbff')
 else:
  y=715
  text(a,511,126);text(b,633,133,'italic','#c3dbff')
 if c=='offer':
  text('$79 first month',1350,104,'italic','#f3d498')
  text('Then 4 monthly payments of $169 · $755 total',1451,42,'sans')
 elif static:
  text(c,1319,44,'sans')
  text('$79 first month, then 4 × $169',1410,64,'italic','#f3d498')
 elif k==3:
  parts=c.split(' means ') if ' means ' in c else ['All shouting. All contradicting.','All quietly selling.']
  text(parts[0],1317,49,'sans');text(('means ' if ' means ' in c else '')+parts[1],1381,49,'sans')
 else:
  text(c,1338,53 if k!=1 else 49,'sans','#f6f7ff',936)
 return im,y*2
def vf(row):
 f,s,d,a,b,c,k=row
 return 'scale=2160:1080:force_original_aspect_ratio=increase:flags=bicubic,crop=2160:1080'
def poster(i,row,static):
 im,y=plate(row,static)
 result=run(['-ss',row[1]+(0 if static else .68),'-i','hires/'+row[0]+'.mp4','-vf',vf(row),'-frames:v',1,'-f','image2pipe','-c:v','png','-'],stdout=sp.PIPE)
 shot=Image.open(io.BytesIO(result.stdout));im.paste(shot,(0,y))
 if static:im.save(masters/f'{i:02}-story.jpg',quality=96,subsampling=0)
 im.resize((1080,1920),Image.Resampling.LANCZOS).save(out/f'{i:02}.jpg',quality=94)
 im.crop((0,465,2160,3165)).resize((1080,1350),Image.Resampling.LANCZOS).save(out/f'{i:02}-feed.jpg',quality=94)
def make(i,rows):
 start=time.time(); clips=[];total=0
 for n,r in enumerate(rows):
  f,s,d,a,b,c,k=r;im,y=plate(r);nf=round(d*24);total+=nf
  nm=str(tmp/f's{i}-{n}');clips.append(nm+'.ts')
  im.crop((0,0,2160,y)).save(nm+'u.png',compress_level=1)
  im.crop((0,y+1080,2160,3840)).save(nm+'l.png',compress_level=1)
  graph='[0:v]fps=24,'+vf(r)+',setsar=1,format=yuv420p[m];[1:v]format=yuv420p,loop=-1:1:0,setpts=N/(24*TB)[u];[2:v]format=yuv420p,loop=-1:1:0,setpts=N/(24*TB)[l];[u][m][l]vstack=3:shortest=1,format=yuv420p[v]'
  run(['-ss',s,'-t',d+.13,'-i','hires/'+f+'.mp4','-framerate',24,'-i',nm+'u.png','-framerate',24,'-i',nm+'l.png','-filter_complex_threads',2,'-filter_complex',graph,'-map','[v]','-frames:v',nf,'-an','-c:v','libx264','-threads',3,'-preset','ultrafast','-crf',16,'-maxrate','24M','-bufsize','36M','-g',48,'-f','mpegts',nm+'.ts'])
  print(i,n,'elapsed',round(time.time()-start,1),flush=True)
 dur=total/24
 m=masters/f'{i:02}.mp4'
 aud=['-i','rawlla/9x16.mp4'];filter='[1:a]atrim=duration='+str(dur)+',asetpts=PTS-STARTPTS,afade=t=in:d=0.22,afade=t=out:st='+str(dur-.66)+':d=0.64,volume=0.88[mix]'
 run(['-i','concat:'+'|'.join(clips)]+aud+['-filter_complex',filter,'-map','0:v','-map','[mix]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-t',dur,'-movflags','+faststart',m])
 for f in clips:os.remove(f)
 print('master',m,round(time.time()-start),flush=True)
def feed(i):
 run(['-i',masters/f'{i:02}.mp4','-filter_complex_threads',2,'-filter_complex','[0:v]split=2[a][b];[a]scale=1080:1920:flags=bicubic[v];[b]crop=2160:2700:0:464,scale=1080:1350:flags=bicubic[f]']+sum((['-map',label,'-map','0:a','-c:v','libx264','-preset','veryfast','-threads','2','-crf','18','-c:a','copy','-movflags','+faststart',out/name] for label,name in [('[v]',f'{i:02}.mp4'),('[f]',f'{i:02}-feed.mp4')]),[]))
if __name__=='__main__':
 json.dump([dict(id='%02d'%i,title=a,group=b,copy=c,duration=round(sum(r[2] for r in rows),1)) for i,(a,b,c,rows) in enumerate(films,1)],open('lla-review/ads.json','w'),ensure_ascii=False)
 for i in map(int,sys.argv[2:]):
  rows=films[i-1][-1]
  if 'p' in sys.argv[1]:poster(i,rows[0],i>10)
  if 'v' in sys.argv[1]:make(i,rows)
  if 'f' in sys.argv[1]:feed(i)
