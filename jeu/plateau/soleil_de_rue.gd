extends RefCounted
## Matériaux peints des rues du 001. Chaque champ de hauteur est local à
## la géométrie qu'il accompagne et se libère avec la banque correspondante.

const ECLAIRAGES:={
	"fontainiers": preload("res://plateau/tilleul.gdshader"),
	"theatre": preload("res://plateau/hemicycle.gdshader"),
	"bazar": preload("res://plateau/textiles.gdshader"),
	"ferrures": preload("res://plateau/fer_forge.gdshader"),
	"margelle": preload("res://plateau/fer_forge.gdshader"),
	"rosaces": preload("res://plateau/rosaces.gdshader"),
	"cypres": preload("res://plateau/rosaces.gdshader"),
	"pension": preload("res://plateau/pension.gdshader"),
}

var actifs:={}
var memoire:=0

func ajuster(o:Dictionary,source:Vector3) -> void:
	for lot in actifs.values():
		_regler(lot.matiere,o,source)

func _regler(m:ShaderMaterial,o:Dictionary,source:Vector3) -> void:
	m.set_shader_parameter("soir",float(o.soir))
	m.set_shader_parameter("limite",float(o.horizon))
	m.set_shader_parameter("soleil",source)

func _charger(nom:String,monde:Node3D,o:Dictionary) -> bool:
	var b:=FileAccess.get_file_as_bytes("res://monde/lumiere-%s.bin"%nom)
	if b.size()<=36 or b.slice(0,4).get_string_from_ascii()!="OMB1": return false
	var w:=int(b.decode_u32(4))
	var h:=int(b.decode_u32(8))
	if w<1 or h<1 or w>8192 or h>8192: return false
	var brut:=b.slice(36).decompress(2*w*h,FileAccess.COMPRESSION_DEFLATE)
	if brut.size()!=2*w*h:return false
	var champ:=Image.create_from_data(w,h,false,Image.FORMAT_RH,brut)
	var m:=ShaderMaterial.new()
	m.shader=ECLAIRAGES[nom]
	m.set_shader_parameter("bruit",monde.ambiance.bruit)
	m.set_shader_parameter("irradiation",ImageTexture.create_from_image(champ))
	m.set_shader_parameter("cadre",Vector4(b.decode_float(12),b.decode_float(16),b.decode_float(20),b.decode_float(24)))
	m.set_shader_parameter("incidence",Vector2(b.decode_float(28),b.decode_float(32)))
	_regler(m,o,monde.ambiance.soleil.global_basis.z)
	memoire+=brut.size()
	actifs[nom]={"matiere":m,"taille":brut.size()}
	return true

func obtenir(nom:String,monde:Node3D,o:Dictionary) -> ShaderMaterial:
	if not ECLAIRAGES.has(nom):return monde.enduit
	if not actifs.has(nom):
		if not _charger(nom,monde,o):
			push_error("Éclairage de la rue illisible · "+nom)
			return monde.enduit
	return actifs[nom].matiere

func rendre(nom:String) -> void:
	if actifs.has(nom):
		memoire-=int(actifs[nom].taille)
		actifs.erase(nom)

func vider() -> void:
	memoire=0
	actifs.clear()
