extends Node3D

const Portees = preload("res://rendu/portees.gd")
## Les carrés masqués par le relief ne nécessitent aucune génération au fil des pas.
## Des instances partagées se recalent sur la grille. Leur vent dépend du monde.
const BLOC = 6
const SECTION = 3
const LIMITE_VILLAGE = 335.
# Jusqu’à deux crans de détail sur PC, les lots mobiles couvrent toute la
# portée pour un coût inférieur à l’installation des parcelles du village.
const MOBILE = 20.
const LOT_HERBE = 18
const LOT_BLE = 6
var plein_detail:=.0
const VUE_GRAIN = [0., 0., 2.25, 3.34, 4.65]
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
var relief: PackedFloat32Array
var cote := 0
var champs := []
var courant: MultiMesh
var minutieux: MultiMesh
var repere_grain := Vector2i(78933,89174)

func initialiser(carte: Texture2D, valeurs: PackedFloat32Array, grille: int, pas_sol: int,
		etendue: float, modeles: Dictionary, parcelles: Array, traces: Texture2D, village: RefCounted) -> void:
	name="PremierPlan"
	maillages=modeles
	pas=pas_sol
	relief=valeurs
	cote=grille
	tapis.shader=preload("res://rendu/brins.gdshader")
	hauteurs=ImageTexture.create_from_image(Image.create_from_data(grille,grille,false,Image.FORMAT_RF,valeurs.to_byte_array()))
	tapis.set_shader_parameter("terroir",village.texture)
	tapis.set_shader_parameter("intervalle",village.pas)
	tapis.set_shader_parameter("masque",carte)
	tapis.set_shader_parameter("passage",traces)
	for champ in parcelles:
		if champ[5]:
			champs.append([Vector2(champ[0],champ[1]),Vector2(champ[2],champ[3])*.5,float(champ[4])])
	tapis.set_shader_parameter("hauteurs",hauteurs)
	tapis.set_shader_parameter("pas",pas)
	tapis.set_shader_parameter("etendue",etendue)
	add_child(herbe)
	add_child(cultures)
	herbe.name="Brins"
	cultures.name="Grains"

func _pieds(modele: String, taille: int, emplacements: Array[Vector2i]=[]) -> MultiMesh:
	var mm := MultiMesh.new()
	mm.transform_format=MultiMesh.TRANSFORM_3D
	mm.mesh=maillages[modele]
	# Une transformation par mètre carré. Le programme des sommets tire la
	# rotation du carré de sa position absolue, jamais de son rang dans le lot.
	if emplacements.is_empty():
		for i in taille:
			for j in taille: emplacements.append(Vector2i(i,j))
	mm.instance_count=emplacements.size()
	for i in emplacements.size():
		var p := Vector3(emplacements[i].x+.5,0,emplacements[i].y+.5)
		mm.set_instance_transform(i,Transform3D(Basis.IDENTITY,p))
	return mm

func _parcelle(racine: Node3D,modele: String,portee: float,ombres: bool) -> void:
	for ancien in racine.get_children():
		ancien.free()
	var taille := SECTION if racine==cultures else BLOC
	var mm:=_pieds(modele,taille)
	if racine==cultures:
		courant=mm
		minutieux=_pieds(modele+"Mur",taille)
	var r := ceili((portee+.99*taille)/taille)
	for i in range(-r,r+1):
		for j in range(-r,r+1):
			var pieds:=mm
			if racine==herbe:
				# Distance minimale entre le mètre carré du regard et celui de
				# chaque touffe. Les bords de la couronne ont un lot partiel.
				var semis: Array[Vector2i]=[]
				for x in taille:
					for z in taille:
						var dx:=maxi(0,absi(i*taille+x)-1)
						var dz:=maxi(0,absi(j*taille+z)-1)
						if dx*dx+dz*dz<=portee*portee: semis.append(Vector2i(x,z))
				if semis.is_empty(): continue
				if semis.size()!=taille*taille: pieds=_pieds(modele,taille,semis)
			elif Vector2(i,j).length()*taille > portee+taille*1.467:
				continue
			var carre := MultiMeshInstance3D.new()
			carre.multimesh=pieds
			carre.material_override=tapis
			carre.position=Vector3(i*taille,0,j*taille)
			carre.lod_bias=8.
			carre.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_ON if ombres else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			racine.add_child(carre)

# Sur une grande portée, le nombre de carreaux dépend de l’emprise réelle
# des cultures, jamais de la taille du disque de visibilité. Un seul tampon
# par géométrie, déplacé avec le nœud. Les carreaux restent immobiles.
func _parcelle_etendue(racine: Node3D, ble: bool) -> void:
	for ancien in racine.get_children(): ancien.free()
	racine.position=Vector3.ZERO
	racine.visible=true
	var taille:=LOT_BLE if ble else LOT_HERBE
	var pieds:=_pieds("FromentMur" if ble else "Drue",taille)
	var cadre:=ceili(LIMITE_VILLAGE/taille)
	for i in range(-cadre,cadre):
		for j in range(-cadre,cadre):
			var centre:=Vector2(i+.5,j+.5)*taille
			if centre.length()>LIMITE_VILLAGE+taille*.708: continue
			if ble and not _dans_les_bles(centre,taille*.708+.64): continue
			var carre:=MultiMeshInstance3D.new()
			carre.multimesh=pieds
			carre.material_override=tapis
			carre.position=Vector3(i*taille,0,j*taille)
			carre.lod_bias=8.
			carre.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_ON if ombre>=3 else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			carre.visibility_range_end=Portees.fin_visible(plein_detail+(BLE[qualite] if ble else HERBE[qualite])+taille*.708+4.)
			racine.add_child(carre)
			_borne(carre,ble)

func retirer() -> void:
	for racine in [herbe,cultures]:
		for carre in racine.get_children(): carre.free()
	courant=null
	minutieux=null
	qualite=-1
	plein_detail=0.
	visible=false

func regler(o: Dictionary) -> void:
	tapis.set_shader_parameter("vent",o.vent)
	tapis.set_shader_parameter("soir",o.soir)
	var demande:=Portees.detail(o)
	if o.vegetation==qualite and o.ombres==ombre and demande==plein_detail:
		return
	var actualiser:bool=plein_detail>MOBILE and demande>MOBILE and o.vegetation==qualite and o.ombres==ombre
	plein_detail=demande
	tapis.set_shader_parameter("plein_detail",Portees.portee_shader(plein_detail))
	qualite=o.vegetation
	ombre=o.ombres
	tapis.set_shader_parameter("prairie",HERBE[qualite])
	tapis.set_shader_parameter("froment",BLE[qualite])
	if actualiser:
		for carre in herbe.get_children(): carre.visibility_range_end=Portees.fin_visible(plein_detail+HERBE[qualite]+LOT_HERBE*.708+4.)
		for carre in cultures.get_children(): carre.visibility_range_end=Portees.fin_visible(plein_detail+BLE[qualite]+LOT_BLE*.708+4.)
	elif plein_detail>MOBILE:
		_parcelle_etendue(herbe,false)
		_parcelle_etendue(cultures,true)
	else:
		_parcelle(herbe,"Drue" if plein_detail>0. else GRAMINEES[qualite],HERBE[qualite]+plein_detail,ombre>=3)
		_parcelle(cultures,"Froment" if plein_detail>0. else CEREALES[qualite],BLE[qualite]+plein_detail,ombre>=3)
	repere=Vector2i(78933,89174)
	repere_grain=repere

func _borne(carre: MultiMeshInstance3D, ble:bool) -> void:
	# La surface linéaire par triangle reste dans l’enveloppe de ses quatre nœuds.
	# Évaluer seulement quand la grille suit le promeneur, jamais sur chaque brin.
	var o := carre.global_position
	var largeur := SECTION if ble else BLOC
	if plein_detail>MOBILE: largeur=LOT_BLE if ble else LOT_HERBE
	var milieu := (cote-1)*.5
	var x0:=clampi(floori((o.x-.11)/pas+milieu),0,cote-2)
	var z0:=clampi(floori((o.z-.11)/pas+milieu),0,cote-2)
	var x1:=clampi(ceili((o.x+largeur+.11)/pas+milieu),x0+1,cote-1)
	var z1:=clampi(ceili((o.z+largeur+.11)/pas+milieu),z0+1,cote-1)
	var bas:=INF
	var haut:=-INF
	for z in range(z0,z1+1):
		for x in range(x0,x1+1):
			var h:=relief[z*cote+x]
			bas=minf(bas,h)
			haut=maxf(haut,h)
	if maxf(absf(o.x),absf(o.z))<maxi(170,160+largeur):
		bas-=1.13
		haut+=1.13
	var taille:=2.04 if ble else 1.07
	carre.custom_aabb=AABB(Vector3(-1.,bas-.17,-1.),Vector3(largeur+2.,haut-bas+taille,largeur+2.))

func _process(_delta: float) -> void:
	var cam := get_viewport().get_camera_3d()
	if not cam or qualite < 0:
		return
	var p := cam.global_position
	if plein_detail>MOBILE:
		visible=true
		return
	visible = absf(p.y)<97.+HERBE[qualite]+plein_detail and Vector2(p.x,p.z).length()<LIMITE_VILLAGE+HERBE[qualite]+plein_detail+3.
	if not visible: return
	var zone := Vector2i(floori(p.x),floori(p.z))
	if zone!=repere:
		repere=zone
		herbe.position=Vector3(zone.x,0.,zone.y)
		# L'étendue du terrain varie, la forme des parcelles est tirée du masque.
		for carre in herbe.get_children(): _borne(carre,false)
	var grain := Vector2i(floori(p.x/SECTION),floori(p.z/SECTION))
	if grain!=repere_grain:
		repere_grain=grain
		var point := (Vector2(grain)+Vector2(.5,.5))*SECTION
		cultures.global_position=Vector3(grain.x*SECTION,0.,grain.y*SECTION)
		cultures.visible = _dans_les_bles(point,BLE[qualite]+plein_detail+SECTION*1.48)
		if cultures.visible:
			for carre in cultures.get_children():
				var centre: Vector2 = point + Vector2(carre.position.x,carre.position.z)
				carre.visible = _dans_les_bles(centre,SECTION*.708+.64)
				if not carre.visible: continue
				var proche: bool=plein_detail>0. or (VUE_GRAIN[qualite]>.0 and point.distance_to(centre)<VUE_GRAIN[qualite]+SECTION*.708)
				carre.multimesh=minutieux if proche else courant
				_borne(carre,true)

func _dans_les_bles(point: Vector2, marge: float) -> bool:
	for champ in champs:
		var q: Vector2=(point-champ[0]).rotated(-champ[2]).abs()-champ[1]
		if q.x<marge and q.y<marge:
			return true
	return false

func passage(pied: Vector3, direction: Vector3) -> void:
	tapis.set_shader_parameter("pas_joueur",Vector4(pied.x,pied.y,pied.z,.563))
	tapis.set_shader_parameter("sillage",Vector2(direction.x,direction.z).limit_length(6.)*.096)
