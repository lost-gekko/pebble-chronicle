import bpy, math
def add_mat(name, col, emit=0.0, metal=0.85, rough=0.2):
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
m_shell = add_mat('DroneAlloy', (0.18, 0.24, 0.32), metal=0.9, rough=0.22)
m_core = add_mat('EmeraldEye', (0.40, 0.92, 0.64), emit=3.0, metal=0.1, rough=0.1)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.26, location=(0, 0, 0))
bpy.context.active_object.data.materials.append(m_core)
for rot in ((0.4, 0.2, 0), (-0.4, 1.2, 0.5)):
    bpy.ops.mesh.primitive_torus_add(major_radius=0.48, minor_radius=0.045, location=(0, 0, 0))
    o = bpy.context.active_object
    o.rotation_euler = rot
    o.data.materials.append(m_shell)