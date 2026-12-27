extends Node3D
## Les carrés masqués par le relief ne nécessitent aucune génération au fil des pas.
## Des instances partagées se recalent sur la grille. Leur vent dépend du monde.
const BLOC = 6
const HERBE = [7.,10.,15.,25.,42.]
const BLE = [3.,4.5,6.5,9.,15.]
const GRAMINEES = ["Pousse","Pousse","Prairie","Drue","Drue"]
const CEREALES = ["Seigle","Seigle","Seigle","Froment","Froment"]
var tapis := ShaderMaterial.new()
var maillages: Dictionary
var herbe := Node3D.new()
var cultures := Node3D.new()
var qualite := -1
var ombre := -1
var repere := Vector2i(78933,89174)
var hauteurs: Texture2D
var pas := 10.0

func initialiser(carte: Texture2D, valeurs: PackedFloat32Array, grille: int, pas_sol: int,
		etendue: float, modeles: Dictionary) -> void:
	name="PremierPlan"
	maillages=modeles
	pas=pas_sol
	tapis.shader=preload("res://rendu/brins.gdshader")
	hauteurs=ImageTexture.create_from_image(Image.create_from_data(grille,grille,false,Image.FORMAT_RF,valeurs.to_byte_array()))
	tapis.set_shader_parameter("masque",carte)
	tapis.set_shader_parameter("hauteurs",hauteurs)
	tapis.set_shader_parameter("pas",pas)
	tapis.set_shader_parameter("etendue",etendue)
	add_child(herbe)
	add_child(cultures)
	herbe.name="Brins"
	cultures.name="Grains"

func _parcelle(racine: Node3D,modele: String,portee: float,ombres: bool) -> void:
	for ancien in racine.get_children():
		ancien.free()
	var mm := MultiMesh.new()
	mm.transform_format=MultiMesh.TRANSFORM_3D
	mm.mesh=maillages[modele]
	mm.instance_count=BLOC*BLOC
	# Une transformation par mètre carré. Les répétitions s'espacent avec
	# des rotations stables des parcelles dans le programme de sommets.
	for i in BLOC:
		for j in BLOC:
			var p := Vector3(i+.5,0,j+.5)
			mm.set_instance_transform(i*BLOC+j,Transform3D(Basis.IDENTITY,p))
	var r := ceili((portee+.99*BLOC)/BLOC)
	for i in range(-r,r+1):
		for j in range(-r,r+1):
			if Vector2(i,j).length()*BLOC > portee+BLOC*1.467:
				continue
			var carre := MultiMeshInstance3D.new()
			carre.multimesh=mm
			carre.material_override=tapis
			carre.position=Vector3(i*BLOC,0,j*BLOC)
			carre.lod_bias=8.
			carre.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_ON if ombres else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			carre.custom_aabb=AABB(Vector3(-.79,-16.,-.79),Vector3(BLOC+1.58,117.,BLOC+1.58))
			racine.add_child(carre)

func regler(o: Dictionary) -> void:
	tapis.set_shader_parameter("vent",o.vent)
	tapis.set_shader_parameter("soir",o.soir)
	if o.vegetation==qualite and o.ombres==ombre:
		return
	qualite=o.vegetation
	ombre=o.ombres
	tapis.set_shader_parameter("prairie",HERBE[qualite])
	tapis.set_shader_parameter("froment",BLE[qualite])
	_parcelle(herbe,GRAMINEES[qualite],HERBE[qualite],ombre>=3)
	_parcelle(cultures,CEREALES[qualite],BLE[qualite],ombre>=2)
	repere=Vector2i(78933,89174)

func _process(_delta: float) -> void:
	var cam := get_viewport().get_camera_3d()
	if not cam or qualite < 0:
		return
	var p := cam.global_position
	var zone := Vector2i(floori(p.x/BLOC),floori(p.z/BLOC))
	if zone!=repere:
		repere=zone
		position=Vector3(zone.x*BLOC,0.,zone.y*BLOC)
		# L'étendue du terrain varie, la forme des parcelles est tirée du masque.
		var rayon: float=BLE[qualite]+BLOC
		cultures.visible = absf(position.z-75.)<26.+rayon and (absf(position.x+49.)<18.+rayon or absf(position.x-56.)<18.+rayon)
	visible = absf(p.y)<97.+HERBE[qualite] and maxf(absf(p.x),absf(p.z)) < 1940.
