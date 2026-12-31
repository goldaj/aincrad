import bpy,sys
from pathlib import Path
from mathutils import Vector
out=Path(sys.argv[sys.argv.index('--')+1])
bpy.ops.wm.open_mainfile(filepath=str(out/'sources/plateau/DemoVariantesMobilier.blend'),load_ui=False,use_scripts=False)
scene=bpy.context.scene
# Matériau de prévisualisation uniquement, couleur de sommet réelle, pas le shader Godot.
mat=bpy.data.materials.new('Apercu des patines');mat.use_nodes=True
n=mat.node_tree.nodes;bs=n.get('Principled BSDF');vc=n.new('ShaderNodeVertexColor');vc.layer_name='Patine';mat.node_tree.links.new(vc.outputs['Color'],bs.inputs['Base Color']);bs.inputs['Roughness'].default_value=.56
for ob in list(scene.objects):
 if ob.type=='MESH' and ob.name.startswith('SerieMV'):
  ob.data.materials.clear();ob.data.materials.append(mat)
# Sol neutre et lumière diffuse pour lire les gabarits.
bpy.ops.mesh.primitive_plane_add(size=32,location=(0,4.4,-.035))
floor=bpy.context.object;fm=bpy.data.materials.new('Sol neutre');fm.diffuse_color=(.42,.39,.35,1);floor.data.materials.append(fm)
world=scene.world or bpy.data.worlds.new('Studio neutre');scene.world=world;world.use_nodes=True;world.node_tree.nodes['Background'].inputs['Color'].default_value=(.42,.42,.42,1);world.node_tree.nodes['Background'].inputs['Strength'].default_value=.36
for loc,energy,size in [((-6,-3,10),2800,8),((7,7,10),1900,6)]:
 bpy.ops.object.light_add(type='AREA',location=loc);l=bpy.context.object;l.data.energy=energy;l.data.shape='DISK';l.data.size=size;l.rotation_euler=(Vector((0,4,0))-l.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.object.camera_add(location=(10,-16,13));cam=bpy.context.object;cam.rotation_euler=(Vector((0,4.40,.75))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=17.3;scene.camera=cam
scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.render.threads_mode='FIXED';scene.render.threads=1;scene.cycles.samples=10;scene.cycles.use_denoising=True
scene.render.resolution_x=1160;scene.render.resolution_y=900;scene.render.resolution_percentage=100;scene.render.image_settings.file_format='PNG';scene.render.filepath=str(out/'apercu_mobilier.png')
bpy.ops.render.render(write_still=True)