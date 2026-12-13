import bpy, math
def add_mat(name, col, emit=0.0, metal=0.85, rough=0.25):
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
m_body = add_mat('Hull', (0.18, 0.22, 0.30), metal=0.9, rough=0.25)
m_core = add_mat('AmberCore', (1.0, 0.78, 0.36), emit=2.8, metal=0.1, rough=0.12)
bpy.ops.mesh.primitive_cube_add(size=0.46, location=(0, 0, 0.14))
c = bpy.context.active_object
c.scale = (1.1, 1.35, 0.42)
c.data.materials.append(m_body)
for sx in (-0.34, 0.34):
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.14, depth=0.74, location=(sx, -0.04, 0.18))
    t = bpy.context.active_object
    t.rotation_euler = (math.pi * 0.46, 0, 0)
    t.data.materials.append(m_body)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.11, location=(sx, -0.40, 0.16))
    bpy.context.active_object.data.materials.append(m_core)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.14, location=(0, 0.05, 0.30))
bpy.context.active_object.data.materials.append(m_core)