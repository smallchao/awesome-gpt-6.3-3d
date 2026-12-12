"""
GPT-6.3 Astra — Blender 4.x Procedural Japanese Glass-and-Timber Pavilion (bpy)
Run inside Blender:
    blender --background --python examples/blender_procedural_pavilion.py
Or open in Blender's Scripting workspace and click Run Script.
"""

import math
import bpy


def clear_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)


def make_material(name, base_color, roughness=0.4, metallic=0.0, transmission=0.0):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*base_color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    if "Transmission Weight" in bsdf.inputs:
        bsdf.inputs["Transmission Weight"].default_value = transmission
    return mat


def build_pavilion():
    clear_scene()

    mat_concrete = make_material("BrutalistConcrete", (0.28, 0.29, 0.31), roughness=0.78)
    mat_cedar = make_material("CedarTimber", (0.42, 0.24, 0.13), roughness=0.52)
    mat_glass = make_material("ArchitecturalGlass", (0.85, 0.94, 0.98), roughness=0.05, transmission=0.92)
    mat_water = make_material("KoiPondWater", (0.04, 0.12, 0.15), roughness=0.04, transmission=0.65)

    # Reflecting pond base
    bpy.ops.mesh.primitive_plane_add(size=24.0, location=(0, 0, -0.05))
    bpy.context.active_object.data.materials.append(mat_water)

    # Floating concrete deck
    bpy.ops.mesh.primitive_cube_add(size=1.0, scale=(8.0, 6.0, 0.35), location=(0, 0, 0.175))
    bpy.context.active_object.data.materials.append(mat_concrete)

    # Timber perimeter columns
    for x in (-3.6, -1.2, 1.2, 3.6):
        for y in (-2.6, 2.6):
            bpy.ops.mesh.primitive_cube_add(size=1.0, scale=(0.22, 0.22, 3.2), location=(x, y, 1.95))
            bpy.context.active_object.data.materials.append(mat_cedar)

    # Recessed glass curtain walls
    for y in (-2.4, 2.4):
        bpy.ops.mesh.primitive_cube_add(size=1.0, scale=(7.0, 0.06, 3.0), location=(0, y, 1.85))
        bpy.context.active_object.data.materials.append(mat_glass)

    # Cantilevered cantilevered concrete roof slab + timber eaves
    bpy.ops.mesh.primitive_cube_add(size=1.0, scale=(10.2, 8.2, 0.32), location=(0, 0, 3.72))
    bpy.context.active_object.data.materials.append(mat_concrete)

    for i in range(-8, 9):
        bpy.ops.mesh.primitive_cube_add(size=1.0, scale=(0.1, 7.6, 0.14), location=(i * 0.55, 0, 3.48))
        bpy.context.active_object.data.materials.append(mat_cedar)

    # Golden-hour sun + camera
    bpy.ops.object.light_add(type="SUN", location=(10, -10, 8), rotation=(math.radians(68), 0, math.radians(38)))
    bpy.context.active_object.data.energy = 4.5

    bpy.ops.object.camera_add(location=(11.5, -10.5, 4.2), rotation=(math.radians(78), 0, math.radians(48)))
    bpy.context.scene.camera = bpy.context.active_object
    bpy.context.scene.render.engine = "CYCLES"
    print("GPT-6.3 Astra procedural pavilion generated successfully.")


if __name__ == "__main__":
    build_pavilion()
