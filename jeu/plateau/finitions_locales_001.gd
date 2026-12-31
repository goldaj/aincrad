extends RefCounted
## Option locale à des séries de métier dans une maison ordinaire. Aucun effet sans déclaration.
const COUCHES := [0,2,3,4,5,8,9,20,21,22,23,25,42,43,44]
const CHAMPS := ["couche","echelle_uv","albedo","rugosite","relief","variation"]
const DETAIL := "res://plateau/interieurs_001_detail.gdshader"

static func borne(v:Variant,lo:float,hi:float) -> bool:
	return (v is float or v is int) and is_finite(float(v)) and float(v)>=lo and float(v)<=hi

static func valide(d:Dictionary,banque:Dictionary) -> bool:
	if not d.has("finitions_locales"): return true
	if int(d.get("id",0))<100000 or int(d.get("id",0))>=400000: return false
	var fs:Variant=d.finitions_locales
	var series:Variant=d.get("series",{})
	if not fs is Dictionary or not series is Dictionary or fs.is_empty() or fs.size()>64: return false
	for nom:Variant in fs:
		if not nom is String or nom.is_empty() or nom.begins_with("Appuis") or nom.begins_with("Issues") or nom.begins_with("Vitraux") or nom.begins_with("Voiles"): return false
		if not banque.has(nom) or not series.has(nom): return false
		var f:Variant=fs[nom]
		if not f is Dictionary or f.size()!=CHAMPS.size() or not f.has_all(CHAMPS): return false
		if not borne(f.couche,0.,44.) or float(f.couche)!=floorf(float(f.couche)) or not COUCHES.has(int(f.couche)):return false
		if not f.echelle_uv is Array or f.echelle_uv.size()!=2 or not borne(f.echelle_uv[0],.25,16.) or not borne(f.echelle_uv[1],.25,16.):return false
		if not borne(f.albedo,.0,.25) or not borne(f.rugosite,-.25,.25) or not borne(f.relief,.0,.03) or not borne(f.variation,.0,1.):return false
	return true

static func appliquer(objet:MeshInstance3D, d:Dictionary, nom:String, i:int) -> void:
	var f:Dictionary=d.get("finitions_locales",{}).get(nom,{})
	if f.is_empty(): return
	objet.set_instance_shader_parameter("fini_param",Vector4(f.echelle_uv[0],f.echelle_uv[1],f.albedo,f.rugosite))
	objet.set_instance_shader_parameter("fini_detail",Vector4(float(f.couche),f.relief,fposmod(float(f.variation)+float(i)*.61803398875,1.),1.))
