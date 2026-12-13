import bpy, math
def add_mat(name, col, emit=0.0, metal=0.8, rough=0.2):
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
m_frame = add_mat('VisorFrame', (0.14, 0.18, 0.26), emit=0.0, metal=0.92, rough=0.22)
m_lens = add_mat('HoloLens', (0.28, 0.96, 0.80), emit=2.6, metal=0.1, rough=0.08)
for i in range(7):
    a = -0.85 + (i / 6.0) * 1.70
    bpy.ops.mesh.primitive_cube_add(size=0.22, location=(math.sin(a)*0.55, math.cos(a)*0.34, 0.0))
    o = bpy.context.active_object
    o.scale = (0.85, 0.22, 0.62)
    o.rotation_euler = (0, 0, -a)
    o.data.materials.append(m_lens)
for sx in (-0.52, 0.52):
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.08, depth=0.38, location=(sx, 0.05, 0.0))
    o = bpy.context.active_object
    o.rotation_euler = (math.pi * 0.5, 0, 0)
    o.data.materials.append(m_frame)