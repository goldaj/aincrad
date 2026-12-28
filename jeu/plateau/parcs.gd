extends "res://plateau/sites.gd"
## Les portiques restent traversables. Les vasques conservent une empreinte
## pleine au sol sous l'eau, y compris si l'on essaie d'y redescendre en vol.
const Jets = preload("res://plateau/jets.gd")
const NAPPE := .429
var vasques: Array[Dictionary] = []
var eaux: Dictionary = {}
var options: Dictionary

func initialiser(lieu: Node3D) -> void:
	name="Parcs"
	monde=lieu
	dossier="res://art/parcs/"
	_pierre()
	var registre:Dictionary=monde._json("parcs")
	if registre.get("format","")!="aincrad.parcs/1":
		_erreur("index des jardins de la Cité")
		return
	for id:String in registre.sites:
		var d:Dictionary=registre.sites[id]
		d.id=id
		d.centre=Vector2(d.centre[0],d.centre[1])
		d.position=Vector3(d.centre.x,d.y,d.centre.y)
		liste.append(d)
		if d.genre=="vasque": vasques.append(d)

func _plein(bord: StaticBody3D, base: Vector3, cap: float, taille: Vector3) -> void:
	var forme:=BoxShape3D.new()
	forme.size=taille+Vector3.UP*.135
	monde._forme(bord,base+Vector3.UP*(taille.y*.5-.0675),forme,cap)

func _interieur_cour(d: Dictionary, b: Node3D) -> void:
	# La silhouette à triangles arrête une approche depuis la rue. Un
	# volume plein empêche G de déposer le marcheur entre ses faces.
	var corps:StaticBody3D=monde._obstacle("Cour")
	monde._cylindre(corps,Vector3.UP*.308,3.226,.919)
	monde._cylindre(corps,Vector3.UP*.011,3.87,.184)
	for c:Array in d.caisses:
		_plein(corps,Vector3(c[0],c[1],c[2]),c[3],Vector3(c[4],c[6],c[5]))
	for passage:Array in d.passages:
		var centre:=Vector3(passage[0],passage[1],passage[2])
		var cap:float=passage[3]
		var axe:=Vector3(cos(cap),0.,sin(cap))
		var sens:=Vector3(-sin(cap),0.,cos(cap))
		for k in [-1,1]:
			var p:Vector3=centre+axe*(k*passage[6])
			var longueur:float=passage[4] if passage[4]>=2. else .0
			var fin:float=passage[5]
			_plein(corps,p,cap,Vector3(1.279,passage[7],1.309))
			_plein(corps,p+sens*((fin-longueur)*.5),cap,Vector3(.621,passage[7]-.86,fin+longueur))
			for l in [-longueur,fin]:
				if l!=.0: _plein(corps,p+sens*l,cap,Vector3(.95,passage[7]-.62,.955))
	for mur:Array in d.retours:
		var a:float=mur[3]
		var depart:=Vector3(mur[0],mur[1],mur[2])
		var delta:Vector3=Vector3(-sin(a),0.,cos(a))*mur[4]
		_plein(corps,depart+delta*.5,a,Vector3(.621,mur[5],mur[4]))
		_plein(corps,depart+delta,a,Vector3(.95,mur[5],.955))
	b.add_child(corps)

func _completer_appui(d: Dictionary, b: Node3D) -> void:
	if d.genre=="cour":
		_interieur_cour(d,b)
		return
	if d.genre=="halte":
		var base:StaticBody3D=monde._obstacle("Jardinieres")
		for c:Array in d.bacs:
			_plein(base,Vector3(c[0],c[1],c[2]),0.,Vector3(c[3]-.084,c[5],c[4]-.084))
		b.add_child(base)
		return
	if d.genre!="vasque": return
	var bord:=StaticBody3D.new()
	bord.name="Vasque"
	bord.collision_layer=2
	bord.collision_mask=0
	monde._cylindre(bord,Vector3.UP*.243,d.bassin+.866,.94)
	b.add_child(bord)

func _habiller(_d: Dictionary, obj: MeshInstance3D) -> void:
	obj.material_override=monde.enduit

func _onde(racine: Node3D, maille: Mesh, effet: Shader) -> ShaderMaterial:
	var surface:=MeshInstance3D.new()
	var mat:=ShaderMaterial.new()
	mat.shader=effet
	mat.set_shader_parameter("bruit",monde.ambiance.bruit)
	surface.mesh=maille
	surface.material_override=mat
	surface.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
	surface.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	racine.add_child(surface)
	return mat

func _couronnes(d: Dictionary) -> Node3D:
	var effet:=Node3D.new()
	effet.position=d.position+Vector3.UP*NAPPE
	effet.name="Eau_"+str(d.id)
	var base:=PlaneMesh.new()
	base.size=Vector2.ONE*(d.bassin*2.+.24)
	var bord:=_onde(effet,base,preload("res://plateau/bassin.gdshader"))
	bord.set_shader_parameter("rayon",d.bassin)
	bord.set_shader_parameter("filets",float(d.jets[0][3]))
	var grille:=SurfaceTool.new()
	grille.begin(Mesh.PRIMITIVE_TRIANGLES)
	var indice:=0
	for ligne:Array in d.jets:
		var h:float=ligne[1]-NAPPE
		var vy:float=ligne[4]
		var t:float=(vy+sqrt(vy*vy+19.62*h))/9.81
		var vx:float=(ligne[2]-ligne[0])/t
		indice=Jets.couronne(grille,indice,Vector3.ZERO,ligne[3],ligne[6],
				ligne[0],h,vx,vy,t,ligne[5],.022/t)
	var jets:=_onde(effet,grille.commit(),preload("res://plateau/ecume.gdshader"))
	jets.set_shader_parameter("effet",6)
	jets.render_priority=3
	add_child(effet)
	_lumiere(effet)
	return effet

func _lumiere(effet: Node3D) -> void:
	for couche:MeshInstance3D in effet.get_children():
		var mat:ShaderMaterial=couche.material_override
		mat.set_shader_parameter("limite",horizon)
		mat.set_shader_parameter("soleil",monde.ambiance.soleil.global_basis.z)
		mat.set_shader_parameter("soir",options.soir)

func regler(o: Dictionary) -> void:
	super.regler(o)
	options=o
	for eau:Node3D in eaux.values(): _lumiere(eau)

func suivre(oeil: Vector3, pied: Vector3, force:=false) -> void:
	super.suivre(oeil,pied,force)
	for d in vasques:
		var distance:float=oeil.distance_to(d.position)-d.bassin
		if objets.has(d.id) and distance<detail+12. and not eaux.has(d.id):
			eaux[d.id]=_couronnes(d)
		elif (not objets.has(d.id) or distance>detail+51.) and eaux.has(d.id):
			eaux[d.id].queue_free()
			eaux.erase(d.id)

func bilan() -> Dictionary:
	var chiffres:=super.bilan()
	chiffres.vasques=eaux.size()
	return chiffres
