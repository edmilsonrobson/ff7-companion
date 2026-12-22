import random,math
random.seed(7)
r=random.randint
print('''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="270" viewBox="0 0 900 270">
<defs>
<linearGradient id="sky" x2="0" y2="1"><stop stop-color="#d5e8e6"/><stop offset=".66" stop-color="#faf5db"/><stop offset="1" stop-color="#cadacc"/></linearGradient>
<linearGradient id="fade"><stop stop-color="#f8f8f2"/><stop offset=".36" stop-color="#f8f8f2" stop-opacity="0"/></linearGradient>
<linearGradient id="steel"><stop stop-color="#406669"/><stop offset=".5" stop-color="#173b44"/><stop offset="1" stop-color="#315255"/></linearGradient>
</defs><path fill="url(#sky)" d="M0 0H900V270H0Z"/><circle cx="558" cy="102" r="74" fill="#fffce8" opacity=".9"/>''')
def path(d,c,extra=''):
 print(f'<path d="{d}" fill="{c}" {extra}/>')
def rect(x,y,w,h,c):
 print(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
for i in range(34):
 x,y=r(20,900),r(30,139)
 path(f'M{x-87} {y}q37 -1 47 -4q12 -7 23 -4q17 -14 33 0q17 -3 25 4l60 4Z','#fffdf1','opacity=".52"')
for i,c in enumerate(['#cfddcf','#b2cdbe','#96bcad','#739f97']):
 pts=[]
 for x in range(0,911,6):
  y=int(118+i*28+22*math.sin(.018*x+i)+10*math.sin(.06*x+i)+r(-5,5)-max(x-705,0)*.39)
  pts.append(f'{x},{y}')
 path('M0 270L'+' '.join(pts)+'V270Z',c)
for x,y,s in [(317,82,6),(348,63,9),(362,79,4),(615,49,7),(636,38,4),(599,58,4),(273,99,5)]:
 path(f'M{x-s} {y-3}q{s} 0 {s} 3q3 -5 {s} -4q-5 0 -{s} 6Z','#416769')
# the plate
for x in range(260,708,6):
 y=int(177-19*math.sin((x-260)*.007)+r(-22,12))
 rect(x,y,r(5,13),185-y,'#88aaa0')
for x,y,w in [(385,112,12),(420,100,15),(470,90,9),(439,91,12),(520,97,13),(579,107,10),(540,115,12),(597,126,10),(345,134,9)]:
 for i in range(12):
  print(f'<ellipse cx="{x+5+i*5}" cy="{y-4-i*3}" rx="{4+i*1.6}" ry="{5+i*.46}" fill="#fcfbec" opacity=".42"/>')
 rect(x,y,w,175-y,'#658c85');rect(x,y,3,180-y,'#aec5ad')
 for j in [0,5,22,30]:rect(x-1,y+j,w+2,2,'#507b78')
for x in range(320,655,11):
 y=r(128,167)
 rect(x,y,13,183-y,'#4f7975');rect(x,y,4,180-y,'#84aaa0')
 for z in range(y+4,171,7):rect(x+6,z,3,2,random.choice(['#fbdf99','#356164','#b9edd1']))
# central tower
for x,y,h in [(486,21,120),(491,39,52),(478,34,40),(500,49,35),(469,52,41)]:
 rect(x,y,1,h,'#2e595d');rect(x,y,2,2,'#d07957')
for y,w,h in [(53,9,16),(62,16,13),(72,23,34),(97,29,14),(106,38,29),(132,52,29),(155,74,19)]:
 x=486-w//2
 rect(x,y,w,h,'#375e60');rect(x+2,y,round(w/3),h,'#71948a')
 for k in range(x+4,x+w,5):rect(k,y+2,2,h-3,'#2c5357')
 for k in range(2,h,6):rect(x-1,y+k,w+2,1,'#a1c9ae')
 rect(x-3,y,w+6,3,'#214851')
for x in range(276,700,16):
 y=r(160,181)
 rect(x,y,17,215-y,'#366869');rect(x,y,4,215-y,'#698f83')
 rect(x+7,y-8,3,9,'#335957')
 for j in range(4):rect(x+8,y+j*6+3,6,2,'#96cbb1')
for y,c in [(181,'#8ab7a5'),(184,'#254e54'),(194,'#608581'),(197,'#1f484d')]:
 path(f'M263 {y-12}Q480 {y+11} 716 {y-14}v8Q480 {y+26} 263 {y}Z',c)
for x,y,s in [(315,149,.65),(377,136,.85),(612,137,.86),(667,152,.74),(507,148,1)]:
 print(f'<g transform="translate({x} {y}) scale({s})">')
 path('M-22 7L-16 -4H16L22 7L28 54L42 84H-42L-28 54Z','#274e52')
 path('M-19 9L-12 3H-5L-10 57L-25 79H-35L-23 54Z','#64948a')
 for j in [1,8,14,41,46]:rect(-21,j,42,3,'#173f45')
 for j in [-17,-10,9,16]:
  rect(j,17,3,17,'#96ebbd')
  path(f'M{j} 44v15l{j} 14v12','none','stroke="#81a996" stroke-width="3"')
 rect(-14,-6,28,3,'#8bcee0')
 for j in range(7):
  print(f'<circle cx="{j*3}" cy="{-8-j*3}" r="{4+j}" fill="#dcffde" opacity=".28"/>')
 print('</g>')
for x,h in [(259,144),(221,173),(578,135),(792,96),(876,46),(831,133)]:
 rect(x,h,3,270-h,'#335359')
 for y in [h+8,h+15]:
  rect(x-8,y,20,2,'#335359')
  path(f'M{x} {y}q60 58 119 13t124 -9','none','stroke="#345657" stroke-width="1"')
for i,c in enumerate(['#527e73','#305b56','#163e40']):
 for x in range(40,925,5):
  y=int(225+14*i+15*math.sin(.014*x+i)-max(0,x-760)*.44+r(-6,7))
  h=r(8,30)+max(0,x-805)//2
  rect(x,y,6,270-y+20,c)
  path(f'M{x} {y-h}l-4 {h*.5}h2l-6 {h*.35}h3l-5 10h20l-5 -10h3l-6 {-h*.35}h2Z',c)
# sword
print('<g transform="translate(680 233) rotate(21)">')
path('M-23 10V-134H23V-6L-1 15Z','url(#steel)','stroke="#142f39" stroke-width="2"')
path('M-23 10V-134H-15L-17 6Z','#e0e6d6')
path('M20 -132H23V-5L19 0Z','#112d33')
rect(-26,-139,52,8,'#133137');rect(-25,-138,49,2,'#bc9964')
for j in [-116,-102]:
 print(f'<circle cy="{j}" r="5.3" fill="#152e35" stroke="#94aaa0"/><circle cy="{j}" r="3" fill="#a8edbf"/>')
rect(-5,-193,10,54,'#1b3339')
for y in range(-190,-143,5):path(f'M-4 {y}l8 -3v3l-8 3Z','#875448')
rect(-6,-194,12,6,'#183638');rect(-4,-193,9,2,'#d2b578')
print('</g>')
path('M326 271L398 255L521 244L553 233L589 236L620 221L676 215L718 222L742 235L778 230L834 213L900 227V271Z','#142f34')
path('M492 250L552 233L589 236L620 221L675 215L656 222L610 230L589 247L582 239Z M661 241L689 219L720 224L689 226Z','#4b6d60')
for i in range(170):
 x=r(420,898);y=int(229+abs(675-x)*.13+r(-6,9))
 path(f'M{x} {y}l{r(-7,6)} -{r(3,16)}l{r(-3,5)} {r(8,15)}Z','#173639')
print('<path d="M0 0H900V270H0Z" fill="url(#fade)"/></svg>')
