extends Node3D
## La surface d'un jet décrit le mouvement de la lèvre au bassin. Un fil
## conserve sa coordonnée de départ pendant son accélération vers le sol.
var matieres: Array[ShaderMaterial] = []
var gerbes: Array[MultiMeshInstance3D] = []
var ambiance: Node3D
var largeur := 0.
var avance := 0.
var derive := 0.
var duree := 0.
var vitesse := 0.
var hauteur := 0.
var arc := false
const SAUTS := {"Sources":0,"Lac":1,"Ravin":2}
var site := 0
var origine := Vector3.ZERO

func _matiere(effet: int) -> ShaderMaterial:
	var mat:=ShaderMaterial.new()
	mat.shader=preload("res://plateau/rideau.gdshader") if effet<0 else preload("res://plateau/ecume.gdshader")
	mat.set_shader_parameter("bruit",ambiance.bruit)
	mat.set_shader_parameter("largeur",largeur)
	mat.set_shader_parameter("site",site)
	if effet<0:
		mat.set_shader_parameter("duree",duree)
		mat.set_shader_parameter("vitesse",vitesse)
	else:
		mat.set_shader_parameter("effet",effet)
	# Le courant du bassin cède le premier plan aux gouttes et à l'embrun.
	mat.render_priority=1 if effet==0 else 3 if effet==3 else 2
	if site==0: mat.render_priority+=3
	if effet==8: mat.render_priority=6
	matieres.append(mat)
	return mat

func _monter(objet: GeometryInstance3D, mat: ShaderMaterial, marge: float) -> void:
	objet.material_override=mat
	objet.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	objet.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
	objet.extra_cull_margin=marge
	add_child(objet)

func _nappe(m: ShaderMaterial, couche: int) -> void:
	var grille:=SurfaceTool.new()
	grille.begin(Mesh.PRIMITIVE_TRIANGLES)
	var n:=28 if couche==0 else 14
	var longueur:=45 if arc else 28
	# La fine pellicule de l'amont pénètre progressivement dans le chenal.
	# Le premier rang est noyé, le déversoir de la terrasse reste inchangé.
	var amont:=0 if arc else 4
	for j in range(longueur+1+amont):
		var t:=float(j-amont)/longueur
		var instant:=t*duree
		var y:=-4.905*instant*instant if t>=.0 else -.252*smoothstep(.0,.143,-t)
		var z:=vitesse*instant
		for i in range(n+1):
			var u:=float(i)/n
			var x:=(u-.5)*largeur*(1.-.136*t+.143*t*t)
			if arc:
				# Élargissement progressif de l'éventail et dérive due au vent.
				x=x*(1.+.037*t)+derive*t*t
			if couche==1: x=x*.863-.107*largeur
			if couche==2: x=x*.779+.144*largeur
			var profondeur:float=[0.,.179,-.147][couche]+t*[0.,.713,-.827][couche]
			grille.set_uv(Vector2(u,t))
			grille.set_uv2(Vector2(couche*.38,0))
			grille.set_normal(Vector3(0.,vitesse,9.81*instant).normalized())
			grille.add_vertex(Vector3(x,y,z+profondeur))
	for j in range(longueur+amont):
		for i in range(n):
			var a:=j*(n+1)+i
			for index in [a,a+1,a+n+1,a+1,a+n+2,a+n+1]:
				grille.add_index(index)
	var obj:=MeshInstance3D.new()
	obj.mesh=grille.commit()
	_monter(obj,m,3.54)

func _plan(p: Vector3, dimensions: Vector2, effet: int) -> void:
	var obj:=MeshInstance3D.new()
	var surface:=QuadMesh.new()
	surface.size=dimensions
	obj.mesh=surface
	if effet!=3 and effet!=8: obj.rotation.x=-PI*.5
	obj.position=p
	_monter(obj,_matiere(effet),98. if effet==8 else (48. if effet==3 else 2.))

func _embruns(p: Vector3, effet: int) -> void:
	var mousse:=effet==1
	var groupe:=MultiMeshInstance3D.new()
	var m:=MultiMesh.new()
	m.transform_format=MultiMesh.TRANSFORM_3D
	m.use_custom_data=true
	var quad:=QuadMesh.new()
	quad.size=Vector2.ONE*(1.74 if mousse else 1.15)
	m.mesh=quad
	m.instance_count=(76 if mousse else 229) if arc else (112 if mousse else 312)
	var r:=RandomNumberGenerator.new()
	r.seed=151009+effet+739*site
	for i in m.instance_count:
		var q:=Vector3(largeur*(r.randf()-.5),r.randf()*.46,r.randf_range(-1.,1.42))
		m.set_instance_transform(i,Transform3D(Basis.IDENTITY,q))
		m.set_instance_custom_data(i,Color(r.randf(),r.randf(),r.randf(),r.randf()))
	groupe.multimesh=m
	groupe.position=p
	gerbes.append(groupe)
	_monter(groupe,_matiere(effet),9.)

func _canal(centre: Vector3) -> void:
	# La lame passe par-dessus le rebord cylindrique entre les deux bajoyers.
	# D'abord radiale, elle rejoint la conduite rectiligne sous les lanternes.
	var profil:=[[6.998,.419,.0],[7.328,.425,.17],[7.493,.396,.24],[7.615,.324,.37],
		[7.715,.221,.61],[7.794,.199,1.],[7.977,.21,.537],[8.216,.189,.15],
		[8.732,.189,.028],[10.507,.189,.0],[39.24,.189,.0],[43.,.189,.0],[48.,.189,.0],
		[52.,.189,.0],[56.98,.181,.0],[57.15,.18,.0]]
	var grille:=SurfaceTool.new()
	grille.begin(Mesh.PRIMITIVE_TRIANGLES)
	const N:=32
	for j in profil.size():
		var a:Array=profil[j]
		for i in N+1:
			var u:=float(i)/N
			var x:=(u-.5)*lerpf(4.79,largeur,smoothstep(39.24,56.98,float(a[0])))
			var z:=sqrt(a[0]*a[0]-x*x) if j<8 else float(a[0])
			grille.set_uv(Vector2(u,(z-6.375)/50.83))
			grille.set_uv2(Vector2(a[2],.0))
			grille.set_normal(Vector3.UP)
			grille.add_vertex(centre+Vector3(x,a[1],z))
		if j==0: continue
		for i in N:
			var p:=(j-1)*(N+1)+i
			for index in [p,p+1,p+N+1,p+1,p+N+2,p+N+1]:
				grille.add_index(index)
	var obj:=MeshInstance3D.new()
	obj.mesh=grille.commit()
	_monter(obj,_matiere(4),.15)

func _vasque() -> void:
	# Cotes locales de terrasses_blender.source, origine au déversoir.
	var centre:=Vector3(.0,-.18,26.76-83.78)
	_canal(centre)
	_plan(centre+Vector3.UP*.416,Vector2.ONE*14.19,5)
	var grille:=SurfaceTool.new()
	grille.begin(Mesh.PRIMITIVE_TRIANGLES)
	var t_fin:=(2.84+sqrt(2.84*2.84+19.62*(1.932-.417)))/9.81
	preload("res://plateau/jets.gd").couronne(grille,0,centre,8,PI/8.,1.46,1.932,4.1,2.84,t_fin,.093,.018)
	var obj:=MeshInstance3D.new()
	obj.mesh=grille.commit()
	_monter(obj,_matiere(6),.2)

func construire(d: Dictionary, ciel: Node3D, id: String) -> void:
	site=SAUTS[id]
	ambiance=ciel
	arc=d.arc
	largeur=d.largeur
	derive=float(d.get("derive",0.))
	vitesse=d.vitesse
	hauteur=d.y-d.bas
	duree=sqrt(2.*hauteur/9.81)
	avance=duree*vitesse
	origine=Vector3(d.origine[0],d.y,d.origine[1])
	position=origine
	rotation.y=-d.a
	var m:=_matiere(-1)
	for couche in 3: _nappe(m,couche)
	var pied:=Vector3(derive,-hauteur+.082,avance)
	_plan(pied,Vector2(79.,62.) if arc else Vector2(largeur+14.,14.1),0)
	_embruns(pied,1)
	_embruns(pied,2)
	if arc:
		_plan(pied+Vector3.UP*.012,Vector2(156.,51.),7)
		_plan(pied,Vector2(84.7,45.92),3)
		_plan(pied,Vector2(148.,47.),8)
		# Le canal part de la vasque sur la terrasse et rejoint le déversoir.
		_vasque()

func regler(o: Dictionary, qualite: int) -> void:
	for mat in matieres:
		mat.set_shader_parameter("limite",float(o.horizon))
		mat.set_shader_parameter("soleil",ambiance.soleil.global_basis.z)
		mat.set_shader_parameter("vent",o.vent)
		mat.set_shader_parameter("soir",o.soir)
	for groupe in gerbes:
		var m:=groupe.multimesh
		m.visible_instance_count=roundi(m.instance_count*[.42,.61,.79,.92,1.][qualite])
