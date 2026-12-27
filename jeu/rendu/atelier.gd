extends Node3D
## Le fichier de l'atelier associe des pièces réutilisables à un bâtiment ou un lieu.
## Le tampon 3×4 + teinte RGBA + variables RGBA reste dans le repère du terrain.

const OCTETS := 20*4
var groupes: Array[MultiMeshInstance3D] = []
var compte: Dictionary = {}

func disposer(modeles: Dictionary, lots: Array) -> void:
	name="Pieces"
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
		groupe.set_meta("famille",lot.famille)
		groupes.append(groupe)
		compte[lot.famille]=int(compte.get(lot.famille,0))+total
		add_child(groupe)
	assert(fin==brut.size())

func regler(o: Dictionary) -> void:
	var q:=int(o.qualite)
	for m in groupes:
		var type:String=m.get_meta("famille")
		var d:float=[24.,35.,54.,93.,157.][q]
		if type=="crete":
			d*=1.315
		if type=="paille":
			d=[8.,13.,24.,47.,81.][q]
		if type=="marche":
			d=[18.,24.,37.,55.,91.][q]
		m.visible=q>0 or type not in ["toit","paille"]
		m.visibility_range_end=minf(d,float(o.horizon)+8.)
		m.visibility_range_end_margin=minf(d*.096,5.)
		m.lod_bias=[.6,.79,1.08,1.47,2.38][q]
		m.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_ON if o.ombres>=3 or (type=="marche" and o.ombres>=1) or (type=="crete" and o.ombres>0) else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
