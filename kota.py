# Generator skrip Sculta-Pipe untuk kota kecil (Z ke atas, satuan meter)
L=[]
def mat(name,c,rough=0.85): return f'mat("{name}",color=({c[0]},{c[1]},{c[2]}),roughness={rough})'
C=dict(grass=(0.36,0.58,0.27),road=(0.17,0.18,0.20),line=(0.95,0.92,0.75),walk=(0.66,0.66,0.62),
 wall1=(0.93,0.82,0.63),wall2=(0.72,0.83,0.87),wall3=(0.90,0.66,0.55),wall4=(0.95,0.94,0.89),
 roof1=(0.66,0.22,0.16),roof2=(0.22,0.31,0.48),glass=(0.16,0.34,0.50),door=(0.33,0.19,0.11),
 trunk=(0.36,0.23,0.13),leaf=(0.16,0.42,0.20),water=(0.20,0.55,0.75),carr=(0.80,0.12,0.10),cary=(0.95,0.70,0.08))
def part(n,expr,m): L.append(f'{n} = {expr} | {mat(m,C[m])}')
def box(n,m,sx,sy,sz,x,y,z0): part(n,f'box({sx},{sy},{sz},at=({x},{y},{z0+sz/2}))',m)

box("tanah","grass",60,60,0.5,0,0,-0.5)
box("jalan_ew","road",60,5,0.05,0,0,0)
box("jalan_n","road",5,27.5,0.05,0,16.25,0)
box("jalan_s","road",5,27.5,0.05,0,-16.25,0)
for i,x in enumerate(range(-28,29,4)):
    if abs(x)>2: box(f"garis_x{i}","line",1.8,0.18,0.02,x,0,0.05)
for i,y in enumerate(range(-28,29,4)):
    if abs(y)>3: box(f"garis_y{i}","line",0.18,1.8,0.02,0,y,0.05)
n=0
for sx in (-1,1):
    for sy in (-1,1):
        box(f"trotoar_a{n}","walk",27.5,1.2,0.12,sx*16.25,sy*3.1,0)
        box(f"trotoar_b{n}","walk",1.2,26.3,0.12,sx*3.1,sy*16.85,0); n+=1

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


def hip(n,m,x,y,w,d,z,rise):  # atap limas memanjang
    pts=lambda a,b:f"[({x-a},{y-b}),({x+a},{y-b}),({x+a},{y+b}),({x-a},{y+b})]"
    part(n,f"loft([({z},{pts(w/2+0.35,d/2+0.35)}),({z+rise},{pts(max(w/2-1.5,0.1),0.04)})])",m)
def sign(n,text,x,y,z,h,m):  # tulisan menghadap selatan (arah kamera awal)
    part(n,f'text3d("{text}",height={h},depth=0.08) | rot(90,0,0) | align(x,center,{x}) | align(y,center,{y}) | align(z,center,{z})',m)

# rumah besar dua lantai dengan garasi
def big_house(i,x,y,wall,roof):
    w,d,h=6.4,5.0,4.8; f=y-d/2
    box(f"vila{i}",wall,w,d,h,x,y,0)
    hip(f"atapvila{i}",roof,x,y,w,d,h,2.0)
    box(f"pintuvila{i}","door",1.1,0.1,2.0,x,f-0.03,0)
    box(f"kanopi{i}",roof,2.2,1.1,0.18,x,f-0.55,2.25)
    for k,(dx,z) in enumerate([(-2.1,0.8),(2.1,0.8),(-2.1,3.1),(0,3.1),(2.1,3.1)]):
        box(f"jendelavila{i}_{k}","glass",1.1,0.1,1.1,x+dx,f-0.03,z)
    box(f"garasi{i}",wall,3.0,4.0,2.4,x+w/2+1.5,y-0.5,0)
    box(f"atapgarasi{i}",roof,3.3,4.3,0.25,x+w/2+1.5,y-0.5,2.4)
    box(f"pintugarasi{i}","walk",2.4,0.1,1.9,x+w/2+1.5,y-2.53,0)
big_house(1,-24,-9,"wall4","roof1")
big_house(2,-24,-21,"wall1","roof2")
big_house(3,-12,-24,"wall2","roof1")

# toko kecil di tepi jalan utama
def shop(i,x,y,wall,awn,name):
    f=y-1.8
    box(f"toko{i}",wall,4.2,3.6,2.8,x,y,0)
    box(f"toko_atap{i}","walk",4.4,3.8,0.2,x,y,2.8)
    box(f"toko_papan{i}",awn,3.8,0.2,0.85,x,y-1.7,3.0)
    sign(f"toko_nama{i}",name,x,y-1.85,3.43,0.5,"line")
    for k in range(7):  # kanopi garis-garis
        box(f"toko_tenda{i}_{k}",awn if k%2==0 else "wall4",0.6,1.1,0.15,x-1.8+k*0.6,f-0.55,2.15)
    box(f"toko_etalase{i}","glass",2.3,0.1,1.4,x-0.7,f-0.03,0.5)
    box(f"toko_pintu{i}","door",0.9,0.1,1.8,x+1.35,f-0.03,0)
shop(1,21.5,6.5,"wall4","carr","TOKO")
shop(2,26.8,6.5,"wall1","roof2","WARUNG")

# gedung sekolah dua lantai, halaman, dan tiang bendera
sx,sy=17,-17
box("halaman","walk",20,8,0.06,sx,sy-6.8,0)
box("sekolah","wall4",18,5.4,4.6,sx,sy,0)
hip("atap_sekolah","roof1",sx,sy,18,5.4,4.6,1.8)
f=sy-2.7
box("lobi","wall1",4.2,1.0,5.0,sx,f-0.4,0)
box("pintu_sekolah","door",1.8,0.1,2.1,sx,f-0.93,0)
box("papan_sekolah","roof2",3.9,0.12,0.9,sx,f-0.94,3.4)
sign("nama_sekolah","SEKOLAH",sx,f-1.05,3.85,0.55,"line")
for fl,z in enumerate((0.8,2.9)):
    for k,dx in enumerate((-7.6,-5.6,-3.6,3.6,5.6,7.6)):
        box(f"jendela_sekolah{fl}_{k}","glass",1.3,0.1,1.1,sx+dx,f-0.03,z)
part("tiang","cyl(0.08,5,segs=8,at=(11,-25,2.5))","line")
box("bendera_merah","carr",1.4,0.06,0.45,11.75,-25,4.5)
box("bendera_putih","wall4",1.4,0.06,0.45,11.75,-25,4.05)

# taman dengan kolam
part("tepi_kolam","pipe(2.6,2.2,0.35,at=(-12,17,0.17))","walk")
part("air","cyl(2.2,0.2,at=(-12,17,0.1))","water")
trees=[(-5,6),(-5,10),(-5,14),(-5,18),(-18,6),(-18,11),(-18,17),(-8,17),(-16,14),
 (5,14),(18,17),(-19,-14),(-12,-11),(-5,-20),(-5,-25),(-27,-27),(-19,-27),
 (-27,7),(-24,15),(-27,24),(-18,25),(-10,26),(-24,26),(6,25),(14,24),(22,18),(26,25),(26,13),
 (5,-9),(5,-15),(27,-8),(22,-8),(28,-27),(6,-28)]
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
