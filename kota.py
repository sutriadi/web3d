# Generator skrip Sculta-Pipe untuk kota kecil (Z ke atas, satuan meter)
L=[]
def mat(name,c,rough=0.85): return f'mat("{name}",color=({c[0]},{c[1]},{c[2]}),roughness={rough})'
C=dict(grass=(0.36,0.58,0.27),road=(0.17,0.18,0.20),line=(0.95,0.92,0.75),walk=(0.66,0.66,0.62),
 wall1=(0.93,0.82,0.63),wall2=(0.72,0.83,0.87),wall3=(0.90,0.66,0.55),wall4=(0.95,0.94,0.89),
 roof1=(0.66,0.22,0.16),roof2=(0.22,0.31,0.48),glass=(0.16,0.34,0.50),door=(0.33,0.19,0.11),
 trunk=(0.36,0.23,0.13),leaf=(0.16,0.42,0.20),water=(0.20,0.55,0.75),carr=(0.80,0.12,0.10),cary=(0.95,0.70,0.08))
def part(n,expr,m): L.append(f'{n} = {expr} | {mat(m,C[m])}')
def box(n,m,sx,sy,sz,x,y,z0): part(n,f'box({sx},{sy},{sz},at=({x},{y},{z0+sz/2}))',m)

box("tanah","grass",44,44,0.5,0,0,-0.5)
box("jalan_ew","road",44,5,0.05,0,0,0)
box("jalan_n","road",5,19.5,0.05,0,12.25,0)
box("jalan_s","road",5,19.5,0.05,0,-12.25,0)
for i,x in enumerate(range(-20,21,4)):
    if abs(x)>2: box(f"garis_x{i}","line",1.8,0.18,0.02,x,0,0.05)
for i,y in enumerate(range(-20,21,4)):
    if abs(y)>3: box(f"garis_y{i}","line",0.18,1.8,0.02,0,y,0.05)
n=0
for sx in (-1,1):
    for sy in (-1,1):
        box(f"trotoar_a{n}","walk",19.5,1.2,0.12,sx*12.25,sy*3.1,0)
        box(f"trotoar_b{n}","walk",1.2,18.3,0.12,sx*3.1,sy*12.85,0); n+=1

def house(i,x,y,wall,roof,face):  # face = arah pintu pada sumbu y (+1/-1)
    w,d,h=4.4,3.8,2.6
    box(f"rumah{i}",wall,w,d,h,x,y,0)
    a,b=d/2+0.35,w/2+0.3
    pts=lambda sx,sy:f"[({x-sx},{y-sy}),({x+sx},{y-sy}),({x+sx},{y+sy}),({x-sx},{y+sy})]"
    part(f"atap{i}",f"loft([({h},{pts(b,a)}),({h+1.7},{pts(b-1.3,0.04)})])",roof)
    box(f"cerobong{i}","door",0.45,0.45,1.5,x+1.1,y-face*0.7,h+0.4)
    f=y+face*(d/2+0.03)
    box(f"pintu{i}","door",0.8,0.08,1.5,x,f,0)
    for k,dx in enumerate((-1.35,1.35)): box(f"jendela{i}_{k}","glass",0.85,0.08,0.85,x+dx,f,0.95)

# blok selatan: rumah warga
house(1,-8,-7,"wall1","roof1",1); house(2,-15,-7,"wall2","roof2",1)
house(3,-8,-15,"wall3","roof2",1); house(4,-15,-15,"wall4","roof1",1)
house(5,8,-7,"wall4","roof2",1);   house(6,15,-7,"wall1","roof1",1)

def tower(i,x,y,w,d,floors,wall):
    h=floors*1.6+0.4
    box(f"gedung{i}",wall,w,d,h,x,y,0)
    box(f"parapet{i}","walk",w+0.3,d+0.3,0.3,x,y,h)
    for fl in range(floors):
        for k in range(int(w//1.4)):
            dx=-w/2+0.9+k*(w-1.8)/max(1,int(w//1.4)-1)
            box(f"kaca{i}_{fl}_{k}","glass",0.8,0.08,0.9,x+dx,y-d/2-0.03,0.6+fl*1.6)
tower(1,8,8,5,4.5,5,"wall2"); tower(2,15,9,4.5,4.5,3,"wall3"); tower(3,9,16,6,4,4,"wall4")

# balai kota dengan menara jam
box("balai","wall1",7,5,3.4,-11,9,0)
part("atap_balai","loft([(3.4,[(-14.8,6.2),(-7.2,6.2),(-7.2,11.8),(-14.8,11.8)]),(5.0,[(-13,8.9),(-9,8.9),(-9,9.1),(-13,9.1)])])","roof1")
box("menara","wall4",2,2,7,-11,7.2,0)
part("atap_menara","cone(1.6,0.02,2.2,segs=4,at=(-11,7.2,8.1),rot=(0,0,45))","roof2")
part("jam","cyl(0.6,0.1,segs=24,axis=y,at=(-11,6.16,6))","line")
box("pintu_balai","door",1.2,0.1,2,-11,6.18,0)

# taman dengan kolam
part("tepi_kolam","pipe(2.6,2.2,0.35,at=(-12,17,0.17))","walk")
part("air","cyl(2.2,0.2,at=(-12,17,0.1))","water")
trees=[(-5,6),(-5,10),(-5,14),(-5,18),(-18,6),(-18,11),(-18,17),(-8,17),(-16,14),
 (5,-13),(8,-16),(12,-14),(16,-17),(18,-12),(14,-12),(6,-19),(18,6),(17,17),(-19,-11),(-12,-11),(5,14)]
for i,(x,y) in enumerate(trees):
    part(f"batang{i}",f"cyl(0.22,1.2,segs=8,at=({x},{y},0.6))","trunk")
    part(f"daun{i}a",f"cone(1.25,0.02,1.8,segs=8,at=({x},{y},1.9))","leaf")
    part(f"daun{i}b",f"cone(0.95,0.02,1.5,segs=8,at=({x},{y},2.7))","leaf")

def car(i,x,y,col,along):
    lx,ly=(2.2,1.1) if along=="x" else (1.1,2.2)
    box(f"mobil{i}",col,lx,ly,0.5,x,y,0.3)
    box(f"kabin{i}","glass",lx*(0.55 if along=="x" else 0.9),ly*(0.9 if along=="x" else 0.55),0.45,x,y,0.8)
    k=0
    for a in (-0.7,0.7):
        for b in (-0.55,0.55):
            wx,wy,ax=(x+a,y+b,"y") if along=="x" else (x+b,y+a,"x")
            part(f"roda{i}_{k}",f"cyl(0.3,0.22,segs=12,axis={ax},at=({wx},{wy},0.35))","road"); k+=1
car(1,-9,-1.2,"carr","x"); car(2,11,1.2,"cary","x"); car(3,1.2,-11,"cary","y")
open("kota.sculta","w").write("\n".join(L)+"\n")
