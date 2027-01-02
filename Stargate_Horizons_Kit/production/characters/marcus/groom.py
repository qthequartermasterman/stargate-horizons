"""Sample the fitted head in millimetres and bind coiled locks to its deform groups."""

import bpy
import numpy as np


def groom(body, rig):
    rng = np.random.default_rng(7813)
    sub = body.modifiers["Skin finish"]
    sub.levels = 1
    bpy.context.view_layer.update()
    ev = body.evaluated_get(bpy.context.evaluated_depsgraph_get())
    mesh = ev.data
    v = np.array([tuple(i.co) for i in mesh.vertices]) * 1000
    norms = np.array([tuple(i.normal) for i in mesh.vertices])
    mesh.calc_loop_triangles()
    tri = np.array([tuple(t.vertices) for t in mesh.loop_triangles])
    tri = tri[v[tri, 2].min(axis=1) > 1605]
    a, b, c = v[tri].transpose(1, 0, 2)
    area = np.linalg.norm(np.cross(b - a, c - a), axis=1) / 2
    samples = np.repeat(tri, (area * 1.55 + rng.random(len(tri))).astype(int), axis=0)
    bary = rng.dirichlet([1, 1, 1], len(samples))
    ids = samples[np.arange(len(samples)), bary.argmax(axis=1)]

    def interp(arr):
        return np.einsum("ij,ijk->ik", bary, arr[samples])

    p = interp(v)
    normal = interp(norms)
    weights = {
        i: [
            (ev.vertex_groups[g.group].name, g.weight)
            for g in mesh.vertices[i].groups
            if ev.vertex_groups[g.group].name.startswith("DEF-") and g.weight > 0.001
        ]
        for i in np.unique(ids)
    }
    sub.levels = 0
    x, y, z = p.T
    x = abs(x)

    def clip(t):
        return np.clip(t, 0, 1)

    def locks(name, mask, length, width, coil, steps, down):
        roots = p[mask]
        n = normal[mask]
        count = len(n)
        print(name, count)

        def unit(vec):
            return vec / np.maximum(0.001, np.linalg.norm(vec, axis=-1, keepdims=True))

        tangent = unit(np.cross(n, [0, 1, 0.03]))
        bitan = np.cross(n, tangent)
        t = np.linspace(0, 1, steps)[None, :, None]

        def rand():
            return rng.random((count, 1, 1))

        theta = 6.283 * (rand() + t * (0.8 + rand()) * (1.7 if not down else 0.48))
        spiral = np.cos(theta) * tangent[:, None] + np.sin(theta) * bitan[:, None]
        d = unit(n + rng.normal(0, 0.24, n.shape) + [0, 0, -down])
        l = length[mask, None, None] * (0.72 + 0.48 * rand())
        center = (
            roots[:, None]
            + d[:, None] * l * t
            - n[:, None] * 0.32
            + spiral * np.minimum(l * 0.24, coil) * (0.5 + rand() * 0.6)
        )
        r = width * (0.48 + 0.82 * rand()) * (1 - t**3 * 0.94)
        points = np.stack(
            [
                center + r * axis[:, None] * sign
                for axis in (tangent, bitan)
                for sign in (-1, 1)
            ],
            axis=2,
        )
        starts = (np.arange(count * steps).reshape(count, steps)[:, :-1] * 4)[
            :, :, None, None
        ]
        faces = starts + np.array([[0, 1, 5, 4], [2, 3, 7, 6]])
        m = bpy.data.meshes.new(name)
        m.vertices.add(points.size // 3)
        m.vertices.foreach_set("co", (points * 0.001).astype("f").ravel())
        m.loops.add(faces.size)
        m.loops.foreach_set("vertex_index", faces.astype("i").ravel())
        m.polygons.add(faces.size // 4)
        m.polygons.foreach_set("loop_start", np.arange(0, faces.size, 4, dtype="i"))
        m.update(calc_edges=True)
        o = bpy.data.objects.new(name, m)
        bpy.context.scene.collection.objects.link(o)
        o.parent = rig
        bins = {}
        for k, i in enumerate(ids[mask]):
            bins.setdefault(i, []).extend(range(k * steps * 4, (k + 1) * steps * 4))
        for i, indices in bins.items():
            for bone, w in weights[i] or [("DEF-spine.006", 1.0)]:
                g = o.vertex_groups.get(bone) or o.vertex_groups.new(name=bone)
                g.add(indices, w, "REPLACE")
        o.modifiers.new("Follow performance", "ARMATURE").object = rig
        mat = bpy.data.materials.new(name)
        inputs = mat.node_tree.nodes["Principled BSDF"].inputs
        inputs[0].default_value = (0.007, 0.0045, 0.004, 1)
        inputs["Roughness"].default_value = 0.67
        inputs["Specular IOR Level"].default_value = 0.31
        m.materials.append(mat)

    line = np.interp(
        y,
        [-160, -123, -112, -104, -97, -85, -77, -36, -20, -10, 7, 25],
        [1801, 1798, 1786, 1753, 1730, 1724, 1735, 1751, 1740, 1697, 1662, 1654],
    )
    edge = z - line - clip((-y - 110) / 16) * x**2 * 0.003
    top = clip((z - 1758) / 62)
    locks(
        "Reed • coils",
        (edge > rng.normal(0, 1, len(x)))
        & (rng.random(len(x)) < (0.10 + 0.48 * clip(edge / 20))),
        (4 + top * 10 + top * 2 * np.sin(y * 0.42) * np.cos(x * 0.47))
        * (0.45 + 0.55 * clip(edge / 12)),
        0.43,
        1.63,
        11,
        0,
    )
    side = (y < -73) & (y > -98) & (x > 56) & (z < 1740) & (z > 1648)
    upper = 1638 + x**2 * 0.014 + clip((y + 116) / 29) * 20 + rng.normal(0, 2, len(x))
    jaw = (z < upper) & (y < -83) & (y < -112 + clip((z - 1617) / 29) * 32) & (x < 76)
    stache = (
        (x < 32)
        & (z < 1689 - 0.015 * x * x + rng.normal(0, 1, len(x)))
        & (z > 1679 - 0.019 * x * x + rng.normal(0, 0.9, len(x)))
        & (y < -143)
        & (normal[:, 1] < -0.25)
    )
    patch = (
        (x < 8 - (z - 1641) * 0.17 + rng.normal(0, 1.1, len(x)))
        & (z < 1654 + rng.normal(0, 1, len(x)))
        & (y < -151)
    )
    mask = (jaw | side | stache | patch) & (z > 1613)
    length = np.where(stache | patch, 3.5, 3 + 5 * clip((1684 - z) / 48))
    density = np.where(
        stache | patch, 0.98, np.where(side, 0.36, 0.08 + 0.73 * clip((upper - z) / 21))
    )
    locks(
        "Reed • beard",
        mask & (rng.random(len(x)) < density),
        length,
        0.194,
        0.6,
        5,
        1.15,
    )
