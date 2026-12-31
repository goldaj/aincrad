extends "verifier_air1_parcours_001.gd"
## Uses the existing real game E-input, routes, map, camera and street-release QA.
## --air1-ab=1 optionally captures fixed native-camera paired frames, with shader
## TIME frozen ONLY for the test. Normal game and default shader untouched.
const LOTS={"e00003":30,"e00004":32,"e00016":121}
const SOURCE_INCLUDES=["res://rendu/matiere.gdshaderinc","res://plateau/vitrines_001.gdshaderinc","res://plateau/logis_001.gdshaderinc"]
var shader_id:int=-1
var old_shader_hash:String=""
var fixed_shader_hash:String=""
var uniform_names:Array=[]
func franchir(id:int,dedans:bool)->bool:
 var ok:bool=await super.franchir(id,dedans)
 if not ok:return false
 if dedans and LOTS.has(p.site):
  var cle:String=p.site;var exiger_air:bool=args.has("--air1-manifeste")
  controle(p.banques.has(cle) and p.banques[cle].size()==LOTS[cle],"expected actual native bank size "+cle)
  controle(p.interieurs.air1.valide(cle)==exiger_air,"actual provider selected (AIR1 or GLB)")
  controle(p.surface is ShaderMaterial and p.surface.shader is Shader,"native surface material bound")
  if p.surface is ShaderMaterial:
   var ids:Dictionary={}
   for mesh in p.banques[cle].values():ids[mesh.get_instance_id()]=true
   var bound:=0;var bad:=0
   for node in p.salle.find_children("*","MeshInstance3D",true,false):
    if node.mesh!=null and ids.has(node.mesh.get_instance_id()):
     bound+=1
     if node.material_override!=p.surface:bad+=1
   controle(bound>0 and bad==0,"all native bank visual instances share surface material")
   controle(j.camera.environment!=null and j.mobile.environment==j.camera.environment,"shared native interior environment")
   if images:
    for key in ["bruit","pigments","normales","reponse","epaisseur"]:
     controle(p.surface.get_shader_parameter(key)!=null,"native shader texture available "+key)
  if exiger_air:
   var a=p.interieurs.air1
   controle(a.cache_sha==a.entries[cle].sha256 and a.cache_plan_sha==FileAccess.get_sha256("res://monde/interieurs_001_additions/"+cle+".json"),"AIR1 exact recipe and native plan")
 else:
  controle(p.salle==null and p.banques.is_empty() and jeu.village.visible and j.is_on_floor(),"return street and scene release")
 return true
func avec_temps_fixe()->bool:
 var mat:ShaderMaterial=p.surface
 if mat.get_instance_id()==shader_id:return true
 var old:Shader=mat.shader;var code:=old.code;old_shader_hash=code.sha256_text()
 # Resolve only known project-native includes, exactly. No changed material code.
 for path:String in SOURCE_INCLUDES:
  var directive:='#include "'+path+'"'
  if not code.contains(directive):continue
  var inclusion:=FileAccess.get_file_as_string(path)
  if inclusion.is_empty() or inclusion.contains("#include"):return controle(false,"missing or nested native shader include "+path)
  code=code.replace(directive,inclusion)
 if code.contains("#include"):return controle(false,"unrecognised shader include")
 var r:=RegEx.new();r.compile("\\bTIME\\b")
 code=r.sub(code,"(17.25)",true);fixed_shader_hash=code.sha256_text()
 var valeurs:Dictionary={};uniform_names=[]
 for u in old.get_shader_uniform_list():
  var key:String=u.name;var v:Variant=mat.get_shader_parameter(key)
  if v!=null:valeurs[key]=v;uniform_names.append(key)
 var figement:=Shader.new();figement.code=code;mat.shader=figement;uniform_names.sort()
 for key:String in valeurs:mat.set_shader_parameter(key,valeurs[key])
 for key:String in valeurs:
  if mat.get_shader_parameter(key)!=valeurs[key]:return controle(false,"shader parameter not preserved "+key)
 shader_id=mat.get_instance_id();return true
func serial_v(q:Vector3)->Array:return [q.x,q.y,q.z]
func serial_t(q:Transform3D)->Array:return [serial_v(q.origin),serial_v(q.basis.x),serial_v(q.basis.y),serial_v(q.basis.z)]
func capture(nom:String)->void:
 if not args.has("--air1-ab"):
  await super.capture(nom);return
 # A/B compares only authored native view camera poses; HUD is already hidden by photos().
 if not images or not p.actif() or not LOTS.has(p.site) or not p.plan.get("vues",{}).has(nom):return
 if not avec_temps_fixe():return
 var cle:String=p.site
 for rep in ["1","2"]:
  for i in int(args.get("--stabilisation","12")):await process_frame
  await RenderingServer.frame_post_draw
  var camera:Camera3D=root.get_camera_3d()
  if not controle(camera!=null,"AB active camera"):return
  var fichier:=sortie.path_join(cle+"-"+nom+"-"+rep)
  var img:Image=root.get_texture().get_image()
  controle(img.save_png(fichier+".png")==OK,"AB capture "+nom+" "+rep)
  var lights:Array=[]
  for light in p.salle.find_children("*","Light3D",true,false):
   lights.append([serial_t(light.global_transform),light.light_energy,[light.light_color.r,light.light_color.g,light.light_color.b],light.visible])
  # Stable order independent from node IDs and provider allocation.
  lights.sort_custom(func(a,b):return JSON.stringify(a)<JSON.stringify(b))
  var meta={"format":"aincrad.air1_ab/1","cle":cle,"view":nom,"repeat":rep,"provider":"air1" if p.interieurs.air1.valide(cle) else "glb","plan_sha256":FileAccess.get_sha256("res://monde/interieurs_001_additions/"+cle+".json"),"shader_sha256":old_shader_hash,"fixed_shader_sha256":fixed_shader_hash,"camera":serial_t(camera.global_transform),"fov":camera.fov,"near":camera.near,"far":camera.far,"size":[img.get_width(),img.get_height()],"lights":lights,"quality":jeu.profil.donnees.qualite,"soir":jeu.profil.donnees.soir,"uniform_names":uniform_names}
  var f:=FileAccess.open(fichier+".json",FileAccess.WRITE)
  if controle(f!=null,"AB metadata file"):f.store_string(JSON.stringify(meta));f.close()
