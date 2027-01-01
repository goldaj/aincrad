extends Node3D
## Les banques sont communes à une famille de décors. Ne jamais instancier
## toute une région pour afficher une seule de ses silhouettes.
const Portees = preload("res://rendu/portees.gd")
var monde: Node3D
var banques: Dictionary = {}
var attentes: Dictionary = {}
var objets: Dictionary = {}
var corps: Dictionary = {}
var entrees := 0
var sorties := 0
var apports := 0
var restitutions := 0
var erreurs := 0
var horizon := 0.
var detail := 0.
var regard := Vector2.INF
var marche := Vector2.INF

var dossier: String

func _erreur(nom: String) -> void:
	erreurs+=1
	monde.plateau.erreurs+=1
	push_error("Maillage absent · "+dossier+nom)

func _preparer(nom: String) -> void:
	if banques.has(nom) or attentes.has(nom): return
	var chemin:=dossier+nom+".glb"
	# Les essences partagées gardent un seul fichier, même dans un autre paysage.
	if nom in ["lisiere","roseliere"] and dossier in ["res://art/lexio/","res://art/friben/"]:
		chemin="res://art/stachion/"+nom+".glb"
	if ResourceLoader.load_threaded_request(chemin,"PackedScene")!=OK:
		_erreur(nom)
		return
	attentes[nom]=chemin

func _charger(nom: String, force: bool) -> void:
	if banques.has(nom): return
	_preparer(nom)
	if not attentes.has(nom): return
	var chemin:String=attentes[nom]
	var etat:=ResourceLoader.load_threaded_get_status(chemin)
	if not force and etat==ResourceLoader.THREAD_LOAD_IN_PROGRESS: return
	var paquet:PackedScene=ResourceLoader.load_threaded_get(chemin)
	attentes.erase(nom)
	if not paquet:
		_erreur(nom)
		return
	var groupe:=paquet.instantiate()
	var modeles:={}
	for enfant in groupe.find_children("*","MeshInstance3D",true,false):
		modeles[str(enfant.name).trim_prefix("Loin_")]=enfant.mesh
	if groupe is MeshInstance3D: modeles[str(groupe.name).trim_prefix("Loin_")]=groupe.mesh
	groupe.free()
	banques[nom]=modeles

# La dernière image peut lancer une lecture sans qu'il reste un pas de
# simulation pour la recevoir. Récolter la ressource sans créer de scène.
static func terminer_lectures(en_cours: Dictionary) -> void:
	for chemin:String in en_cours.values():
		ResourceLoader.load_threaded_get(chemin)
	en_cours.clear()

func _exit_tree() -> void:
	terminer_lectures(attentes)
