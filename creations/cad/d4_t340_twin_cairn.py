import FreeCAD, Part
V = FreeCAD.Vector
s = 1.160
s1 = Part.makeCylinder(0.56*s, 0.26*s, V(0.0, 0.0, 0.0))
s2 = Part.makeCylinder(0.44*s, 0.24*s, V(0.03*s, -0.02*s, 0.26*s))
s3 = Part.makeCylinder(0.32*s, 0.22*s, V(-0.02*s, 0.02*s, 0.50*s))
s4 = Part.makeSphere(0.24*s, V(0.0, 0.0, 0.86*s))
result_shape = s1.fuse(s2).fuse(s3).fuse(s4)