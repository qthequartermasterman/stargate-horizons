"""Unbranded 150 mm digital caliper. Local dimensions in mm, support plane Z=0."""

from math import cos, pi, sin

import bpy


def build(gauge, collection):
    m = bpy.data.materials
    steel = m["V • Machined alloy"].copy()
    steel.name = "X • Ground stainless"
    bs = steel.node_tree.nodes["Principled BSDF"].inputs
    bs["Metallic"].default_value = 0.93
    bs["Base Color"].default_value = (0.58, 0.60, 0.62, 1)
    # Directional grind marks break up the specular reflection on the beam.
    tree = steel.node_tree
    coord = tree.nodes.new("ShaderNodeTexCoord")
    stretch = tree.nodes.new("ShaderNodeVectorMath")
    stretch.operation = "MULTIPLY"
    stretch.inputs[1].default_value = (36, 5500, 1250)
    tree.links.new(coord.outputs["Object"], stretch.inputs[0])
    noise = tree.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 1
    tree.links.new(stretch.outputs[0], noise.inputs[0])
    rough = tree.nodes.new("ShaderNodeMapRange")
    rough.inputs[3].default_value = 0.19
    rough.inputs[4].default_value = 0.55
    tree.links.new(noise.outputs[0], rough.inputs[0])
    tree.links.new(rough.outputs[0], bs["Roughness"])
    black = m["V • Black oxide"]
    body = m["V • Moulded ABS"]
    white = m["V • Silkscreen"]

    def plain(name, rgb, rough=0.45):
        mat = bpy.data.materials.new(name)
        node = mat.node_tree.nodes["Principled BSDF"]
        node.inputs[0].default_value = (*rgb, 1)
        node.inputs["Roughness"].default_value = rough
        return mat

    lcd = plain("X • LCD polarizer", (0.325, 0.381, 0.308), 0.24)
    dark = plain("X • LCD ink", (0.004, 0.009, 0.008))
    red = plain("X • Reset", (0.46, 0.024, 0.009))

    def part(name, parent, xyz, data=None, mat=None):
        o = bpy.data.objects.new(name, data)
        collection.objects.link(o)
        o.parent = parent
        o.location = tuple(v * 0.001 for v in xyz)
        if mat:
            data.materials.append(mat)
        if data is None:
            o.empty_display_size = 0.009
        return o

    frame = part("Fixed beam", gauge, (-112, 0, 0))
    slide = part("Measuring slide", frame, (0, 0, 0))
    gauge["opening_mm"] = 30.18
    gauge.id_properties_ui("opening_mm").update(
        min=0.0,
        max=150.0,
        precision=2,
        description="Jaw opening, depth rod and LCD in millimetres",
    )

    def drive(o, key, index, expr):
        d = o.driver_add(key, index).driver
        v = d.variables.new()
        v.name = "gap"
        v.type = "SINGLE_PROP"
        v.targets[0].id = gauge
        v.targets[0].data_path = '["opening_mm"]'
        d.expression = expr

    drive(slide, "location", 0, "min(150,max(0,gap))*.001")

    def prism(parent, name, poly, z, h, mat, r=0.12, center=(0, 0)):
        n = len(poly)
        vertices = [
            (x * 0.001, y * 0.001, d * 0.001) for d in (-h / 2, h / 2) for x, y in poly
        ]
        faces = [tuple(reversed(range(n))), tuple(range(n, n * 2))] + [
            (i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)
        ]
        data = bpy.data.meshes.new(name)
        data.from_pydata(vertices, [], faces)
        o = part(name, parent, (*center, z), data, mat)
        if r:
            mod = o.modifiers.new("Ground edge", "BEVEL")
            mod.width = 0.001 * r
            mod.segments = 3
            mod.harden_normals = True
        return o

    def rect(parent, name, x, y, z, w, l, h, mat, r=0.12):
        return prism(
            parent,
            name,
            [(w * a / 2, l * b / 2) for a, b in [(-1, -1), (1, -1), (1, 1), (-1, 1)]],
            z,
            h,
            mat,
            r,
            (x, y),
        )

    def wheel(parent, name, x, y, z, r, h, mat, side=False):
        o = prism(
            parent,
            name,
            [(r * cos(i * pi / 32), r * sin(i * pi / 32)) for i in range(64)],
            z,
            h,
            mat,
            0.08,
            (x, y),
        )
        if side:
            o.rotation_euler.x = pi / 2
        return o

    def text(parent, txt, x, y, z, size, mat):
        d = bpy.data.curves.new("Etch", "FONT")
        d.body = txt
        d.size = 0.001 * size
        d.align_x = "CENTER"
        d.align_y = "CENTER"
        return part(txt, parent, (x, y, z), d, mat)

    # The two large inner faces read the gap. The small hooks measure bores.
    rect(frame, "Beam", 102.5, 0, 3.15, 233, 16, 3.5, steel, 0.19)
    for parent, sign in [(frame, -1), (slide, 1)]:

        def blade(name, points, z, h, material, parent=parent, sign=sign):
            poly = [(sign * x, y) for x, y in points]
            if sign < 0:
                poly.reverse()
            return prism(parent, name, poly, z, h, material, 0.085)

        blade(
            "Outside jaw",
            [
                (0, -48),
                (3.1, -48),
                (4.9, -37),
                (13, -17),
                (14, -10),
                (14, -7.94),
                (0.46, -7.94),
                (0.46, -12),
                (0, -13),
            ],
            3.15,
            3.5,
            steel,
        )
        blade(
            "Lapped tip",
            [(0, -48), (2.92, -48), (4.67, -37), (3.82, -31), (0, -35)],
            4.92,
            0.055,
            m["V • Reflow solder"],
        )
        # The opposed bore tips pass each other in separate Z planes at zero.
        plane = 4.04 if sign < 0 else 2.26
        blade(
            "Inside jaw",
            [
                (-2.4, 7.96),
                (11, 7.96),
                (6.9, 12),
                (1.95, 18),
                (0, 24),
                (-1.05, 24),
                (-2.4, 16),
            ],
            plane,
            1.72,
            steel,
        )
        blade(
            "Bore tip",
            [(-1.05, 24), (-2.3, 16), (1.95, 18), (0, 24)],
            plane + 0.88,
            0.055,
            m["V • Reflow solder"],
        )
    rect(slide, "Depth blade", 121, 0, 1.18, 196, 3.2, 0.44, steel, 0.05)
    rect(frame, "Depth guide", 215.8, 0, 0.47, 6, 9, 0.94, steel)
    for y in [-3.15, 3.15]:
        rect(frame, "Guide edge", 215.8, y, 1.17, 6, 1.9, 0.49, steel)
    rect(frame, "Scale recess", 109, 0, 4.95, 209, 10.2, 0.12, black, 0.035)
    rect(frame, "Scale strip", 109, 0, 5.036, 208, 9.43, 0.06, steel, 0)
    for i in range(151):
        x = 6 + i
        length = 3.15 if i % 10 == 0 else 2.43 if i % 5 == 0 else 1.38
        rect(
            frame,
            "Graduation",
            x,
            4.62 - length / 2,
            5.071,
            0.135,
            length,
            0.01,
            dark,
            0,
        )
        if i % 10 == 0:
            text(frame, str(i), x, -1.4, 5.073, 2.37, dark)
    text(frame, "0 – 150 mm     /     0.01 mm", 185, 0, 5.075, 2.39, dark)
    # Back plate, guide lips, friction roller and top locking screw.
    rect(slide, "Saddle", 23, 0, 0.45, 46, 22, 0.9, steel, 0.29)
    for y in [-9.56, 9.56]:
        rect(slide, "Guide", 23, y, 3.31, 46, 2.94, 5.1, steel, 0.25)
    rect(slide, "Thumb bracket", 37, -13, 1.52, 14, 6, 2.5, steel, 0.65)
    wheel(slide, "Thumbwheel", 37, -14.4, 4.4, 5.95, 3.47, black)
    for j in range(54):
        a = j * pi / 27
        rect(
            slide,
            "Knurl",
            37 + 5.93 * cos(a),
            -14.4 + 5.93 * sin(a),
            4.4,
            0.42,
            0.34,
            3.1,
            steel,
            0.06,
        ).rotation_euler.z = a
    wheel(slide, "Hub", 37, -14.4, 6.23, 3.8, 0.39, steel)
    wheel(slide, "Axle", 37, -14.4, 6.52, 1.22, 0.22, black)
    wheel(slide, "Lock stem", 15, 13.5, 5, 1.75, 6, steel, True)
    wheel(slide, "Lock", 15, 17, 5, 3.3, 5, steel, True)
    for i in range(28):
        a = i * pi / 14
        rect(
            slide,
            "Grip",
            15 + 3.27 * cos(a),
            17,
            5 + 3.27 * sin(a),
            0.32,
            4.4,
            0.25,
            black,
            0.05,
        ).rotation_euler.y = -a
    rect(slide, "Base seam", 24, 0, 6.1, 48, 27, 1.7, black, 0.59)
    rect(slide, "Read head", 24, 0, 10, 48.4, 27.4, 7.5, body, 1.31)
    rect(slide, "Bezel", 19, 1.5, 13.76, 34.5, 14.9, 0.53, black, 0.25)
    rect(slide, "Screen", 19, 1.5, 14.04, 32.8, 12.8, 0.12, lcd, 0.056)
    rect(slide, "Battery door", 41, 0, 13.8, 8.8, 22, 0.52, black, 0.23)
    for j in range(5):
        rect(slide, "Battery grip", 41, -7 + 1.14 * j, 14.15, 6.1, 0.61, 0.32, body)
    wheel(slide, "Fastener", 41, 7, 14.14, 1.15, 0.28, steel)
    rect(slide, "Drive slot", 41, 7, 14.29, 1.47, 0.26, 0.04, dark, 0)
    text(slide, "D I G I T A L     /     1 5 0", 18.8, 10.64, 13.77, 1.97, white)
    for x, txt, mat in [(7, "ON/OFF", red), (18, "ZERO", body), (29, "mm/in", body)]:
        rect(slide, "Key surround", x, -8.99, 13.82, 9.4, 5.19, 0.31, black, 0.15)
        rect(slide, txt, x, -8.99, 14.37, 8.62, 4.54, 1.25, mat, 0.61)
        text(slide, txt, x, -8.99, 15.01, 1.61, white)
    text(slide, "mm", 32.91, 4.66, 14.112, 1.95, dark)
    wheel(slide, "Decimal", 19.91, -2.37, 14.121, 0.52, 0.022, dark)
    for j, x in enumerate([6.38, 11.61, 16.83, 22.99, 28.22]):
        # Each segment collapses along its local X axis when off.
        div = 10 ** (4 - j)
        prop = f'["digit{j}"]'
        slide[f"digit{j}"] = 0.0
        drive(slide, prop, -1, f"floor(floor(gap*100+0.50001)/{div})%10")
        for k, digits in enumerate(
            [
                "02356789",
                "01234789",
                "013456789",
                "0235689",
                "0268",
                "045689",
                "2345689",
            ]
        ):
            u, v = [
                (0, 4),
                (1.99, 2),
                (1.99, -2),
                (0, -4),
                (-1.99, -2),
                (-1.99, 2),
                (0, 0),
            ][k]
            seg = prism(
                slide,
                f"LCD {j}{k}",
                [
                    (-1.92, 0),
                    (-1.47, -0.421),
                    (1.47, -0.421),
                    (1.92, 0),
                    (1.47, 0.421),
                    (-1.47, 0.421),
                ],
                14.122,
                0.021,
                dark,
                0,
                (x + u, 1.48 + v),
            )
            if k not in (0, 3, 6):
                seg.rotation_euler.z = pi / 2
            tests = " or ".join(f"v=={digit}" for digit in digits)
            drive(
                seg,
                "scale",
                0,
                "1 if ("
                + tests
                + ")"
                + (f" and gap>={div / 100 - 0.005}" if j < 2 else "")
                + " else 0",
            )
            variable = seg.animation_data.drivers[-1].driver.variables.new()
            variable.name = "v"
            variable.type = "SINGLE_PROP"
            variable.targets[0].id = slide
            variable.targets[0].data_path = prop
