import bpy, math
def add_mat(name, col, emit=0.0, metal=0.6, rough=0.28):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get('Principled BSDF')
    if bsdf:
        bsdf.inputs['Base Color'].default_value = (*col, 1.0)
        bsdf.inputs['Metallic'].default_value = metal
        bsdf.inputs['Roughness'].default_value = rough
        if emit > 0 and 'Emission' in bsdf.inputs:
            bsdf.inputs['Emission'].default_value = (*col, 1.0)
            if 'Emission Strength' in bsdf.inputs:
                bsdf.inputs['Emission Strength'].default_value = emit
    return m
m_metal = add_mat('Titanium', (0.20, 0.25, 0.34), emit=0.0, metal=0.88, rough=0.26)
m_gem = add_mat('NeuralCrystal', (0.38, 0.86, 0.96), emit=2.4, metal=0.15, rough=0.14)
bpy.ops.mesh.primitive_torus_add(major_radius=0.52, minor_radius=0.06, location=(0, 0, 0.05))
bpy.context.active_object.data.materials.append(m_metal)
for i, ang in enumerate((-0.55, 0.0, 0.55)):
    h = 0.62 if i == 1 else 0.42
    bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=0.11, radius2=0.01, depth=h, location=(math.sin(ang)*0.34, math.cos(ang)*0.34, 0.14 + h*0.35))
    obj = bpy.context.active_object
    obj.rotation_euler = (-0.25, ang * 0.45, 0)
    obj.data.materials.append(m_gem)