"""CPU Blender geometry preview from a pinned native GLB/plan. Not Godot shading/QA."""
import bpy,sys,json,time,math,hashlib,pathlib,os
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
from collections import Counter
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
transforms=[]
max_transform_error=0.0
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
  assert len(p)==4, (name,'unsupported series pose length',len(p))
  x.name=name+'__'+str(i)
  # glTF importer uses QUATERNION; assigning Euler without mode does not rotate.
  # Explicit world matrix avoids that trap: C * Godot T * Ry(-angle) * C^-1.
  x.rotation_mode='XYZ'
  expected=Matrix.Translation(xyz(p)) @ Matrix.Rotation(-float(p[3]),4,'Z')
  x.matrix_world=expected
  transforms.append((x,tuple(p),expected))
  instances+=1;tri+=tri_here
bpy.context.view_layer.update()
for obj,pose,expected in transforms:
 matrix_error=max(abs(obj.matrix_world[a][b]-expected[a][b]) for a in range(4) for b in range(4))
 c=math.cos(pose[3]);s=math.sin(pose[3])
 # Independently compare sample vertices in Godot coordinates to native _coque formula.
 for v in obj.data.vertices[:min(3,len(obj.data.vertices))]:
  u,minus_w,h=v.co;w=-minus_w
  gx=pose[0]+c*u-s*w;gy=pose[1]+h;gz=pose[2]+s*u+c*w
  actual=obj.matrix_world@v.co;model=Vector((gx,-gz,gy))
  matrix_error=max(matrix_error,(actual-model).length)
 max_transform_error=max(max_transform_error,matrix_error)
 assert matrix_error<2e-5,(obj.name,pose,matrix_error)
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
profil_lumiere=os.environ.get('A1_ARTIST_LIGHT','jour_neutre')
assert profil_lumiere in ('jour_neutre','soir_proxy')
scene.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.55 if profil_lumiere=='jour_neutre' else .12
for i,l in enumerate(d.get('lumieres',[])):
 x,y,z,color,radius,energy,*_=l
 light=bpy.data.lights.new(f'Plan lamp {i}','POINT');light.energy=120*float(energy);light.shadow_soft_size=.28
 if isinstance(color,str) and len(color)==6:light.color=tuple(int(color[j:j+2],16)/255 for j in (0,2,4))
 obj=bpy.data.objects.new(light.name,light);scene.collection.objects.link(obj);obj.location=xyz((x,y,z))
cam=bpy.data.cameras.new('Plan camera');camera=bpy.data.objects.new('Plan camera',cam);scene.collection.objects.link(camera);scene.camera=camera
cam.sensor_fit='VERTICAL';cam.clip_start=.05;cam.clip_end=200
fill=bpy.data.lights.new('Neutral camera fill','AREA');fill.energy=75 if profil_lumiere=='jour_neutre' else 17;fill.size=2.2
fill_obj=bpy.data.objects.new(fill.name,fill);scene.collection.objects.link(fill_obj)
def ray_diagnostic(eye,look,fov):
 bpy.context.view_layer.update()
 q=(look-eye).to_track_quat('-Z','Y')
 vh=math.tan(math.radians(fov)/2);hh=vh*scene.render.resolution_x/scene.render.resolution_y
 meshes={}
 for o in bpy.context.scene.objects:
  if o.type=='MESH' and not o.hide_render:
   k=o.data.as_pointer()
   if k not in meshes:
    o.data.calc_loop_triangles()
    meshes[k]=BVHTree.FromPolygons([v.co.copy() for v in o.data.vertices],[tuple(t.vertices) for t in o.data.loop_triangles],all_triangles=True)
 visible=[(o.name,meshes[o.data.as_pointer()],o.matrix_world.inverted()) for o in bpy.context.scene.objects if o.type=='MESH' and not o.hide_render]
 rays=[]
 for dy in (-.8,-.4,0.,.4,.8):
  for dx in (-.8,-.4,0.,.4,.8):
   direction=q@Vector((dx*hh,dy*vh,-1.)).normalized()
   nearest=(float('inf'),'')
   for name,bvh,inv in visible:
    origin=inv@eye;dv=(inv.to_3x3()@direction).normalized()
    hit=bvh.ray_cast(origin,dv,200)
    if hit[0] is not None and hit[3]<nearest[0]:nearest=(hit[3],name)
   rays.append({'sample':[dx,dy],'distance_m':None if not nearest[1] else nearest[0],'mesh':nearest[1] or None})
 return {'center':rays[12],'mesh_hits':dict(Counter(x['mesh'] or 'none' for x in rays)),'hits_lt_0_2m':sum(x['distance_m'] is not None and x['distance_m']<.2 for x in rays),'hits_lt_0_5m':sum(x['distance_m'] is not None and x['distance_m']<.5 for x in rays),'rays':rays}
res={'lighting_proxy':{'mode':profil_lumiere,'world_strength':.55 if profil_lumiere=='jour_neutre' else .12,'camera_fill_w':75 if profil_lumiere=='jour_neutre' else 17,'plan_lights_unchanged':True},'tag':tag,'plan_id':d['id'],'plan_sha256':sha(plan),'glb_sha256':sha(glb),'blender':bpy.app.version_string,'device':'Cycles CPU','resolution':[scene.render.resolution_x,scene.render.resolution_y],'samples':scene.cycles.samples,'threads':scene.render.threads,'seed':scene.cycles.seed,'lots':len(objects),'visible_lots':visible_lots,'collider_lots_hidden':collider_lots,'visible_instances':instances,'series_transform_verified':len(transforms),'max_native_transform_error_m':max_transform_error,'visible_triangles_instanced':tri,'setup_s':time.perf_counter()-start,'view_source':'frozen explicit' if override else 'authored plan','views':[]}
for view in views:
 p=(override or d['vues'])[view]
 eye=xyz(p[:3]);look=xyz(p[3:6]);camera.rotation_mode='XYZ';camera.matrix_world=Matrix.Translation(eye) @ (look-eye).to_track_quat('-Z','Y').to_matrix().to_4x4()
 cam.angle=math.radians(p[6]);bpy.context.view_layer.update()
 assert abs(cam.angle_y-math.radians(p[6]))<2e-5, (cam.angle_y,p[6])
 aim=(camera.matrix_world.to_quaternion() @ Vector((0,0,-1))).normalized()
 assert (aim-(look-eye).normalized()).length<2e-5
 fill_obj.matrix_world=camera.matrix_world
 if os.environ.get('A1_RAYS_ONLY')=='1':
  res['views'].append({'name':view,'plan_pose':p,'ray_diagnostic':ray_diagnostic(eye,look,p[6])})
  continue
 path=out/(tag+'-'+view+'.png');scene.render.filepath=str(path)
 t=time.perf_counter();bpy.ops.render.render(write_still=True);secs=time.perf_counter()-t
 res['views'].append({'name':view,'plan_pose':p,'image':path.name,'seconds':secs,'sha256':sha(path),'bytes':path.stat().st_size})
 print('CPU_PREVIEW',tag,view,round(secs,3),flush=True)
(out/(tag+'.json')).write_text(json.dumps(res,indent=2))
