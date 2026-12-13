import FreeCAD, Part
V = FreeCAD.Vector
s = 1.020
wall = Part.makeBox(2.2*s, 0.52*s, 2.1*s, V(-1.1*s, -0.26*s, 0.0))
door_rect = Part.makeBox(1.16*s, 0.90*s, 1.15*s, V(-0.58*s, -0.45*s, 0.0))
arch_cyl = Part.makeCylinder(0.58*s, 0.90*s, V(0.0, -0.45*s, 1.15*s), V(0, 1, 0))
portal = wall.cut(door_rect).cut(arch_cyl)
lintel = Part.makeBox(2.45*s, 0.68*s, 0.18*s, V(-1.225*s, -0.34*s, 2.08*s))
result_shape = portal.fuse(lintel)