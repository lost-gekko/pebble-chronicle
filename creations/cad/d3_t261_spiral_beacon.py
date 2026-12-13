import FreeCAD, Part, math
V = FreeCAD.Vector
s = 0.880
shape = Part.makeCylinder(0.74*s, 0.24*s, V(0.0, 0.0, 0.0))
core = Part.makeCylinder(0.24*s, 2.40*s, V(0.0, 0.0, 0.24*s))
shape = shape.fuse(core)
steps = 12
for i in range(steps):
    z = 0.30*s + i * 0.17*s
    w = (0.72 - i * 0.028) * s
    fin = Part.makeBox(w, 0.18*s, 0.10*s, V(-0.10*s, -0.09*s, z))
    fin.rotate(V(0, 0, z), V(0, 0, 1), i * 32.0)
    shape = shape.fuse(fin)
halo = Part.makeTorus(0.46*s, 0.07*s, V(0.0, 0.0, 2.55*s))
orb = Part.makeSphere(0.18*s, V(0.0, 0.0, 2.55*s))
result_shape = shape.fuse(halo).fuse(orb)