import sys, pickle
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TDocStd import TDocStd_Document
from OCP.TCollection import TCollection_ExtendedString
from OCP.XCAFDoc import XCAFDoc_DocumentTool
from OCP.TDF import TDF_LabelSequence, TDF_Label
from OCP.TDataStd import TDataStd_Name
from OCP.TopLoc import TopLoc_Location
from OCP.BRepBndLib import BRepBndLib
from OCP.Bnd import Bnd_Box
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
from OCP.BRepTools import BRepTools
F=sys.argv[1]
doc=TDocStd_Document(TCollection_ExtendedString("doc"))
r=STEPCAFControl_Reader(); r.SetNameMode(True); r.ReadFile(F); r.Transfer(doc)
st=XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
def name(l):
    a=TDataStd_Name()
    return a.Get().ToExtString() if l.FindAttribute(TDataStd_Name.GetID_s(),a) else "?"
out=[]
def walk(l,loc,depth):
    nm=name(l)
    if st.IsReference_s(l):
        ref=TDF_Label(); st.GetReferredShape_s(l,ref)
        loc=loc.Multiplied(st.GetLocation_s(l)); walk2(ref,loc,depth,nm); return
    walk2(l,loc,depth,nm)
def walk2(l,loc,depth,nm):
    if st.IsAssembly_s(l):
        print("  "*depth+"[A] "+nm)
        ch=TDF_LabelSequence(); st.GetComponents_s(l,ch)
        for i in range(1,ch.Length()+1): walk(ch.Value(i),loc,depth+1)
    else:
        s=st.GetShape_s(l).Moved(loc)
        b=Bnd_Box(); BRepBndLib.Add_s(s,b,False); x0,y0,z0,x1,y1,z1=b.Get()
        g=GProp_GProps(); BRepGProp.VolumeProperties_s(s,g)
        print("  "*depth+f"{nm}: bbox {x1-x0:.2f} x {y1-y0:.2f} x {z1-z0:.2f}  at ({x0:.1f},{y0:.1f},{z0:.1f})  V={g.Mass():.0f} mm3")
        out.append((nm,s))
fr=TDF_LabelSequence(); st.GetFreeShapes(fr)
for i in range(1,fr.Length()+1): walk(fr.Value(i),TopLoc_Location(),0)
for nm,s in out:
    safe=nm.replace(' ','_').replace(':','_').replace('/','_')
    BRepTools.Write_s(s,f"{safe}.brep")
