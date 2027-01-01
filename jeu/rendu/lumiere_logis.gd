extends RefCounted
## Éclairage des pièces d'Horunka, sans modifier la matière des maisons de la rue.
## Les données locales sont libérées avec l'instance des pièces.

const BOISERIES = preload("res://rendu/boiseries.gdshader")
const VERSION := "JOU1"
const ENTETE := 88
const DYNAMIQUES := [&"soleil", &"soir", &"qualite", &"plein_detail", &"limite"]

var chemin: String
var tache := -1
var valide := false
var nx: int
var ny: int
var nz: int
var origine: Vector3
var pas: float
var plans := []
var donnees: PackedByteArray


func _init(id: String, preparer: bool) -> void:
	chemin = "res://monde/jour-" + id.replace("-", "_") + ".bin"
	# Un seul travail de décompression en avance pour tout le village.
	# La construction des textures reste sur le fil de rendu.
	if preparer:
		tache = WorkerThreadPool.add_task(_ouvrir)
	if tache < 0:
		_ouvrir()


func _ouvrir() -> void:
	valide = lire()


func pret() -> bool:
	return tache < 0 or WorkerThreadPool.is_task_completed(tache)


func attendre() -> void:
	if tache >= 0:
		WorkerThreadPool.wait_for_task_completion(tache)
		tache = -1


static func regler(surface: ShaderMaterial, dehors: ShaderMaterial) -> void:
	for cle in DYNAMIQUES:
		var valeur = dehors.get_shader_parameter(cle)
		if valeur != null and valeur != surface.get_shader_parameter(cle):
			surface.set_shader_parameter(cle, valeur)


func lire() -> bool:
	var fichier := FileAccess.open(chemin, FileAccess.READ)
	if fichier == null or fichier.get_length() <= ENTETE or fichier.get_buffer(4).get_string_from_ascii() != VERSION:
		push_error("Éclairage de la maison manquant ou incomplet " + chemin)
		return false
	nx = fichier.get_32()
	ny = fichier.get_32()
	nz = fichier.get_32()
	origine = Vector3(fichier.get_float(), fichier.get_float(), fichier.get_float())
	pas = fichier.get_float()
	var taille := nx * ny * nz * 4
	for i in 2:
		var w := fichier.get_32()
		var h := fichier.get_32()
		var axe := Vector4(fichier.get_float(), fichier.get_float(), fichier.get_float(), fichier.get_float())
		var pixel := fichier.get_float()
		if mini(w,h) <= 0 or maxi(w,h) > 4096 or pixel <= 0.:
			push_error("Projection de fenêtre invalide " + chemin)
			return false
		plans.append([w, h, axe, pixel])
		taille += w * h * 2
	if mini(nx, mini(ny,nz)) <= 0 or maxi(nx, maxi(ny,nz)) > 384 or pas <= 0. or taille > 33554432:
		push_error("Volume de lumière invalide " + chemin)
		return false
	donnees = fichier.get_buffer(fichier.get_length()-fichier.get_position()).decompress(taille,FileAccess.COMPRESSION_DEFLATE)
	if donnees.size() != taille:
		push_error("Données de lumière incomplètes " + chemin)
		return false
	return true


func matiere(dehors: ShaderMaterial) -> ShaderMaterial:
	attendre()
	if not valide: return dehors
	var tranches: Array[Image] = []
	var cartes: Array[Image] = []
	var indice := 0
	for k in nz:
		var fin := indice + nx * ny * 4
		tranches.append(Image.create_from_data(nx, ny, false, Image.FORMAT_RGBA8, donnees.slice(indice, fin)))
		indice = fin
	for plan: Array in plans:
		var w: int = plan[0]
		var h: int = plan[1]
		var fin := indice + w*h*2
		cartes.append(Image.create_from_data(w,h,false,Image.FORMAT_RH,donnees.slice(indice,fin)))
		indice = fin
	var volume := ImageTexture3D.new()
	if volume.create(Image.FORMAT_RGBA8, nx, ny, nz, false, tranches) != OK:
		push_error("Volume de lumière indisponible " + chemin)
		return dehors
	var surface := ShaderMaterial.new()
	surface.shader = BOISERIES
	surface.set_shader_parameter("air_piece", volume)
	surface.set_shader_parameter("coin", origine)
	surface.set_shader_parameter("taille_piece", Vector3(nx, ny, nz) * pas)
	for i in 2:
		var plan: Array = plans[i]
		var nom := "jour" if i == 0 else "soir"
		surface.set_shader_parameter("ombre_" + nom, ImageTexture.create_from_image(cartes[i]))
		surface.set_shader_parameter("rayon_" + nom, plan[2])
		surface.set_shader_parameter("pas_" + nom, plan[3])
	for cle in [&"pigments", &"normales", &"reponse", &"epaisseur", &"bruit"]:
		surface.set_shader_parameter(cle, dehors.get_shader_parameter(cle))
	regler(surface, dehors)
	return surface
