import math
import bpy

figure = bpy.data.collections.new("Stick Figure")
bpy.context.scene.collection.children.link(figure)

orange = bpy.data.materials.new("Stick Figure Orange")
orange.diffuse_color = (1.0, 0.25, 0.02, 1.0)


def draw_line(name, points, closed=False):
    curve = bpy.data.curves.new(name, type="CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.055
    curve.bevel_resolution = 4
    curve.use_fill_caps = True
    curve.materials.append(orange)

    spline = curve.splines.new("POLY")
    # A new spline already has one point.
    spline.points.add(len(points) - 1)
    for point, (x, z) in zip(spline.points, points):
        point.co = (x, 0.0, z, 1.0)
        point.radius = 1.0
    spline.use_cyclic_u = closed

    obj = bpy.data.objects.new(name, curve)
    figure.objects.link(obj)


hips = (0.0, 1.25)
shoulders = (0.12, 2.10)
neck = (0.16, 2.32)

draw_line("Torso", [hips, shoulders, neck])
draw_line("Left Arm", [shoulders, (-0.30, 1.78), (-0.45, 1.45)])
draw_line("Right Arm", [shoulders, (0.56, 1.90), (0.78, 2.20)])
draw_line("Left Leg", [hips, (-0.33, 0.70), (-0.52, 0.12)])
draw_line("Right Leg", [hips, (0.33, 0.74), (0.54, 0.12)])

head_x, head_z = (0.16, 2.64)
head_radius = 0.32
head_points = []
for step in range(48):
    angle = math.tau * step / 48
    head_points.append((
        head_x + head_radius * math.cos(angle),
        head_z + head_radius * math.sin(angle),
    ))
draw_line("Head", head_points, closed=True)