extends Node3D
## Le pied du modèle Blender donne l'origine. Les jets partent des huit ajutages en bronze.
var nappes:=ShaderMaterial.new()
var filets:=ShaderMaterial.new()
var perles:=ShaderMaterial.new()
var gouttes:=MultiMeshInstance3D.new()
const GRAPPE=56
const BOUCHES=8
const AXE=1.673

func initialiser(profil: Dictionary,bruit: Texture2D) -> void:
	name="Eau"
	position=Vector3(profil.eau[0],profil.sol,profil.eau[1])
	for m in [nappes,filets]:
		m.shader=preload("res://rendu/eau.gdshader")
		m.set_shader_parameter("bruit",bruit)
	filets.set_shader_parameter("chute",true)
	filets.render_priority=1
	perles.shader=preload("res://rendu/embruns.gdshader")
	perles.render_priority=2
	_bassins()
	_verse()
	_ecume()

func regler(o: Dictionary, dir: Vector3) -> void:
	for m in [nappes,filets]:
		m.set_shader_parameter("qualite",o.qualite)
		m.set_shader_parameter("soleil",dir)
	for m in [nappes,filets,perles]:
		m.set_shader_parameter("soir",o.soir)
	gouttes.multimesh.visible_instance_count=BOUCHES*[6,12,23,37,GRAPPE][o.qualite]

func _surface(nom: String, st: SurfaceTool, mat: Material) -> void:
	var mesh:=MeshInstance3D.new()
	mesh.name=nom
	st.index()
	mesh.mesh=st.commit()
	mesh.material_override=mat
	mesh.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	mesh.visibility_range_end=184.
	add_child(mesh)

func _bassins() -> void:
	var st:=SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	st.set_normal(Vector3.UP)
	st.set_uv(Vector2.ZERO)
	for g: Vector3 in [Vector3(2.506,.655,.472),Vector3(1.01,1.942,.239)]:
		var segments:=27 if g.x>2 else 7
		for i in 112:
			var a:=Vector3(cos(i*TAU/112),0,sin(i*TAU/112))
			var b:=Vector3(cos((i+1)*TAU/112),0,sin((i+1)*TAU/112))
			for j in segments:
				var p:=Vector3.UP*g.y
				var x:=lerpf(g.z,g.x,j/float(segments))
				var y:=lerpf(g.z,g.x,(j+1.)/segments)
				for v in [a*x,a*y,b*y,b*y,b*x,a*x]:
					st.add_vertex(p+v)
	_surface("Bassin et vasque",st,nappes)

func _point(st: SurfaceTool, u: Vector3, v: Vector3, t: float, angle: float) -> void:
	# La vitesse verticale croît avec le temps de vol. La section décroît suivant le débit.
	var centre:=u*(1.171+.513*t)+Vector3.UP*(1.899+.096*t-1.421*t*t)
	var tangente:=(u*.513+Vector3.UP*(.096-2.842*t)).normalized()
	var normal:=v*cos(angle*TAU)+tangente.cross(v)*sin(angle*TAU)
	var r:=.049*sqrt(.624/(.105+sqrt(.263+pow(.096-2.842*t,2.))))
	st.set_uv(Vector2(angle,t))
	st.set_normal(normal)
	st.add_vertex(centre+normal*r)

func _verse() -> void:
	var st:=SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	for i in BOUCHES:
		var u:=Vector3(cos(i*TAU/BOUCHES),0,sin(i*TAU/BOUCHES))
		var v:=u.cross(Vector3.UP)
		for j in 35:
			for k in 12:
				for pair in [Vector2(0,0),Vector2(1,0),Vector2(1,1),Vector2(1,1),Vector2(0,1),Vector2(0,0)]:
					_point(st,u,v,(j+pair.x)/35.,(k+pair.y)/12.)
	_surface("Ruissellement",st,filets)

func _ecume() -> void:
	var rng:=RandomNumberGenerator.new()
	rng.seed=190782
	var goutte:=SphereMesh.new()
	goutte.radius=1.
	goutte.height=2.
	goutte.radial_segments=6
	goutte.rings=3
	var lot:=MultiMesh.new()
	lot.mesh=goutte
	lot.transform_format=MultiMesh.TRANSFORM_3D
	lot.use_custom_data=true
	lot.instance_count=GRAPPE*BOUCHES
	for i in lot.instance_count:
		var angle:=(i%BOUCHES)*TAU/BOUCHES
		var point:=Vector3(AXE*cos(angle),.65,AXE*sin(angle))
		lot.set_instance_transform(i,Transform3D(Basis.IDENTITY,point))
		lot.set_instance_custom_data(i,Color(rng.randf(),rng.randf(),rng.randf(),rng.randf()))
	gouttes.multimesh=lot
	gouttes.material_override=perles
	gouttes.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	gouttes.visibility_range_end=39.
	gouttes.custom_aabb=AABB(Vector3(-2.39,.602,-2.39),Vector3(4.78,.537,4.78))
	add_child(gouttes)
