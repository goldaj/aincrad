extends Node3D
## Le fichier de l'atelier associe des pièces réutilisables à un bâtiment ou un lieu.
## Le tampon 3×4 + teinte RGBA + variables RGBA reste dans le repère du terrain.

const OCTETS := 20*4
var groupes: Array[MultiMeshInstance3D] = []
var compte: Dictionary = {}
var fleurs:=ShaderMaterial.new()
var petales:=ShaderMaterial.new()
var jardins:=ShaderMaterial.new()

func disposer(modeles: Dictionary, lots: Array) -> void:
	name="Pieces"
	fleurs.shader=preload("res://rendu/petales.gdshader")
	jardins.shader=preload("res://rendu/fleurs.gdshader")
	petales.shader=fleurs.shader
	petales.set_shader_parameter("chute",true)
	var brut:=FileAccess.get_file_as_bytes("res://monde/pieces.bin")
	var fin:=0
	for lot in lots:
		var debut:=int(lot.debut)
		var total:=int(lot.nombre)
		assert(debut==fin and brut.size()>=debut+total*OCTETS)
		fin=debut+total*OCTETS
		var mm:=MultiMesh.new()
		mm.transform_format=MultiMesh.TRANSFORM_3D
		mm.mesh=modeles[lot.modele]
		mm.use_colors=true
		mm.use_custom_data=true
		mm.instance_count=total
		mm.buffer=brut.slice(debut,fin).to_float32_array()
		var groupe:=MultiMeshInstance3D.new()
		groupe.name=lot.lieu+"_"+lot.modele
		groupe.multimesh=mm
		if lot.famille in ["chute","floraison","jonchee"]:
			groupe.material_override=petales if lot.famille=="chute" else fleurs
			groupe.extra_cull_margin=10.2 if lot.famille=="chute" else .21
		if lot.famille in ["fleurs","rose"]:
			groupe.material_override=jardins
			groupe.extra_cull_margin=.213
		groupe.set_meta("famille",lot.famille)
		groupes.append(groupe)
		compte[lot.famille]=int(compte.get(lot.famille,0))+total
		add_child(groupe)
	assert(fin==brut.size())

func regler(o: Dictionary) -> void:
	var q:=int(o.qualite)
	for materiau in [fleurs,petales,jardins]:
		materiau.set_shader_parameter("vent",o.vent)
		materiau.set_shader_parameter("soir",o.soir)
	for m in groupes:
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
			d=[38.,51.,72.,103.,143.][q]
		if type in ["fleurs","rose"]:
			d=[13.,22.,32.,51.,94.][q]
			var ratio:float=[.21,.38,.67,.91,1.][q]
			m.multimesh.visible_instance_count=ceili(m.multimesh.instance_count*ratio)
		if type=="fanal":
			d=[80.,95.,127.,178.,234.][q]
		if type=="arbre":
			d=minf(510.,float(o.horizon)+8.)
		if type=="marche":
			d=[18.,24.,37.,55.,91.][q]
		m.visible=q>0 or type not in ["toit","paille","rue"]
		if type in ["chute","floraison","jonchee"]:
			var projection:float=[.17,.31,.604,.873,1.][q]
			m.multimesh.visible_instance_count=ceili(m.multimesh.instance_count*projection)
			if type=="chute": m.visible=o.vent>.05
			d*=.787
		m.visibility_range_end=minf(d,float(o.horizon)+8.)
		m.visibility_range_end_margin=minf(d*.096,5.)
		m.lod_bias=[.6,.79,1.08,1.47,2.38][q]
		var ombre:bool=(o.ombres>=3 or (type in ["marche","crete","arbre","recolte","bucher","pierres","vaisselle","fenetre"] and o.ombres>0)) and type not in ["rue","chute","floraison","jonchee"]
		m.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_ON if ombre else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
