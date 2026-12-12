"""
Convertit un modèle 3D (.fbx, .obj, .gltf, .glb, .blend) vers .glb via Blender en ligne de commande.

Usage :
    blender -b -P tools/convert_to_glb.py -- <entrée> <sortie> [options]

Options :
    --decimate-target <N>   Réduit le maillage sous N triangles (conserve UV et matériaux).
    --tex-size <PX>         Redimensionne les textures intégrées à au plus PX × PX.
    --object <NOM>          N'exporte que l'objet nommé <NOM> (utile pour .blend multi-objets).
    --center-ground         Centre en X/Z et place la base à Y = 0.
    --alpha-clip            Passe les matériaux avec alpha en mode CLIP (feuillages).
"""

import argparse
import os
import sys
import bpy


def parse_args():
    argv = sys.argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1 :]
    else:
        argv = []
    parser = argparse.ArgumentParser(description="Convert 3D asset to GLB")
    parser.add_argument("input_path", help="Chemin du fichier source")
    parser.add_argument("output_path", help="Chemin du fichier .glb de sortie")
    parser.add_argument("--decimate-target", type=int, default=0, help="Nombre cible de triangles")
    parser.add_argument("--tex-size", type=int, default=0, help="Taille max des textures (px)")
    parser.add_argument("--object", type=str, default="", help="Nom d'un objet unique à extraire")
    parser.add_argument("--center-ground", action="store_true", help="Centre X/Z et pose Y=0")
    parser.add_argument("--alpha-clip", action="store_true", help="Mode alpha CLIP pour feuillages")
    return parser.parse_args(argv)


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def import_model(path):
    ext = os.path.splitext(path)[1].lower()
    if ext == ".blend":
        bpy.ops.wm.open_mainfile(filepath=path)
    elif ext in (".glb", ".gltf"):
        bpy.ops.import_scene.gltf(filepath=path)
    elif ext == ".fbx":
        bpy.ops.import_scene.fbx(filepath=path)
    elif ext == ".obj":
        bpy.ops.wm.obj_import(filepath=path)
    else:
        raise ValueError(f"Format non supporté : {ext}")


def count_triangles(objs):
    depsgraph = bpy.context.evaluated_depsgraph_get()
    total = 0
    for obj in objs:
        if obj.type != "MESH":
            continue
        eo = obj.evaluated_get(depsgraph)
        me = eo.to_mesh()
        me.calc_loop_triangles()
        total += len(me.loop_triangles)
        eo.to_mesh_clear()
    return total


def decimate_objects(objs, target_tris):
    cur_tris = count_triangles(objs)
    if cur_tris <= target_tris or cur_tris == 0:
        return
    ratio = max(0.05, min(1.0, target_tris / float(cur_tris)))
    for obj in objs:
        if obj.type != "MESH":
            continue
        bpy.context.view_layer.objects.active = obj
        mod = obj.modifiers.new(name="GridlockDecimate", type="DECIMATE")
        mod.decimate_type = "COLLAPSE"
        mod.ratio = ratio
        mod.use_collapse_triangulate = True
        bpy.ops.object.modifier_apply(modifier=mod.name)


def resize_images(max_size):
    for img in bpy.data.images:
        if img.source != "FILE" and not img.packed_file:
            continue
        w, h = img.size
        if w == 0 or h == 0:
            continue
        if max(w, h) > max_size:
            scale = max_size / float(max(w, h))
            nw = max(1, int(round(w * scale)))
            nh = max(1, int(round(h * scale)))
            img.scale(nw, nh)


def fix_alpha_clip():
    for mat in bpy.data.materials:
        if not mat.use_nodes:
            continue
        has_alpha = False
        for node in mat.node_tree.nodes:
            if node.type == "BSDF_PRINCIPLED":
                alpha_in = node.inputs.get("Alpha")
                if alpha_in and alpha_in.is_linked:
                    has_alpha = True
        if has_alpha:
            mat.blend_method = "CLIP"
            if hasattr(mat, "alpha_threshold"):
                mat.alpha_threshold = 0.5


def center_and_ground(objs):
    import mathutils
    mesh_objs = [o for o in objs if o.type == "MESH"]
    if not mesh_objs:
        return
    mins = [float("inf")] * 3
    maxs = [float("-inf")] * 3
    for obj in mesh_objs:
        for corner in obj.bound_box:
            wc = obj.matrix_world @ mathutils.Vector(corner)
            for i in range(3):
                mins[i] = min(mins[i], wc[i])
                maxs[i] = max(maxs[i], wc[i])
    cx = 0.5 * (mins[0] + maxs[0])
    cy = 0.5 * (mins[1] + maxs[1])
    minz = mins[2]  # Blender Z-up -> glTF Y-up
    for obj in objs:
        if obj.parent is None:
            obj.location.x -= cx
            obj.location.y -= cy
            obj.location.z -= minz


def main():
    args = parse_args()
    in_path = os.path.abspath(args.input_path)
    out_path = os.path.abspath(args.output_path)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)

    clear_scene()
    import_model(in_path)

    if args.object:
        target = bpy.data.objects.get(args.object)
        if target is None:
            raise RuntimeError(f"Objet introuvable : {args.object}")
        # Keep target and its children
        keep = {target}
        def collect_children(o):
            for ch in o.children:
                keep.add(ch)
                collect_children(ch)
        collect_children(target)
        for obj in list(bpy.data.objects):
            if obj not in keep:
                bpy.data.objects.remove(obj, do_unlink=True)
        bpy.context.view_layer.update()
        target.location = (0.0, 0.0, 0.0)

    mesh_objs = [o for o in bpy.context.scene.objects if o.type == "MESH"]

    if args.decimate_target > 0:
        decimate_objects(mesh_objs, args.decimate_target)

    if args.tex_size > 0:
        resize_images(args.tex_size)

    if args.alpha_clip:
        fix_alpha_clip()

    if args.center_ground:
        center_and_ground(list(bpy.context.scene.objects))

    export_kwargs = dict(
        filepath=out_path,
        export_format="GLB",
        use_selection=False,
        export_apply=True,
        export_materials="EXPORT",
        export_texcoords=True,
        export_normals=True,
    )
    if args.tex_size > 0:
        # AUTO préserve le canal alpha (PNG) des feuillages/fleurs tout en gardant un poids léger
        export_kwargs["export_image_format"] = "AUTO"

    bpy.ops.export_scene.gltf(**export_kwargs)
    final_tris = count_triangles([o for o in bpy.context.scene.objects if o.type == "MESH"])
    size_kb = os.path.getsize(out_path) / 1024.0
    print(f"[convert_to_glb] OK -> {out_path} | tris={final_tris} | size={size_kb:.1f} KB")


if __name__ == "__main__":
    main()
