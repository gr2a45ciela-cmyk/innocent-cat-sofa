"""Generate /output/entry.png: an innocent cat beside a shredded sofa.
Pure standard library, deterministic, 1024x1024 PNG, no text.
"""
import math, os, struct, zlib
W = H = 1024
buf = bytearray(W * H * 3)

def px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i:i+3] = bytes(c)

def rect(x0, y0, x1, y1, c):
    for y in range(max(0,y0), min(H,y1)):
        for x in range(max(0,x0), min(W,x1)):
            px(x, y, c)

def ellipse(cx, cy, rx, ry, c):
    for y in range(int(cy-ry), int(cy+ry)+1):
        for x in range(int(cx-rx), int(cx+rx)+1):
            if ((x-cx)/rx)**2 + ((y-cy)/ry)**2 <= 1:
                px(x, y, c)

def ring(cx, cy, rx, ry, w, c):
    for y in range(int(cy-ry-w), int(cy+ry+w)+1):
        for x in range(int(cx-rx-w), int(cx+rx+w)+1):
            d = ((x-cx)/rx)**2 + ((y-cy)/ry)**2
            if 1-w/60 <= d <= 1+w/60:
                px(x, y, c)

def poly(pts, c):
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    for y in range(min(ys), max(ys)+1):
        for x in range(min(xs), max(xs)+1):
            inside=False; j=len(pts)-1
            for i in range(len(pts)):
                xi,yi=pts[i]; xj,yj=pts[j]
                if (yi>y) != (yj>y) and x < (xj-xi)*(y-yi)/(yj-yi)+xi:
                    inside=not inside
                j=i
            if inside: px(x,y,c)

def line(x0,y0,x1,y1,w,c):
    steps=max(abs(x1-x0),abs(y1-y0),1)
    for s in range(steps+1):
        t=s/steps
        ellipse(x0+(x1-x0)*t, y0+(y1-y0)*t, w, w, c)

def rrect(x0,y0,x1,y1,r,c):
    rect(x0+r,y0,x1-r,y1,c); rect(x0,y0+r,x1,y1-r,c)
    for cx,cy in [(x0+r,y0+r),(x1-r,y0+r),(x0+r,y1-r),(x1-r,y1-r)]:
        ellipse(cx,cy,r,r,c)

# room: warm wall, wooden floor
for y in range(H):
    if y < 720:
        c=(238-int(y*0.03),214-int(y*0.04),178-int(y*0.03))
    else:
        c=(150-int((y-720)*0.12),102-int((y-720)*0.08),66-int((y-720)*0.05))
    rect(0,y,W,y+1,c)
for x in range(-200,1200,170):
    line(x,1024,x+260,720,3,(112,74,45))
rect(0,712,W,726,(196,164,124))
# window with daylight, top left
rrect(64,64,356,372,18,(250,246,230))
rect(84,84,336,352,(168,216,228))
ellipse(150,150,44,44,(255,226,120))
ellipse(250,150,62,28,(245,250,252)); ellipse(300,132,44,24,(245,250,252))
rect(202,84,218,352,(250,246,230)); rect(84,208,336,224,(250,246,230))
poly([(64,64),(118,64),(92,372),(64,372)],(176,84,84))
poly([(356,64),(302,64),(328,372),(356,372)],(176,84,84))
# picture frame, top right
rrect(700,70,940,250,10,(96,66,44)); rect(720,90,920,230,(214,230,220))
ellipse(820,150,52,40,(238,166,84)); poly([(782,128),(800,92),(818,124)],(238,166,84)); poly([(822,124),(842,92),(856,130)],(238,166,84))
# rug
ellipse(512,892,470,112,(146,64,72)); ellipse(512,892,420,92,(172,86,90)); ellipse(512,892,350,70,(196,116,112))
# sofa shadow and body (right, dominant)
ellipse(690,800,330,52,(92,58,42))
rrect(430,300,962,660,70,(18,96,104))
rrect(462,330,700,590,48,(24,116,124))
rrect(690,330,928,590,48,(20,108,118))
line(695,340,695,580,5,(12,74,82))
rrect(448,540,944,720,46,(16,104,114))
rrect(470,560,688,680,36,(30,128,136))
rrect(700,560,922,680,36,(26,120,128))
# arms
rrect(392,430,520,740,58,(14,88,98))
rrect(852,430,984,740,58,(14,88,98))
ellipse(456,452,64,42,(34,134,142)); ellipse(918,452,64,42,(34,134,142))
rect(470,720,500,790,(74,48,32)); rect(880,720,910,790,(74,48,32))
# shredded left arm: torn opening, stuffing bursting out
poly([(420,500),(486,478),(512,540),(472,590),(500,646),(430,660),(402,580)],(8,52,60))
for cx,cy,r in [(448,530,34),(486,560,30),(438,600,32),(482,622,26),(420,566,24)]:
    ellipse(cx,cy,r,r*0.78,(250,242,222))
for x0,y0,x1,y1 in [(430,505,492,545),(424,560,500,600),(438,625,496,590),(455,490,470,650)]:
    line(x0,y0,x1,y1,4,(236,230,205))
# claw slashes across seat cushion
for i in range(5):
    line(560+i*34,585,610+i*34,665,5,(240,236,214))
    line(565+i*34,590,612+i*34,662,2,(10,60,68))
for cx,cy,r in [(600,640,24),(660,610,20),(730,650,26),(800,620,18)]:
    ellipse(cx,cy,r,r*0.7,(250,242,222))
# loose threads hanging
for x in (452,486,620,742):
    line(x,660,x-18,724,3,(240,236,214)); line(x-18,724,x+8,756,3,(240,236,214))
# fallen stuffing on floor
for cx,cy,r in [(470,820,34),(560,858,26),(760,836,30),(860,872,22),(390,872,20)]:
    ellipse(cx,cy,r,r*0.55,(250,242,222))
# cat shadow
ellipse(268,902,190,42,(104,62,46))
# tail curling around, striped
for t in range(41):
    a=math.pi*(0.15+0.85*t/40)
    ellipse(268+185*math.cos(a),842+58*math.sin(a),30,26,(232,138,62))
for t in range(0,41,8):
    a=math.pi*(0.15+0.85*t/40)
    ellipse(268+185*math.cos(a),842+58*math.sin(a),12,24,(196,96,40))
# body sitting upright
ellipse(268,700,150,190,(240,150,70))
ellipse(268,735,92,140,(252,232,200))
for y in (590,640,690):
    line(150,y,205,y+18,9,(205,104,44)); line(386,y,331,y+18,9,(205,104,44))
# front legs and paws planted neatly ("wasn't me")
rrect(196,760,248,896,24,(240,150,70)); rrect(288,760,340,896,24,(240,150,70))
ellipse(222,898,46,24,(252,232,200)); ellipse(314,898,46,24,(252,232,200))
for x in (205,222,239,297,314,331):
    line(x,884,x,906,3,(190,120,80))
# one paw raised in a shrug, far from the sofa arm
line(380,680,448,590,34,(240,150,70))
ellipse(458,572,42,50,(252,232,200))
for dx in (-24,0,24):
    ellipse(458+dx,528,13,18,(252,232,200))
ellipse(458,580,16,12,(236,140,150))
# head: big, round, completely innocent
dx=0
poly([(168,420),(196,300),(268,382)],(240,150,70))
poly([(368,420),(340,300),(268,382)],(240,150,70))
poly([(190,402),(206,338),(244,386)],(248,178,178))
poly([(346,402),(330,338),(292,386)],(248,178,178))
ellipse(268,470,152,132,(244,158,76))
ellipse(268,528,96,72,(252,232,200))
for x in (222,268,314):
    line(x,352,x,398,10,(205,104,44))
line(150,470,196,486,9,(205,104,44)); line(386,470,340,486,9,(205,104,44))
# huge pleading eyes looking up at viewer
for cx in (206,330):
    ellipse(cx,468,42,50,(255,255,255))
    ellipse(cx,472,30,40,(74,160,96))
    ellipse(cx,474,15,28,(24,24,28))
    ellipse(cx-11,452,10,13,(255,255,255))
    ellipse(cx+13,492,5,7,(255,255,255))
    line(cx-42,424,cx+38,414,7,(170,84,36))
# nose, small w mouth, whiskers
poly([(252,532),(284,532),(268,550)],(232,110,130))
line(268,550,268,562,4,(150,80,60))
line(268,562,246,574,4,(150,80,60)); line(268,562,290,574,4,(150,80,60))
for y0,y1 in [(520,506),(540,540),(560,574)]:
    line(176,y0,84,y1,3,(255,250,240)); line(360,y0,452,y1,3,(255,250,240))
# a single tuft of stuffing stuck on the cat's ear: the evidence
ellipse(196,322,26,20,(250,242,222)); ellipse(220,306,18,14,(250,242,222))
# write PNG
raw=b''.join(b'\x00'+bytes(buf[y*W*3:(y+1)*W*3]) for y in range(H))
def chunk(tag,data):
    return struct.pack('>I',len(data))+tag+data+struct.pack('>I',zlib.crc32(tag+data)&0xffffffff)
png=(b'\x89PNG\r\n\x1a\n'
     +chunk(b'IHDR',struct.pack('>IIBBBBB',W,H,8,2,0,0,0))
     +chunk(b'IDAT',zlib.compress(raw,9))
     +chunk(b'IEND',b''))
try:
    os.makedirs('/output',exist_ok=True)
    path='/output/entry.png'
except OSError:
    os.makedirs('output',exist_ok=True)
    path='output/entry.png'
with open(path,'wb') as f:
    f.write(png)
print(path, len(png))
