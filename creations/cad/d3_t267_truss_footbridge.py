import FreeCAD, Part
V = FreeCAD.Vector
s = 0.950
deck = Part.makeBox(2.8*s, 0.95*s, 0.14*s, V(-1.4*s, -0.475*s, 0.34*s))
p1 = Part.makeBox(0.36*s, 0.95*s, 0.36*s, V(-1.4*s, -0.475*s, 0.0))
p2 = Part.makeBox(0.36*s, 0.95*s, 0.36*s, V(1.04*s, -0.475*s, 0.0))
shape = deck.fuse(p1).fuse(p2)
for side in (-0.42*s, 0.42*s):
    rail = Part.makeBox(2.8*s, 0.08*s, 0.09*s, V(-1.4*s, side - 0.04*s, 0.96*s))
    shape = shape.fuse(rail)
    for i in range(6):
        x = -1.25*s + i * 0.50*s
        post = Part.makeBox(0.08*s, 0.08*s, 0.54*s, V(x - 0.04*s, side - 0.04*s, 0.44*s))
        shape = shape.fuse(post)
result_shape = shape