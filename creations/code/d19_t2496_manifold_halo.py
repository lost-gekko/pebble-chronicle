import bpy, math
def add_mat(name, col, emit=0.0, metal=0.9, rough=0.18):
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
m_gold = add_mat('SovereignGold', (1.0, 0.82, 0.42), emit=1.1, metal=0.92, rough=0.16)
m_cyan = add_mat('ManifoldNode', (0.42, 0.90, 1.0), emit=3.2, metal=0.1, rough=0.10)
bpy.ops.mesh.primitive_torus_add(major_radius=0.58, minor_radius=0.045, location=(0, 0, 0))
bpy.context.active_object.data.materials.append(m_gold)
bpy.ops.mesh.primitive_torus_add(major_radius=0.38, minor_radius=0.032, location=(0, 0, 0.06))
bpy.context.active_object.data.materials.append(m_gold)
for k in range(8):
    a = (k / 8.0) * math.tau
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.075, location=(math.cos(a)*0.58, math.sin(a)*0.58, 0.03))
    bpy.context.active_object.data.materials.append(m_cyan)