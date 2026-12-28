extends Node3D

const Portees = preload("res://rendu/portees.gd")
## Le fichier de l'atelier associe des pièces réutilisables à un bâtiment ou un lieu.
## Le tampon 3×4 + teinte RGBA + variables RGBA reste dans le repère du terrain.

const OCTETS := 20*4
var groupes: Array[MultiMeshInstance3D] = []
var catalogue: Array[Dictionary] = []
var depose := 0
var lecture: FileAccess
var compte: Dictionary = {}
var ramures: Dictionary = {}
var place: Dictionary = {}
var fleurs:=ShaderMaterial.new()
var petales:=ShaderMaterial.new()
var jardins:=ShaderMaterial.new()
var massif:=ShaderMaterial.new()
var suspensions:=ShaderMaterial.new()
var buissons:=ShaderMaterial.new()
var guirlandes:=ShaderMaterial.new()

static func pose(table: PackedFloat32Array,k: int) -> Transform3D:
	# La disposition 3×4 est commune au tampon des pièces et aux rameaux.
	return Transform3D(Basis(Vector3(table[k],table[k+4],table[k+8]),
		Vector3(table[k+1],table[k+5],table[k+9]),
		Vector3(table[k+2],table[k+6],table[k+10])),
		Vector3(table[k+3],table[k+7],table[k+11]))

func disposer(modeles: Dictionary, lots: Array) -> void:
	name="Pieces"
	fleurs.shader=preload("res://rendu/petales.gdshader")
	jardins.shader=preload("res://rendu/fleurs.gdshader")
	massif.shader=preload("res://rendu/botanique.gdshader")
	suspensions.shader=massif.shader
	suspensions.set_shader_parameter("grimpante",true)
	buissons.shader=preload("res://rendu/rameau.gdshader")
	guirlandes.shader=buissons.shader
	guirlandes.set_shader_parameter("grimpante",true)
	petales.shader=fleurs.shader
	petales.set_shader_parameter("chute",true)
	var brut:=FileAccess.get_file_as_bytes("res://monde/pieces.bin")
	var fin:=0
	for lot in lots:
		var debut:=int(lot.debut)
		var total:=int(lot.nombre)
		assert(debut==fin and brut.size()>=debut+total*OCTETS)
		fin=debut+total*OCTETS
		var table:=brut.slice(debut,fin).to_float32_array()
		if lot.famille=="ramure":
			ramures[lot.lieu]=[lot.modele,table]
			compte["ramure"]=int(compte.get("ramure",0))+total
			continue
		catalogue.append(lot)
		if lot.famille=="arbre":
			place[lot.modele]=pose(table,0)
		compte[lot.famille]=int(compte.get(lot.famille,0))+total
		_groupe(modeles,lot,table)
	depose=catalogue.size()
	assert(fin==brut.size())

func _groupe(modeles: Dictionary, lot: Dictionary, table: PackedFloat32Array) -> void:
	var mm:=MultiMesh.new()
	mm.transform_format=MultiMesh.TRANSFORM_3D
	mm.mesh=modeles[lot.modele]
	mm.use_colors=true
	mm.use_custom_data=true
	mm.instance_count=int(lot.nombre)
	mm.buffer=table
	var groupe:=MultiMeshInstance3D.new()
	groupe.name=lot.lieu+"_"+lot.modele
	groupe.multimesh=mm
	groupe.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
	if lot.famille in ["chute","floraison","jonchee"]:
		groupe.material_override=petales if lot.famille=="chute" else fleurs
		groupe.extra_cull_margin=10.2 if lot.famille=="chute" else .21
	if lot.famille in ["fleurs","rose"]:
		groupe.material_override=jardins
		groupe.extra_cull_margin=.213
	if lot.famille=="arbrisseau":
		groupe.material_override=massif
		groupe.extra_cull_margin=.17
	if lot.famille=="plantation":
		var loin:=MultiMeshInstance3D.new()
		loin.multimesh=mm.duplicate()
		loin.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
		loin.multimesh.mesh=modeles[lot.modele+"Loin"]
		var grimpe: bool=lot.modele in ["BotaGlycine","BotaLierre"]
		groupe.material_override=suspensions if grimpe else massif
		loin.material_override=guirlandes if grimpe else buissons
		var volume:=mm.get_aabb().merge(loin.multimesh.get_aabb())
		for plante in [groupe,loin]:
			plante.extra_cull_margin=.164
			plante.custom_aabb=volume
		loin.name=groupe.name+"_Loin"
		loin.set_meta("famille","plantation_loin")
		groupes.append(loin)
		add_child(loin)
	groupe.set_meta("famille",lot.famille)
	groupes.append(groupe)
	add_child(groupe)

# Conserver l’index de chaque pièce et les shaders communs. Les tableaux de
# transformations du village sortent avec leur MultiMesh.
func retirer(fin_us: int) -> bool:
	lecture=null
	depose=0
	while not groupes.is_empty():
		var groupe:MultiMeshInstance3D=groupes.pop_back()
		groupe.free()
		if fin_us and Time.get_ticks_usec()>=fin_us: return false
	return true

func restaurer(modeles: Dictionary, o: Dictionary, fin_us: int) -> bool:
	if depose==0 and not groupes.is_empty() and not retirer(fin_us): return false
	if lecture==null:
		lecture=FileAccess.open("res://monde/pieces.bin",FileAccess.READ)
		if lecture==null:
			push_error("Fichier de pièces du village indisponible")
			return false
	var debut:=groupes.size()
	while depose<catalogue.size():
		var lot:Dictionary=catalogue[depose]
		if lecture.get_position()!=int(lot.debut): lecture.seek(int(lot.debut))
		var table:=lecture.get_buffer(int(lot.nombre)*OCTETS).to_float32_array()
		_groupe(modeles,lot,table)
		depose+=1
		if fin_us and Time.get_ticks_usec()>=fin_us: break
	regler(o,debut)
	if depose<catalogue.size(): return false
	lecture=null
	return true

func regler(o: Dictionary, debut := 0) -> void:
	var q:=Portees.niveau(o)
	var detail:=Portees.detail(o)
	for materiau in [fleurs,petales,jardins,massif,suspensions,buissons,guirlandes]:
		if materiau in [massif,suspensions,buissons,guirlandes]:
			materiau.set_shader_parameter("limite",float(o.horizon))
		materiau.set_shader_parameter("vent",o.vent)
		materiau.set_shader_parameter("soir",o.soir)
	for i in range(debut,groupes.size()):
		var m:=groupes[i]
		var type:String=m.get_meta("famille")
		var d:float=[24.,35.,54.,93.,157.][q]
		if type=="crete":
			d*=1.315
		if type=="paille":
			d=[8.,13.,24.,47.,81.][q]
		if type=="rue":
			d=[8.,12.,18.,25.,44.][q]
		if type=="fenetre":
			d=[46.,59.,82.,136.,210.][q]
		if type=="vaisselle":
			d=[11.,17.,24.,47.,82.][q]
		if type in ["recolte","bucher"]:
			d=[42.,53.,76.,105.,155.][q]
		if type=="pommes":
			d=[15.,22.,33.,54.,93.][q]
		if type=="pierres":
			d=[66.,88.,117.,158.,229.][q]
		if type=="arbrisseau":
			d=[18.,27.,36.,54.,99.][q]
		if type in ["fleurs","rose"]:
			d=[13.,22.,32.,51.,94.][q]
			var ratio:float=[.21,.38,.67,.91,1.][q]
			m.multimesh.visible_instance_count=ceili(m.multimesh.instance_count*ratio)
		var marge:=.0
		if detail>0.:
			# La plage est comptée depuis le centre du lot, pas sa première pièce.
			var borne:=m.custom_aabb if m.custom_aabb.has_volume() else m.multimesh.get_aabb()
			marge=borne.size.length()*.5+5.
		var massif_longe:=type=="plantation_loin"
		var massif_fin:=type=="plantation"
		if massif_longe or massif_fin:
			var portee:=maxf([4.9,6.6,8.3,15.,26.][q],detail+marge)
			m.visibility_range_begin=portee if massif_longe else 0.
			d=[26.,34.,42.,79.,142.][q] if massif_longe else portee
		if type=="fanal":
			d=[80.,95.,127.,178.,234.][q]
		if type=="arbre":
			d=minf(510.,float(o.horizon)+8.)
		if type=="marche":
			d=[18.,24.,37.,55.,91.][q]
		m.visible=detail>0. or q>0 or type not in ["toit","paille","rue"]
		if type in ["chute","floraison","jonchee"]:
			var projection:float=[.17,.31,.604,.873,1.][q]
			m.multimesh.visible_instance_count=ceili(m.multimesh.instance_count*projection)
			if type=="chute": m.visible=o.vent>.05
			d*=.787
		if detail>0.:
			d=maxf(d,detail+marge)
			if massif_longe: d=maxf(d,m.visibility_range_begin+31.)
		m.visibility_range_end=Portees.fin_visible(minf(d,float(o.horizon)+8.+marge))
		if massif_longe and detail>=float(o.horizon): m.visible=false
		m.visibility_range_end_margin=minf(d*.096,5.)
		if massif_longe or massif_fin:
			m.visibility_range_begin_margin=.0
			m.visibility_range_end_margin=.0
		m.lod_bias=[.6,.79,1.08,1.47,2.38][q]
		if massif_longe or massif_fin:
			m.lod_bias=[.267,.362,.561,1.14,2.4][q]
		var ombre:bool=(o.ombres>=3 or (type in ["marche","crete","arbre","recolte","bucher","pierres","vaisselle","fenetre"] and o.ombres>0)) and type not in ["rue","chute","floraison","jonchee"]
		if massif_longe or massif_fin: ombre=(massif_fin and o.ombres>=2) or o.ombres>=4
		m.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_ON if ombre else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
