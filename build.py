import json,base64,os
from pathlib import Path
read=lambda f:Path(f).read_text()
url=json.loads(read('urls.json'))
labels={'ps':'PlayStationTrophies · PS4 roadmap','ach':'Jegged · Trophy requirements','date':'Caves of Narshe · Date night','miss':'Caves of Narshe · Missable items','steam':'Steam · Missable & optional content','points':'Steam · Date mechanics','list':'Steam · Important missables','zero':'PS4 discussion · Excavation limits','jd':'Jegged · Affection values','aer':'Jegged · Aeris’s Limits','vin':'Jegged · Mansion recruit','yuf':'Jegged · Forest recruit','brom':'PS4 players · Best Bromance','rare':'GameFAQs · Missable items','items':'Neoseeker · Item locations','es':'FF7.info · Enemy skills','rpg':'RPG Site · Completion guide','code':'GameFAQs · PS4 inputs','ter':'GameFAQs · Terence’s date mechanics','pap':'Papastew · Date mechanics','ll':'GameFAQs · Limit requirements','gil':'Jegged · Earning gil','ap':'Jegged · Leveling materia','limits':'Jegged · Learning Limits','cheat':'Jegged · Item duplication'}
labels.update(flower='Yinza · Flower dialogue',script='Yinza · Mansion dialogue',train='Arqade · Train controls',route='PS4 players · Barret route',talk='Reddit · Disc 2 skill windows',catalog='PS4 trophy list')
labels.update(fortguide='GameFAQs · Fort Condor wins and rewards',comb='Gamer Corner · Magic Comb',weapons='FF7.info · Weapon stats')
labels.update(racing='FF7.info · Chocobo racing',manual='PlayStation · Original game manual',exchange='Reddit · Swapping materia between characters',morph='Flactem · Gelnika and Morph',master='FF7.info · Materia guide')
groups=[]
sources={}
def register(keys):
 refs=keys.split()
 assert refs, 'Add at least one source'
 for k in refs:
  label=labels.get(k,'Jegged · '+('Area guide '+k[1:] if k[0]=='g' and k[1:].isdigit() else k.replace('-',' ')))
  sources[k]=[label,url[k]]
 return refs

for line in read('guide.txt').splitlines():
 if line.startswith('#'):
  g=dict(d=int(line[1]),name=line[3:],rows=[],tips=[])
  groups.append(g)
 else:
  typ,when,title,body,refs,spoiler,prompt,detail=line.split('|')
  g['rows'].append(dict(t=typ,w=when,h=title,b=body,s=register(refs),x=spoiler,prompt=prompt,steps=detail.split('~') if detail else []))
# Notes live outside the checkpoint lists so inserting one cannot renumber saved checks.
for line in read('tips.txt').splitlines():
 anchor,when,title,body,refs,spoiler=line.split('|')
 area,after=map(int,anchor.split('.'))
 g=groups[area]
 assert 0 <= area and 0 <= after <= len(g['rows']) and all(t['after']!=after for t in g['tips']), anchor
 g['tips'].append(dict(t='T',id=f'tip-{area}-{after}',after=after,w=when,h=title,b=body,s=register(refs),x=spoiler,steps=[]))
gallery=json.loads(read('screenshots.json'))
images={}
for group in groups:
 group['photos']=gallery[group['name']]
 for photo in group['photos']:
  ident=photo['id']
  assert 0 < photo['row'] <= len(group['rows']) and photo['source'] in sources
  images[ident]='data:image/webp;base64,'+base64.b64encode(Path('screenshots',ident+'.webp').read_bytes()).decode()
out=read('page.html').replace('@images',json.dumps(images)).replace('@groups',json.dumps(groups,ensure_ascii=False)).replace('@sources',json.dumps(sources,ensure_ascii=False))
for f in ['art.webp','bold.ttf','sans.ttf','serif.ttf']:out=out.replace('@'+f,base64.b64encode(Path(f).read_bytes()).decode())
out=out.replace('@licenses',read('sans.license')+read('serif.license'))
Path('index.html').write_text(out)
print(len(groups),'areas,',sum(len(g['rows']) for g in groups),'checks,',sum(len(g['tips']) for g in groups),'tips,',len(sources),'sources')
