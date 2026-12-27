"""Run with python check_r25.py <R25 directory>. Requires numpy, trimesh, Pillow."""
import csv,sys
from pathlib import Path
from collections import Counter
from PIL import Image
import trimesh
import numpy as np

def require(test,label):
    if not test:
        raise ValueError(label)

def rows(p):
    with p.open(encoding="utf-8-sig") as f:
        return list(csv.reader(f))[1:]

def main(root):
    ref=Path(__file__).resolve().parents[1]/"references"/"M62-R25"
    spec=rows(root/"Spec.csv")
    require(sorted(spec)==sorted(rows(ref/"Spec.csv")), "R25 seat parameters differ")
    require(sorted(rows(root/"BOM.csv"))==sorted(rows(ref/"BOM.csv")), "R25 BOM differs")
    counts=Counter((r[0],r[3],r[4]) for r in spec)
    require(counts==Counter({tuple(r[:3]):int(r[5]) for r in rows(root/"BOM.csv")}),"BOM quantity")
    palette=set("f5c568 a1592b ed6728 802036 ffdbca d58b74 ffeaf1 d887a3 aebce9 21172c".split())
    colors=Image.open(root/"Flat.png").convert("RGBA").getcolors(1024)
    require(colors and {bytes(c[:3]).hex() for n,c in colors if c[3]}==palette,"flat palette")
    import hashlib
    image=Image.open(root/"Flat.png").convert("RGBA")
    require(image.size==(1550,2100),"canvas")
    regions={'eye': (751, 570, 1150, 871), 'chin': (726, 874, 1105, 1053), 'collar': (687, 1010, 965, 1185)}
    expected={'eye': 'cec72886bfc35b6789912d90b8afb507c69477ee0befdd59fd51b0afd0d50078', 'chin': '06fdcc4ec70732e39cb1eed645cb28820aba2b0eb189163e280f6a90cdb9c58c', 'collar': 'bcba6569ad39feaa15fdef05cd401defb64464e40057448ea82e060cb3b62eca'}
    for label,box in regions.items():
        require(hashlib.sha256(image.crop(box).tobytes()).hexdigest()==expected[label],label+" changed; review required")
    require((root/"Lashes.svg").read_bytes()==(ref/"Lashes.svg").read_bytes(),"lash paths")
    for w,h in [(43,60.448),(55,77.317)]:
        m=trimesh.load_mesh(root/f"Badge{w}.stl")
        require(m.is_volume and m.is_watertight and m.body_count==1,"mesh topology")
        require(np.allclose(m.extents,[w,h,.48],atol=.001,rtol=0),"bounds")
        # Intersect vertical rays with projected triangles at the centre and inner wall.
        for row in spec:
            if int(row[0])!=w: continue
            x,y=m.bounds[0,:2]+np.array(row[9:11],float)
            radius=float(row[7])/2-.01
            tri=m.triangles
            tri=tri[((tri[:,:,:2].min(1)<=[x+radius,y+radius]) &
                     (tri[:,:,:2].max(1)>=[x-radius,y-radius])).all(1)]
            a,b,c=tri.transpose(1,0,2)
            u,v=b-a,c-a
            det=u[:,0]*v[:,1]-u[:,1]*v[:,0]
            det[np.abs(det)<1e-12]=np.nan
            for i in range(-1,96):
                t=i*np.pi/48
                r=radius if i>=0 else 0
                dx,dy=x+r*np.cos(t)-a[:,0],y+r*np.sin(t)-a[:,1]
                s=(dx*v[:,1]-dy*v[:,0])/det
                q=(dy*u[:,0]-dx*u[:,1])/det
                z=(a[:,2]+s*u[:,2]+q*v[:,2])[(s>=-1e-7)&(q>=-1e-7)&(s+q<=1.0000001)]
                require(len(z) and abs(z.max()-.18)<.001,f"{w} seat {row[1]} point {i}")
        print(w,"mm OK",m.extents)
if __name__=="__main__":
    main(Path(sys.argv[1]))
