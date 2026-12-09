import bpy
import math
import os
from pathlib import Path

# Clear existing objects
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

# Clear existing actions
for action in bpy.data.actions:
    bpy.data.actions.remove(action)

# =====================
# CREATE CHARACTER MESH
# =====================

# Create simple character using primitives
mesh_objects = []

# Torso
bpy.ops.mesh.primitive_cylinder_add(radius=0.25, depth=0.9, location=(0, 0, 1.45))
torso = bpy.context.object
torso.name = "Torso"
mesh_objects.append(torso)

# Head
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.22, location=(0, 0, 2.3))
head = bpy.context.object
head.name = "Head"
mesh_objects.append(head)

# Neck
bpy.ops.mesh.primitive_cylinder_add(radius=0.08, depth=0.2, location=(0, 0, 2.0))
neck = bpy.context.object
neck.name = "Neck"
mesh_objects.append(neck)

# Left Upper Arm
bpy.ops.mesh.primitive_cylinder_add(radius=0.07, depth=0.4, location=(0.4, 0, 1.65))
left_upper_arm = bpy.context.object
left_upper_arm.name = "LeftUpperArm"
mesh_objects.append(left_upper_arm)

# Left Lower Arm
bpy.ops.mesh.primitive_cylinder_add(radius=0.06, depth=0.4, location=(0.4, 0, 1.25))
left_lower_arm = bpy.context.object
left_lower_arm.name = "LeftLowerArm"
mesh_objects.append(left_lower_arm)

# Right Upper Arm
bpy.ops.mesh.primitive_cylinder_add(radius=0.07, depth=0.4, location=(-0.4, 0, 1.65))
right_upper_arm = bpy.context.object
right_upper_arm.name = "RightUpperArm"
mesh_objects.append(right_upper_arm)

# Right Lower Arm
bpy.ops.mesh.primitive_cylinder_add(radius=0.06, depth=0.4, location=(-0.4, 0, 1.25))
right_lower_arm = bpy.context.object
right_lower_arm.name = "RightLowerArm"
mesh_objects.append(right_lower_arm)

# Left Upper Leg
bpy.ops.mesh.primitive_cylinder_add(radius=0.1, depth=0.5, location=(0.15, 0, 0.75))
left_upper_leg = bpy.context.object
left_upper_leg.name = "LeftUpperLeg"
mesh_objects.append(left_upper_leg)

# Left Lower Leg
bpy.ops.mesh.primitive_cylinder_add(radius=0.08, depth=0.42, location=(0.15, 0, 0.29))
left_lower_leg = bpy.context.object
left_lower_leg.name = "LeftLowerLeg"
mesh_objects.append(left_lower_leg)

# Left Foot
bpy.ops.mesh.primitive_cube_add(size=1, location=(0.15, -0.05, 0.04))
left_foot = bpy.context.object
left_foot.scale = (0.08, 0.15, 0.04)
left_foot.name = "LeftFoot"
mesh_objects.append(left_foot)

# Right Upper Leg
bpy.ops.mesh.primitive_cylinder_add(radius=0.1, depth=0.5, location=(-0.15, 0, 0.75))
right_upper_leg = bpy.context.object
right_upper_leg.name = "RightUpperLeg"
mesh_objects.append(right_upper_leg)

# Right Lower Leg
bpy.ops.mesh.primitive_cylinder_add(radius=0.08, depth=0.42, location=(-0.15, 0, 0.29))
right_lower_leg = bpy.context.object
right_lower_leg.name = "RightLowerLeg"
mesh_objects.append(right_lower_leg)

# Right Foot
bpy.ops.mesh.primitive_cube_add(size=1, location=(-0.15, -0.05, 0.04))
right_foot = bpy.context.object
right_foot.scale = (0.08, 0.15, 0.04)
right_foot.name = "RightFoot"
mesh_objects.append(right_foot)

# Apply scale to feet
for obj in [left_foot, right_foot]:
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)

# =====================
# JOIN ALL MESHES
# =====================

# Deselect all
bpy.ops.object.select_all(action='DESELECT')

# Select all mesh objects
for obj in mesh_objects:
    obj.select_set(True)

# Set active object
bpy.context.view_layer.objects.active = mesh_objects[0]

# Join all meshes
bpy.ops.object.join()

# Rename the joined mesh
character_mesh = bpy.context.object
character_mesh.name = "CharacterMesh"

characters_dir = Path(__file__).resolve().parent.parent
output_dir = characters_dir / "built_characters"
output_dir.mkdir(parents=True, exist_ok=True)

bpy.ops.wm.save_as_mainfile(
    filepath=str(output_dir / "stylised_humanoid.blend")
)