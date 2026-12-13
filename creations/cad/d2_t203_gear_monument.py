import FreeCAD, Part, math
V = FreeCAD.Vector
s = 1.020
stand = Part.makeBox(1.1*s, 0.42*s, 0.24*s, V(-0.55*s, -0.21*s, 0.0))
wheel = Part.makeCylinder(0.76*s, 0.24*s, V(0.0, -0.12*s, 1.02*s), V(0, 1, 0))
teeth = 12
for i in range(teeth):
    ang = (2.0 * math.pi * i) / teeth
    deg = math.degrees(ang)
    t = Part.makeBox(0.24*s, 0.24*s, 0.18*s, V(0.68*s, -0.12*s, -0.09*s))
    t.rotate(V(0, 0, 0), V(0, 1, 0), deg)
    t.translate(V(0.0, 0.0, 1.02*s))
    wheel = wheel.fuse(t)
axle = Part.makeCylinder(0.24*s, 0.50*s, V(0.0, -0.25*s, 1.02*s), V(0, 1, 0))
wheel = wheel.cut(axle)
stem = Part.makeBox(0.28*s, 0.26*s, 0.34*s, V(-0.14*s, -0.13*s, 0.22*s))
result_shape = stand.fuse(stem).fuse(wheel)