extends RefCounted
## Chaque lecture dispose de son flux et construit des tableaux privés.
## La table d'adresses immuable est partagée. Aucun accès à l'arbre de scène.
const FICHIER := "res://monde/flore.bin"
const PAS := 24
const ORIGINE := Vector2i(-94,-220)
const COTE := 428
const MAX_BLOC := 393216
const TRONCS := 20
const PIERRES := 4

# Le pied et les ombres restent dans le semis. La place porte le tronc et
# les feuilles pour les trois distances. Les cimes regroupées ont perdu leur nom.
const TILLEUL := 14
const FONTAINE := Vector2(3027.2,-3292.65)
static func case_de_place(cle:Vector3i,largeur:int) -> bool:
	return cle.x==floori(FONTAINE.x/largeur) and cle.z==floori(FONTAINE.y/largeur)

static func arbre_de_place(x:float,z:float) -> bool:
	return absf(x-FONTAINE.x)<.015 and absf(z-FONTAINE.y)<.015

var index := PackedInt32Array()
var cases := PackedInt32Array()
var noms := 0
var lots: Array = []
var reponse: Array = []
var erreur := ""
var octets := 0
var duree := 0

func ouvrir(info: Dictionary) -> bool:
	var f := FileAccess.open(FICHIER,FileAccess.READ)
	if not f or f.get_length()<32 or f.get_length()!=int(info.get("octets",-1)):
		erreur = "Fichier de plantations absent ou tronqué"
		return false
	if f.get_buffer(4).get_string_from_ascii()!="FL01" or f.get_32()!=1:
		erreur = "Mauvais repère de plantation"
		return false
	var n := f.get_32()
	if n!=int(info.secteurs) or f.get_32()!=PAS or f.get_32()!=info.noms.size():
		erreur = "En-tête de plantations incompatible"
		return false
	noms = info.noms.size()
	var debut := 32+n*24
	f.seek(32)
	index = f.get_buffer(n*24).to_int32_array()
	if index.size()!=n*6:
		erreur = "Table de plantations tronquée"
		return false
	cases.resize(COTE*COTE*2)
	for i in range(0,n*6,6):
		var x := index[i+1]-ORIGINE.x
		var z := index[i+2]-ORIGINE.y
		var bande := index[i]
		var cle := (bande*COTE+x)*COTE+z
		if x<0 or z<0 or x>=COTE or z>=COTE or bande<0 or bande>1 or cases[cle]!=0:
			erreur = "Clé de plantation invalide"
			return false
		if index[i+3]!=debut or index[i+4]<1 or index[i+5]<index[i+4] or index[i+5]>MAX_BLOC:
			erreur = "Taille de plantation invalide"
			return false
		cases[cle] = i+3
		debut+=index[i+4]
	if debut!=f.get_length():
		erreur = "Taille de peuplement inattendue"
	return erreur.is_empty()

func lot() -> RefCounted:
	var lecteur := new()
	lecteur.index = index
	lecteur.cases = cases
	lecteur.noms = noms
	return lecteur

func adresse(i: int,j: int,bande: int) -> int:
	i-=ORIGINE.x
	j-=ORIGINE.y
	if i<0 or j<0 or i>=COTE or j>=COTE: return 0
	return cases[(bande*COTE+i)*COTE+j]

func ajouter(cle: Vector3i,cote: int,sol: bool,cimes := false) -> void:
	lots.append([cle,cote,sol,cimes])

func _lire_cellule(f: FileAccess,a: int,sol: bool,cimes: bool,groupes: Dictionary) -> void:
	if f.get_position()!=index[a]: f.seek(index[a])
	var bloc := f.get_buffer(index[a+1])
	octets+=bloc.size()
	if bloc.size()!=index[a+1]:
		erreur = "Lecture de plantation incomplète"
		return
	if index[a+1]<index[a+2]:
		bloc = bloc.decompress(index[a+2],FileAccess.COMPRESSION_DEFLATE)
	if bloc.size()!=index[a+2]:
		erreur = "Plantation comprimée invalide"
		return
	var i := 0
	while i+8<=bloc.size():
		var modele := bloc.decode_u32(i)
		var n := bloc.decode_u32(i+4)
		i+=8
		var fin := i+64*n
		if n==0 or fin>bloc.size() or modele>=noms or (modele>=TRONCS)!=sol:
			erreur = "Lot de plantation invalide"
			return
		if cimes:
			modele = 1 if modele==8 or modele==10 else 0
		var lignes := bloc.slice(i,fin).to_float32_array()
		if groupes.has(modele):
			groupes[modele].append_array(lignes)
		else:
			groupes[modele] = lignes
		i=fin
	if i!=bloc.size(): erreur = "Fin de plantation incorrecte"

func lire() -> void:
	var debut := Time.get_ticks_usec()
	var f := FileAccess.open(FICHIER,FileAccess.READ)
	if not f:
		erreur = error_string(FileAccess.get_open_error())
		return
	for commande in lots:
		var cle: Vector3i = commande[0]
		var cote: int = commande[1]
		var sol: bool = commande[2]
		var cimes: bool = commande[3]
		var groupes := {}
		for x in range(cle.x*cote,(cle.x+1)*cote):
			for z in range(cle.z*cote,(cle.z+1)*cote):
				var a := adresse(x,z,int(sol))
				if a==0: continue
				_lire_cellule(f,a,sol,cimes,groupes)
				if not erreur.is_empty(): return
		reponse.append([cle,groupes])
	f.close()
	duree = Time.get_ticks_usec()-debut
