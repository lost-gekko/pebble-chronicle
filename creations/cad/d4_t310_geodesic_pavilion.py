import FreeCAD, Part, math
V = FreeCAD.Vector
s = 1.160
shape = Part.makeCylinder(1.25*s, 0.18*s, V(0.0, 0.0, 0.0))
for i in range(6):
    ang = (2.0 * math.pi * i) / 6.0
    px = math.cos(ang) * 0.96 * s
    py = math.sin(ang) * 0.96 * s
    col = Part.makeCylinder(0.11*s, 1.48*s, V(px, py, 0.18*s))
    shape = shape.fuse(col)
ring = Part.makeTorus(0.96*s, 0.12*s, V(0.0, 0.0, 1.66*s))
dome_out = Part.makeSphere(1.06*s, V(0.0, 0.0, 1.66*s))
dome_in = Part.makeSphere(0.90*s, V(0.0, 0.0, 1.66*s))
clip_bot = Part.makeBox(3.0*s, 3.0*s, 2.0*s, V(-1.5*s, -1.5*s, -0.34*s))
oculus = Part.makeCylinder(0.28*s, 1.5*s, V(0.0, 0.0, 1.8*s))
dome = dome_out.cut(dome_in).cut(clip_bot).cut(oculus)
result_shape = shape.fuse(ring).fuse(dome)