extends RefCounted
## Lecture d'un petit lot du couvert d'Horunka. Le fil de travail possède son
## fichier et sa réponse. Aucun accès aux nœuds, ressources 3D ou corps physiques.

var chemin: String
var adresses: Dictionary={}
var resultat: Array=[]
var delai_us:=0
var octets:=0
var erreur: String=""

func lire() -> void:
	var debut:=Time.get_ticks_usec()
	var f:=FileAccess.open(chemin,FileAccess.READ)
	if f==null:
		erreur=error_string(FileAccess.get_open_error())
		return
	for cle: Vector3i in adresses:
		var adresse: Vector3i=adresses[cle]
		f.seek(adresse.x)
		var bloc:=f.get_buffer(adresse.y)
		octets+=bloc.size()
		if bloc.size()!=adresse.y:
			erreur="Lecture incomplète %s"%cle
			break
		if adresse.y<adresse.z:
			bloc=bloc.decompress(adresse.z,FileAccess.COMPRESSION_DEFLATE)
		if bloc.size()!=adresse.z:
			erreur="Bloc comprimé invalide %s"%cle
			break
		var groupes: Array=[]
		var i:=0
		while i+8<=bloc.size():
			var type:=bloc.decode_u32(i)
			var n:=bloc.decode_u32(i+4)
			var fin:=i+8+n*48
			if fin>bloc.size() or n<1 or type>=[6,1,1,7,44,2,3,4][cle.y]:
				erreur="Lot de plantes invalide %s"%cle
				break
			groupes.append([type,bloc.slice(i+8,fin).to_float32_array()])
			i=fin
		if not erreur.is_empty(): break
		if i!=bloc.size() or groupes.is_empty():
			erreur="Fin de secteur incorrecte %s"%cle
			break
		resultat.append([cle,groupes])
	f.close()
	delai_us=Time.get_ticks_usec()-debut
