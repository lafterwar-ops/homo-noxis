"""Build the structural study and its offline viewer. Python 3.10+, numpy.
Authoring axes: east, north, up (metres). Export axes: east, up, south (glTF).
"""
from pathlib import Path
from math import pi, tau, cos, sin, asin, atan, hypot, floor, sqrt
from collections import Counter
import base64
import json
import struct
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parents[4] / "output/architecture/Hall-of-Ceremony"
NAME = "Hall-of-Ceremony"

# An artist's section, not a set of new narrative measurements.
HOUSES = ["Light", "Justice", "Shield", "Faith", "Balance"]
N = 240                                  # divisible by five
WALL, TOP, THROAT = 36., 128., 1.6
FORBIDDEN, FOOT, KNEES = 8.9, 12., 11.2
PUBLIC, GOING, RISE = 8, .75, .16
APRON = PUBLIC * RISE
FRONT, PIER, REAR = FOOT + PUBLIC*GOING, 20., 22.
HALF_BASE, SHAFT = 1.85, 1.43
CROWN, INNER, OUTER = 25., 18., 22.
LEVELS = [(APRON+5, 30.4), (APRON+10, 29.2)]
WIDTH, PRIVATE, RUN, DROP = 1.50, 32, .28, .18
LENGTH, AXLE, DISK, LIMIT = 125., 1.38, 1.03, 5.45
PIVOT = LENGTH + AXLE
EYE = LEVELS[1][0]+1.60
RAIL = LEVELS[1][1]+.25
TARGET = (0., KNEES, .004)
MATS = dict(ash="bcae96", edge="d3c5aa", ground="a89983", plinth="a89880",
            shaft="d1c1a4", riser="796b59", wall="655d54", gallery="958574",
            dark="38383a", void="20232a", rim="141820", brass="cc9d50",
            wire="ede6ce", face="806f57", stone="d2bd95", door="49413a")
parts = []
angles = np.linspace(0., tau, N+1)

def wall(z):
    return WALL - (WALL-THROAT)*(z-APRON)/(TOP-APRON)

def at(a, radius, z):
    return (radius*sin(a), radius*cos(a), z)

def space(a, x, y, z):
    return (x*cos(a) + y*sin(a), y*cos(a) - x*sin(a), z)

def gl(p):
    x,y,z = p
    return [float(x), float(z), float(-y)]

class Part:
    """Faces in authoring coordinates; identical vertices welded on export."""
    def __init__(self, group, name, material, az=0., office=""):
        self.name, self.group, self.material, self.az, self.office = name, group, material, az, office
        self.tri = []
        parts.append(self)

    def face(self, *points):
        p = [space(self.az,*v) if self.az else v for v in points]
        for i in range(1,len(p)-1):
            self.tri.append([p[0],p[i],p[i+1]])

    def band(self, r0,z0,r1,z1, path=angles, offset=(0.,0.)):
        # Revolve a section: outward on an upward wall, up on an inward ledge.
        def p(a,r,z):
            return (offset[0]+r*sin(a), offset[1]+r*cos(a),z)
        for a,b in zip(path,path[1:]):
            if not r1:
                self.face(p(b,r0,z0),p(a,r0,z0),p(a,0,z1))
            elif not r0:
                self.face(p(a,0,z0),p(a,r1,z1),p(b,r1,z1))
            else:
                self.face(p(b,r0,z0),p(a,r0,z0),p(a,r1,z1),p(b,r1,z1))

    def lathe(self, profile, offset=(0,0), path=angles):
        for (r,z),(s,w) in zip(profile,profile[1:]):
            self.band(r,z,s,w,path,offset)

    def annulus(self, inner,outer,lo,hi):
        self.lathe([(inner,lo),(outer,lo),(outer,hi),(inner,hi),(inner,lo)])

    def box(self,x0,x1,y0,y1,z0,z1):
        b = [(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0)]
        t = [(x,y,z1) for x,y,_ in b]
        self.face(*b[::-1])
        self.face(*t)
        for j in range(4):
            self.face(b[j-1],b[j],t[j],t[j-1])

def floor_and_tiers():
    Part("floor","Forbidden circle · flush inlay","dark").band(FORBIDDEN,0,0,0)
    Part("floor","Floor of the first ranks","ash").band(FOOT,0,FORBIDDEN,0)
    # A removable survey marker: zero step up, not a dais.
    Part("mark","Kailan · northern stone","brass").band(.245,.004,0,.004,
        np.linspace(0,tau,49), (0,KNEES))
    for n in range(PUBLIC):
        h, r = n*RISE, FOOT+n*GOING
        stair = Part("tiers",f"Public step {n+1:02}","edge" if n%2==0 else "ash")
        stair.lathe([(r+GOING,h+RISE),(r,h+RISE),(r,h)])
    # One terrace. Divide into five 72-degree sectors, each with a rectangular
    # gap inside the corresponding base. No false floor across the descent.
    w = WIDTH/2
    for i,office in enumerate(HOUSES):
        q = Part("floor",office+" · outer level","ground",i*tau/5,office)
        for s in (1,-1):
            rim = np.linspace(s*asin(w/WALL),s*pi/5,N//10+1)
            lip = np.linspace(s*asin(w/FRONT),s*pi/5,N//10+1)
            for a,b,c,d in zip(rim,rim[1:],lip,lip[1:]):
                corners = [at(b,WALL,APRON),at(a,WALL,APRON),at(c,FRONT,APRON),at(d,FRONT,APRON)]
                q.face(*corners[::s])
        for r in (FRONT,WALL):
            arc = np.linspace(-asin(w/r),asin(w/r),9)
            y = REAR if r==WALL else FRONT
            for a,b in zip(arc,arc[1:]):
                corners = [(r*sin(a),y,APRON),(r*sin(b),y,APRON),at(b,r,APRON),at(a,r,APRON)]
                q.face(*corners[::(1 if r==WALL else -1)])

def piers_and_stairs():
    w, b, base = WIDTH/2, HALF_BASE, APRON
    for i,name in enumerate(HOUSES):
        def piece(group,label,material):
            return Part(group, name+" · "+label, material, i*tau/5,name)
        # The public face is solid. The two side piers flank the stair void.
        p = piece("bases","pier and arch","plinth")
        head = base+3.20
        p.box(-b,-w, FRONT, REAR, base,head)
        p.box(w,b, FRONT, REAR, base,head)
        p.box(-w,w, FRONT, FRONT+.18, base,head)
        p.box(-w,w, FRONT+.18,REAR-.20,base+2.35,head)
        # Low round-headed entrance cut in the rear. Arch soffit and cheeks.
        coords = [(w*sin(t), base+1.50+w*cos(t)) for t in np.linspace(-pi/2,pi/2,25)]
        for (x,h),(u,k) in zip(coords,coords[1:]):
            p.face((x,REAR,h),(x,REAR,head),(u,REAR,head),(u,REAR,k))
            p.face((u,REAR-.2,k),(u,REAR-.2,head),(x,REAR-.2,head),(x,REAR-.2,h))
            p.face((x,REAR,h),(u,REAR,k),(u,REAR-.20,k),(x,REAR-.20,h))
            p.face((x,REAR,head),(x,REAR-.20,head),(u,REAR-.20,head),(u,REAR,head))
        foot = piece("bases","abacus","edge")
        foot.box(-b-.04,b+.04,FRONT-.03,REAR+.03,head,head+.18)
        shaft=piece("shafts","pillar","shaft")
        shaft.lathe([(0,head+.18),(1.76,head+.18),(1.76,head+.38),(1.60,head+.54),
                     (SHAFT,head+.68),(SHAFT,CROWN-1.32),(1.76,CROWN-.54),
                     (1.76,CROWN-.30),(1.84,CROWN-.30),(1.84,CROWN),(0,CROWN)],
                    (0,PIER),np.linspace(0,tau,81))
        # Descent is radial. The top of the passage is below the public treads
        # by the time it emerges from beneath the front of the base.
        tread = piece("stairs","private descent","edge")
        tunnel = piece("passages","vault and cheeks","riser")
        for n in range(PRIVATE):
            y,h = REAR-n*RUN, base-n*DROP
            yy,hh = y-RUN,h-DROP
            tread.face((-w,y,h),(w,y,h),(w,y,hh),(-w,y,hh))
            tread.face((-w,yy,hh),(w,yy,hh),(w,y,hh),(-w,y,hh))
            cap, end = h+2.25, hh+2.25
            tunnel.face((-w,yy,end),(-w,y,cap),(w,y,cap),(w,yy,end))
            for x in (-w,w):
                top1,top2 = min(cap,base),min(end,base)
                if cap>base>end:
                    mid = y-RUN*(cap-base)/DROP
                    tunnel.face((x,yy,hh),(x,y,hh),(x,y,base),(x,mid,base),(x,yy,end))
                else:
                    tunnel.face((x,yy,hh),(x,y,hh),(x,y,top1),(x,yy,top2))
        # Only the departure is modelled. Cut here on the line to the round room.
        y,h = REAR-PRIVATE*RUN,base-PRIVATE*DROP
        piece("passages","section stop","void").face((-w,y,h),(w,y,h),(w,y,h+2.25),(-w,y,h+2.25))
    Part("ring","Single stone crown","dark").annulus(INNER,OUTER,CROWN,CROWN+1.24)

def envelope():
    wallpart = Part("shell","Continuous taper · inner wall","wall")
    wallpart.band(THROAT,TOP,WALL,APRON)
    wallpart.band(0,TOP,THROAT,TOP)
    for i,(level,r) in enumerate(LEVELS,1):
        floorpart = Part("galleries",f"Gallery {i} · continuous deck","gallery")
        floorpart.lathe([(wall(level),level),(r,level),(r,level-.38),
                         (r+.20,level-.53),(wall(level-.53),level-.53)])
        rail = Part("galleries",f"Gallery {i} · parapet","plinth")
        rail.annulus(r,r+.13,level,level+.90)
        rail.annulus(r-.045,r+.17,level+.90,level+1.00)
    # Closed double gates set against the southern wall. No additional doorway
    # or reconstruction of the Genesis relief.
    for j in (-1,1):
        a = np.linspace(pi+j*.002,pi+j*.105,13)
        z = APRON + 4.15
        Part("gates","South gate · "+("east" if j<0 else "west"),"door").band(
            wall(z)-.040,z,WALL-.040,APRON,sorted(a))

def pendulum():
    Part("wire","Thread · fixing to rim","wire").lathe(
        [(.018,AXLE+DISK),(.018,PIVOT)],path=np.linspace(0,tau,13))
    Part("wire","Upper fixing","dark").lathe([(0,PIVOT),(.29,PIVOT),(.29,TOP),(0,TOP)],
        path=np.linspace(0,tau,33))
    # Freeze the crossing at bottom dead centre. The disk is parallel to x,z.
    def disc(label,material,profile):
        part = Part("disk",label,material)
        part.lathe(profile,path=np.linspace(0,tau,97))
        part.tri = [[(x,-z,AXLE+y) for x,y,z in t] for t in part.tri]
    disc("Pendulum · black rim","rim",
         [(0,-.126),(DISK-.03,-.126),(DISK,-.097),(DISK,.097),(DISK-.03,.126),(0,.126)])
    for s,label in ((-1,"Beast · north"),(1,"God · south")):
        profile = [(0,s*.126),(.91,s*.126),(.91,s*.148),(.85,s*.177),(0,s*.177)]
        disc(label,"face",profile[::s])

def mesh(part):
    # Flat triangle normals. Keep deliberate arrises, including every riser.
    xyz = np.array(part.tri, dtype=np.float32)
    cross = np.cross(xyz[:,1]-xyz[:,0],xyz[:,2]-xyz[:,0])
    size = np.linalg.norm(cross,axis=1)
    ok = size>1e-7
    normals = np.round(cross[ok]/size[ok,None],6)
    return xyz[ok], normals

def check(built):
    """Cast finite segments against the very triangles destined for glTF."""
    triangles = np.concatenate([p for p,_ in built]).astype(float)
    ids = np.repeat(np.arange(len(parts)),[len(t) for t,_ in built])
    a,b,c = triangles.transpose(1,0,2)
    e,f = b-a,c-a
    def first(origin,to,subset=slice(None)):
        start,left,right = a[subset],e[subset],f[subset]
        vec = np.array(to)-origin
        h = np.cross(vec,right)
        det = np.einsum("ij,ij->i",left,h)
        inv = np.divide(1,det,out=np.zeros_like(det),where=abs(det)>1e-10)
        s = np.asarray(origin)-start
        u = inv*np.einsum("ij,ij->i",s,h)
        q = np.cross(s,left)
        v = inv*np.einsum("ij,j->i",q,vec)
        d = inv*np.einsum("ij,ij->i",q,right)
        valid = (u>=-1e-7)&(v>=-1e-7)&(u+v<=1.0000001)&(d>1e-6)&(d<.999999)
        if not valid.any():
            return None
        idx = np.argmin(np.where(valid,d,np.inf))
        return parts[ids[subset][idx]].name

    def eye(arc):
        return at(arc/RAIL,RAIL,EYE)
    sample = [TARGET]+[(x,KNEES+y,TARGET[2]) for x,y,_ in [at(i*tau/16,.244,0.) for i in range(16)]]
    blocked = [first(eye(0),s) for s in sample]
    assert set(blocked)=={"Light · pillar"}, blocked
    walk = 3.9
    after = [first(eye(walk),s) for s in sample]
    assert not any(after), after
    # Prove access: an observer's vertical clearance from each tread centre
    # is unobstructed and eye level passes from the threshold to the cut.
    extent = triangles.min(axis=1),triangles.max(axis=1)
    for i,office in enumerate(HOUSES):
        def local(x,r,z):
            return space(i*tau/5,x,r,z)
        entry = local(0,REAR+.5,APRON+1.58)
        end = local(0,REAR-(PRIVATE-.5)*RUN,APRON-PRIVATE*DROP+1.58)
        assert not first(entry,end), (office, first(entry,end))
        for n in range(PRIVATE):
            point = local(0,REAR-(n+.5)*RUN,APRON-(n+1)*DROP+.002)
            # Vectorised vertical checks below restrict the search to the
            # footprint of each flight, rather than an imagined section.
            x,y,z = point
            mins,maxs = extent
            mask = (mins[:,0]<=x)&(maxs[:,0]>=x)&(mins[:,1]<=y)&(maxs[:,1]>=y)
            assert not first(point,(x,y,z+2.0),mask), (office,n)
    assert PIER-1.84>=INNER and PIER+1.84<=OUTER
    assert INNER>FORBIDDEN+1 and wall(CROWN+1.24)>OUTER
    assert 0 < AXLE-DISK and LIMIT+DISK<FORBIDDEN
    assert (PIVOT-CROWN)*LIMIT/sqrt(LENGTH**2-LIMIT**2)<INNER
    assert PIVOT<TOP and N%5==0 and FRONT==PIER-(REAR-PIER)
    # Lateral sightline to Shield, from a kneeling eye at Light.
    assert not first((0.,KNEES,1.15),at(2*tau/5,KNEES,1.15))
    return dict(samples=len(sample), obstructedBy=blocked[0], walk=walk,
                before=gl(eye(0)), after=gl(eye(walk)), target=gl(TARGET),
                clearSamples=len(after), stairs=5, treadsChecked=5*PRIVATE,
                clearance=round(AXLE-DISK,3), crossing=LENGTH, swing=LIMIT,
                crownBore=INNER*2, freeRadius=FORBIDDEN,
                pillarRadius=PIER, triangles=len(triangles), pieces=len(parts))

def capacity():
    """One possible geometric packing; no code or safety certification."""
    # 0.60 x 1.05 m except standing on the steps; leave five radial
    # approach lanes centred on the offices and another at the southern gates.
    rows=[]
    tiers = [((i+1)*RISE,FOOT+(i+.5)*GOING,FOOT+(i+.5)*GOING) for i in range(PUBLIC)]
    for z,start,stop in [(0,FORBIDDEN+.7,FOOT-.7),*tiers,(APRON,REAR+.65,wall(APRON+2)-.60)]+[
            (z,r+.80,wall(z+2)-.55) for z,r in LEVELS]:
        for radius in np.arange(start,stop+.0001,1.05):
            n=floor(tau/(2*atan(.30/(radius-.525))))
            for j in range(n):
                theta=j*tau/n
                if any(abs((theta-d+pi)%tau-pi)*radius < 1.65
                       for d in [pi]+[i*tau/5 for i in range(5)]):
                    continue
                rows.append(gl(at(theta,radius,z)))
    assert len(rows)>=5000, len(rows)
    # Distribute the omissions across rows rather than vacating one gallery.
    return [rows[j*len(rows)//5000] for j in range(5000)]

def views(report):
    def view(key,name,eye,target,tip,hide=(),fov=56,span=None):
        return dict(key=key,label=name,eye=gl(eye),target=gl(target),tip=tip,
                    hide=hide,fov=fov,span=span)
    return [
        view("model","Assembly", (12,-70,61), (0,0,8),
             "One crown bears on five capitals. Drag to orbit the assembly.",["shell","gates"],span=70),
        view("plan","Plan", (0,0,89),(0,0,0),
             "North at the top. All five bases share a radius. The outer floor is level.",
             ["shell","wire","ring","shafts","passages","stairs"],span=76),
        view("hall","Upper gallery",(0,-LEVELS[1][1]-.28,EYE),(0,0,10.8),
             "Across the Hall from the south rail. Look between Faith and Shield towards Light.",fov=80),
        view("north","Northern rail",tuple(np.array(report["before"])[[0,2,1]]*[1,-1,1]),TARGET,
             "The pillar of Light hides the stone. Select “A little left” to walk along the rail.",fov=37),
        view("left","A little left",tuple(np.array(report["after"])[[0,2,1]]*[1,-1,1]),TARGET,
             f"Same stone, {report['walk']:.1f} m east along the rail. The brass survey dot marks his place.",fov=37),
        view("rear","Behind Light",(.15,23.65,APRON+1.68),(0,20.0,APRON-.20),
             "From the outer pavement, the low arch leads back under Light, towards the centre.",fov=98),
        view("cut","Light · section",(40,9,10),(0,16,1),
             "Long section facing west. The public treads rise right; the private flight descends left.",
             ["shell","wire","gates"],span=17),
        view("disk","Pendulum",(3,6,.20),(0,0,1.23),
             "The disk is at mid-crossing, edge travelling east–west. Its rim clears the floor.",fov=34),
        view("up","The crown",(0,10,1.2),(0,0,CROWN),
             "Looking up from the lower ranks. The wire passes through the open crown.",fov=99),
        view("height","Full height",(95,0,60),(0,0,60),
             "The upper fixing is 125 m above the disk centre. The throat is shown without lamp smoke.",
             [],span=170)
    ]

def make_glb(built, report):
    doc=dict(asset=dict(version="2.0",generator="Homo Noxius / Hall of Ceremony / 01"),
             scene=0,scenes=[dict(name="Ascension · structural study",nodes=[])],
             nodes=[],meshes=[],buffers=[],bufferViews=[],accessors=[],materials=[],cameras=[])
    data=bytearray()
    for key,colour in MATS.items():
        rgb=[(v/255)**2.2 for v in bytes.fromhex(colour)]
        doc["materials"].append(dict(name=key,doubleSided=key!="wall",
            pbrMetallicRoughness=dict(baseColorFactor=rgb+[1.],metallicFactor=0.,roughnessFactor=.84)))
    def add(key,item):
        idx=len(doc[key])
        doc[key].append(item)
        return idx
    def accessor(array):
        array=np.ascontiguousarray(array)
        isvec=array.ndim==2
        block=add("bufferViews",dict(buffer=0,byteOffset=len(data),byteLength=array.nbytes,
                                     target=34962 if isvec else 34963))
        data.extend(array.tobytes())
        meta=dict(bufferView=block,componentType=5126 if isvec else 5125,
                  count=len(array),type="VEC3" if isvec else "SCALAR")
        if isvec:
            meta.update(min=array.min(axis=0).tolist(),max=array.max(axis=0).tolist())
        return add("accessors",meta)
    def node(item):
        doc["scenes"][0]["nodes"].append(add("nodes",item))
    for p,(xyz,normals) in zip(parts,built):
        raw=np.column_stack([xyz.reshape(-1,3),np.repeat(normals,3,axis=0)])
        fields,indices=np.unique(raw[:,[0,2,1,3,5,4]],axis=0,return_inverse=True)
        fields[:,[2,5]]*=-1
        prim=dict(attributes=dict(POSITION=accessor(fields[:,:3]),NORMAL=accessor(fields[:,3:])),
                  indices=accessor(indices.flatten().astype("<u4")),material=list(MATS).index(p.material))
        mesh_id=add("meshes",dict(name=p.name,primitives=[prim]))
        node(dict(name=p.name,mesh=mesh_id,extras=dict(group=p.group,office=p.office)))
    for v in report["views"]:
        eye,target = np.array(v["eye"]),np.array(v["target"])
        z = eye-target
        z/=np.linalg.norm(z)
        x = np.cross([0.,1.,0.],z) if abs(z[1])<.99999 else np.array([1.,0.,0.])
        x/=np.linalg.norm(x)
        matrix = np.identity(4)
        matrix[:3,:]=np.column_stack([x,np.cross(z,x),z,eye])
        if v["span"]:
            cam=dict(type="orthographic",orthographic=dict(ymag=v["span"]/2,
                       xmag=v["span"]*.75,znear=.025,zfar=400.))
        else:
            cam=dict(type="perspective",perspective=dict(yfov=v["fov"]*pi/180,znear=.025,zfar=400.))
        cam["name"]=v["label"]
        node(dict(name=v["label"],camera=add("cameras",cam),matrix=matrix.T.flatten().tolist(),
                  extras=dict(hide=v["hide"],section=v["key"]=="cut")))
    doc["buffers"]=[dict(byteLength=len(data))]
    desc=json.dumps(doc,separators=(",",":")).encode()
    desc+=b" "*(-len(desc)%4)
    return (struct.pack("<4sIII4s",b"glTF",2,28+len(desc)+len(data),len(desc),b"JSON")
            +desc+struct.pack("<I4s",len(data),b"BIN\0")+data)

if __name__=="__main__":
    floor_and_tiers()
    piers_and_stairs()
    envelope()
    pendulum()
    built = [mesh(p) for p in parts]
    report=check(built)
    print(report)
    seats=capacity()
    report.update(places=len(seats),byLevel=dict(Counter(row[1] for row in seats)),
                  houses=HOUSES, views=views(report))
    model=make_glb(built,report)
    page=(HERE/"viewer.html").read_text(encoding="utf-8")
    page=page.replace("__DATA__",base64.b64encode(model).decode()).replace("__HALL__",json.dumps(
        {**report,"placesXYZ":np.round(seats,4).tolist()},separators=(",",":")))
    OUT.mkdir(parents=True,exist_ok=True)
    (OUT/(NAME+".glb")).write_bytes(model)
    (OUT/(NAME+".html")).write_text(page,encoding="utf-8")
    (OUT/"inspection.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print(OUT,report["byLevel"], len(model))
