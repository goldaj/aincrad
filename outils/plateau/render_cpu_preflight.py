"""CPU Blender geometry preview from a pinned native GLB/plan. Not Godot shading/QA."""
import bpy,sys,json,time,math,hashlib,pathlib,os
from mathutils import Vector
args=sys.argv[sys.argv.index('--')+1:]
glb,plan,out,tag=args[:4];views=args[4:];override=None
if views and views[0].startswith('--poses='):
 override=json.loads(pathlib.Path(views.pop(0).split('=',1)[1]).read_text())
out=pathlib.Path(out);out.mkdir(parents=True,exist_ok=True)
glb=pathlib.Path(glb);plan=pathlib.Path(plan);d=json.loads(plan.read_bytes())
def sha(p):return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def xyz(x):return Vector((float(x[0]),-float(x[2]),float(x[1])))
start=time.perf_counter()
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(glb))
scene=bpy.context.scene
objects={o.name:o for o in scene.objects if o.type=='MESH'}
assert set(d.get('series',{}))<=set(objects)
def mat_for(attr):
 m=bpy.data.materials.new('CPU vertex albedo '+attr);m.use_nodes=True
 n=m.node_tree.nodes;bs=n.get('Principled BSDF');c=n.new('ShaderNodeVertexColor');c.layer_name=attr
 m.node_tree.links.new(c.outputs['Color'],bs.inputs['Base Color'])
 bs.inputs['Roughness'].default_value=.65;bs.inputs['Specular IOR Level'].default_value=.28
 return m
materials={}
instances=0;tri=0;visible_lots=0;collider_lots=0
for name,o in list(objects.items()):
 # Engine takes Mesh resource and applies series transforms, not glTF scene-node transforms.
 assert o.matrix_world.is_identity,name
 if name.startswith('Appuis'):
  o.hide_render=True;collider_lots+=1;continue
 assert len(o.data.color_attributes)>0,name
 attr=o.data.color_attributes[0].name
 if attr not in materials:materials[attr]=mat_for(attr)
 nslots=max(1,len(o.data.materials));o.data.materials.clear()
 for _ in range(nslots):o.data.materials.append(materials[attr])
 poses=d.get('series',{}).get(name,[[0.,0.,0.,0.]])
 visible_lots+=1
 o.data.calc_loop_triangles();tri_here=len(o.data.loop_triangles)
 for i,p in enumerate(poses):
  x=o if i==0 else o.copy()
  if i:bpy.context.collection.objects.link(x)
  x.name=name+'__'+str(i);x.location=xyz(p);x.rotation_euler=(0,0,-float(p[3]))
  instances+=1;tri+=tri_here
# Neutral material / lighting diagnostic, intentionally not native Godot shader.
scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=int(os.environ.get('A1_RENDER_SAMPLES','32'))
scene.cycles.use_denoising=False;scene.cycles.seed=int(os.environ.get("A1_RENDER_SEED","42"))
scene.cycles.max_bounces=4;scene.cycles.diffuse_bounces=3;scene.cycles.glossy_bounces=2
scene.render.threads_mode='FIXED';scene.render.threads=int(os.environ.get('A1_RENDER_THREADS','6'))
scene.render.resolution_x=int(os.environ.get('A1_RENDER_W','640'));scene.render.resolution_y=int(os.environ.get('A1_RENDER_H','360'));scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGB'
scene.view_settings.view_transform='AgX';scene.view_settings.look='AgX - Medium High Contrast'
scene.world=bpy.data.worlds.new('Diagnostic neutral world');scene.world.use_nodes=True
scene.world.node_tree.nodes['Background'].inputs['Color'].default_value=(.45,.52,.65,1)
scene.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.55
for i,l in enumerate(d.get('lumieres',[])):
 x,y,z,color,radius,energy,*_=l
 light=bpy.data.lights.new(f'Plan lamp {i}','POINT');light.energy=120*float(energy);light.shadow_soft_size=.28
 if isinstance(color,str) and len(color)==6:light.color=tuple(int(color[j:j+2],16)/255 for j in (0,2,4))
 obj=bpy.data.objects.new(light.name,light);scene.collection.objects.link(obj);obj.location=xyz((x,y,z))
cam=bpy.data.cameras.new('Plan camera');camera=bpy.data.objects.new('Plan camera',cam);scene.collection.objects.link(camera);scene.camera=camera
cam.sensor_fit='VERTICAL';cam.clip_start=.05;cam.clip_end=200
fill=bpy.data.lights.new('Neutral camera fill','AREA');fill.energy=75;fill.size=2.2
fill_obj=bpy.data.objects.new(fill.name,fill);scene.collection.objects.link(fill_obj)
res={'tag':tag,'plan_id':d['id'],'plan_sha256':sha(plan),'glb_sha256':sha(glb),'blender':bpy.app.version_string,'device':'Cycles CPU','resolution':[scene.render.resolution_x,scene.render.resolution_y],'samples':scene.cycles.samples,'threads':scene.render.threads,'seed':scene.cycles.seed,'lots':len(objects),'visible_lots':visible_lots,'collider_lots_hidden':collider_lots,'visible_instances':instances,'visible_triangles_instanced':tri,'setup_s':time.perf_counter()-start,'view_source':'frozen explicit' if override else 'authored plan','views':[]}
for view in views:
 p=(override or d['vues'])[view]
 eye=xyz(p[:3]);look=xyz(p[3:6]);camera.location=eye;camera.rotation_euler=(look-eye).to_track_quat('-Z','Y').to_euler()
 cam.angle=math.radians(p[6]);fill_obj.location=eye;fill_obj.rotation_euler=camera.rotation_euler
 path=out/(tag+'-'+view+'.png');scene.render.filepath=str(path)
 t=time.perf_counter();bpy.ops.render.render(write_still=True);secs=time.perf_counter()-t
 res['views'].append({'name':view,'plan_pose':p,'image':path.name,'seconds':secs,'sha256':sha(path),'bytes':path.stat().st_size})
 print('CPU_PREVIEW',tag,view,round(secs,3),flush=True)
(out/(tag+'.json')).write_text(json.dumps(res,indent=2))
