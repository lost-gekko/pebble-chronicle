import bpy, math
def add_mat(name, col, emit=0.0, metal=0.85, rough=0.22):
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
m_gold = add_mat('GoldBand', (0.95, 0.78, 0.36), metal=0.92, rough=0.18)
m_glow = add_mat('VioletNode', (0.78, 0.56, 0.94), emit=2.5, metal=0.1, rough=0.14)
for i in range(3):
    y = -0.35 + i * 0.35
    r = 0.42 - i * 0.07
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=0.055, location=(0, y, 0))
    o = bpy.context.active_object
    o.rotation_euler = (math.pi * 0.5, 0, 0)
    o.data.materials.append(m_gold)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.08, location=(0, y, r))
    bpy.context.active_object.data.materials.append(m_glow)