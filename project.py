"""Editable campaign: Python 3.10+, Pillow, numpy, FFmpeg with x264."""
import csv, json, sys, os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
from cutlla import films, make, feed, poster, out, masters
out.mkdir(parents=True,exist_ok=True)
def export():
 with open('Edit-scenes.csv','w',encoding='utf-8-sig',newline='') as file:
  writer=csv.writer(file)
  writer.writerow(['Ad','Scene','Clip','Start_seconds','Duration_seconds','Headline_line_1','Headline_line_2','Supporting_copy','Layout','Group','Caption_opening'])
  for i,(title,group,caption,shots) in enumerate(films,1):
   for n,(clip,start,dur,a,b,c,k) in enumerate(shots,1):
    writer.writerow([i,n,clip+'.mp4',start,dur,a,b,c,k,group,caption if n==1 else ''])
def read():
 result={}
 with open('Edit-scenes.csv',encoding='utf-8-sig',newline='') as file:
  for row in csv.DictReader(file):
   i=int(row['Ad']);a=row['Headline_line_1'];b=row['Headline_line_2']
   if i not in result:result[i]=[a+' '+b,row['Group'],row['Caption_opening'],[]]
   result[i][-1].append((Path(row['Clip']).stem,float(row['Start_seconds']),float(row['Duration_seconds']),a,b,row['Supporting_copy'],int(row['Layout'])))
 return result
def save_copy(data):
 ads=[];lines=[]
 for i,(title,group,caption,shots) in data.items():
  t=sum(round(r[2]*24) for r in shots)/24
  full=caption+'\n\nThe Longevity Blueprint is an 18-week online course from Longevity Life Academy. Join a live class of 8 to 15 people each week and finish with a written 90-day plan.\n\n$79 for the first month, then 4 monthly payments of $169 ($755 total). Explore the course and enroll online.'
  lines.append(f'{i:02}  Live longevity course | {title}\n\n{full}')
  ads.append(dict(id=f'{i:02}',title=title,group=group,copy=caption,duration=round(t,1),full=full))
 payload=json.dumps(ads,indent=2,ensure_ascii=False)
 Path('lla-review/ads.json').write_text(payload,encoding='utf-8')
 Path('lla-review/ads.js').write_text('window.campaign='+payload+';',encoding='utf-8')
 Path('Captions.txt').write_text('\n\n\n'.join(lines),encoding='utf-8')
if __name__=='__main__':
 if not Path('Edit-scenes.csv').exists():export()
 data=read();save_copy(data)
 for i in (list(data) if 'all' in sys.argv else [int(x) for x in sys.argv[1:]]):
  rows=data[i][-1]
  poster(i,rows[0],i>10)
  if i<=10:make(i,rows);feed(i)
