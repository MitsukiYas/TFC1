import numpy as np
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
def render(ax, shape, color=(0.75,0.75,0.78), tol=0.05, light=(0.4,-0.6,0.7), alpha=1.0, edge=None):
    v,t = shape.tessellate(tol, 0.2)
    V=np.array([[p.x,p.y,p.z] for p in v]); T=np.array(t)
    tri=V[T]; n=np.cross(tri[:,1]-tri[:,0], tri[:,2]-tri[:,0]); nn=np.linalg.norm(n,axis=1); nn[nn==0]=1; n/= nn[:,None]
    L=np.array(light)/np.linalg.norm(light); sh=0.35+0.65*np.abs(n@L)
    cols=np.clip(np.array(color)[None,:]*sh[:,None],0,1)
    pc=Poly3DCollection(tri, facecolors=cols, edgecolors=edge if edge else cols, linewidths=0.05, alpha=alpha)
    ax.add_collection3d(pc); return V
def frame(ax, V, pad=2):
    mn=V.min(0)-pad; mx=V.max(0)+pad; c=(mn+mx)/2; r=(mx-mn).max()/2
    ax.set_xlim(c[0]-r,c[0]+r); ax.set_ylim(c[1]-r,c[1]+r); ax.set_zlim(c[2]-r,c[2]+r); ax.set_box_aspect((1,1,1)); ax.axis("off")
