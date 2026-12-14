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
('The Longevity Course','Particles','Learn to read your own health data and build a personal longevity plan in 18 live classes.',[
 S('a137',0,2.8,'The Longevity','Course','18 live classes in 18 weeks'),
 S(34,1.6,1.7,'Build your own','longevity plan.','Start with your biomarkers.'),
 S('a113',.25,2,'See how meals','affect glucose.','Learn to read your sensor data.'),
 S(6,1,2.2,'Plan how to train','as you age.','Strength, balance and endurance'),
 end(49,6)]),
('Supplements and bloodwork','Motion banners','What belongs in a supplement routine? Learn how to weigh evidence, read labels and prepare questions for your clinician.',[
 S('a130',.4,3.1,'Which supplements','are worth taking?','The Longevity Blueprint · 18 live classes',1),
 S('a125',5,2.6,'Learn to weigh','the evidence.','What does the research actually show?'),
 S('a130',8,2.6,'What do your','blood tests say?','Learn which questions to ask your doctor.'),
 end('a137',4)]),
('My breakfast prediction','First-person','Before looking at the sensor, guess which meal will cause the biggest change. The live course shows you how to test that prediction.',[
 S(29,2.4,2.8,'Can I predict my','glucose response?','A Longevity Blueprint experiment',1),
 S(8,4,2.5,'First, I make','my usual shake.','What will the sensor show?'),
 S(23,2.4,2.55,'Then I check','my prediction.','Learn to read the glucose curve.'),
 end('a113',.45)]),
('What happens after breakfast?','Reels','In the course, compare your response to different meals using the included Abbott Lingo glucose monitor.',[
 S('a110',1.7,2.8,'What happens','after breakfast?','The Longevity Blueprint · 18 live classes'),
 S('a113',.35,2.8,'Track your','glucose response.','Abbott Lingo sensor included'),
 S(23,1.5,2.6,'Learn to read','your own results.','Compare meals with your instructor.'),
 end(8,2.2)]),
('Strength as you age','Reels','Learn to combine strength training with aerobic exercise and build a weekly schedule that fits your life.',[
 S(49,4.1,2.8,'How do you train','as you age?','The Longevity Blueprint · 18 live classes',1),
 S('a121',1.1,2.5,'When to build','strength.','Plan your resistance sessions.'),
 S(6,4.6,2.5,'When to work on','endurance.','Build your weekly training plan.'),
 end(1,1.8)]),
('The sensor on my arm','First-person','Follow a meal from the first bite to the reading on a phone. Learn to interpret glucose patterns in The Longevity Blueprint.',[
 S('a113',.85,2.8,'What can a sensor','tell me about lunch?','The Longevity Blueprint · Live online',1),
 S('a110',4,2.45,'I log what I ate.','And when.','One meal at a time.'),
 S(23,3.3,2.7,'Then I look for','a pattern.','Compare similar meals across several days.'),
 end(34,3)]),
('From data to a 90-day plan','Particles','Turn what you learn about movement, nutrition and your biomarkers into a written plan for the next 90 days.',[
 S(34,2,2.7,'Your personal','longevity plan.','18 live classes in 18 weeks'),
 S(23,2.3,2.4,'Start with','your health data.','Learn to spot patterns in glucose readings.'),
 S(27,1.4,2.65,'Finish with a','90-day plan.','Put your weekly habits in writing.'),
 end('a137',0)]),
('My training week','First-person','Map out a week of cardio, strength and mobility. Build your own schedule with a live instructor.',[
 S(27,5.2,2.7,'What’s missing from','my training week?','The Longevity Blueprint · Live online',1),
 S(49,7,2.5,'I’ve planned','my cardio.','Where does strength fit in?'),
 S('a120',2,2.6,'Now I make time','for strength.','Build a routine around your schedule.'),
 end(6,5.3)]),
('The live class','Motion banners','Bring your questions to a live group of 8 to 15 learners. Each weekly class lasts 50 minutes.',[
 S(51,.25,2.8,'Learn longevity','in a small class.','8 to 15 people · Live online'),
 S(13,1.4,2.6,'Bring your','own questions.','50 minutes with an instructor each week'),
 S(8,3,2.65,'Test one change','between classes.','Start with the timing of a meal.'),
 end(34,1)]),
('The glucose experiment','Reels','Try the same meal at a different time. Learn to compare the glucose curves with a live instructor.',[
 S(8,.6,2.75,'Does meal timing','change glucose?','The Longevity Blueprint · Live online',1),
 S(30,1,2.5,'Same meal.','Different time.','Try a meal-timing experiment.'),
 S('a113',1.2,2.55,'Compare the two','glucose curves.','Abbott Lingo sensor included'),
 end('a110',3)]),
('Personal longevity plan','Banners','Study your biomarkers and build a written plan for your next 90 days.',[S('a137',.73,0,'Build your own','longevity plan.','18 live classes · A personal 90-day plan')]),
('Which supplements?','Banners','Learn to evaluate the evidence behind supplements and bring informed questions to your clinician.',[S('a130',1.5,0,'Which supplements','are worth taking?','Study the evidence in 18 live classes.',1)]),
('Glucose after meals','Banners','See how your glucose responds after a meal, then learn to interpret the results.',[S('a113',1.74,0,'Learn how food','affects glucose.','18 live classes · Lingo sensor included')]),
('A stronger future','Banners','Design a weekly plan for strength, mobility and endurance with a live instructor.',[S(49,2,0,'Learn to train','for longevity.','18 live classes · A personal training plan',1)]),
('Live longevity course','Banners','The Longevity Blueprint brings nutrition, sleep, exercise and health data together in one live course.',[S(34,2.45,0,'The Longevity','Blueprint','18 live classes · Your personal health plan')])]
def run(args,**kw):
 return sp.run(['ffmpeg','-nostdin','-y','-hide_banner','-loglevel','error','-threads','2']+list(map(str,args)),check=True,**kw)
def font(size,face='regular'):
 return ImageFont.truetype('rawlla/'+face+'.ttf' if face!='sans' else '/usr/share/fonts/truetype/lato/Lato-Medium.ttf',int(size*2))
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
