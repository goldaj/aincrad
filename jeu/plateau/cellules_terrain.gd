extends "res://plateau/vestiges.gd"
## Les cartes très étendues gardent leur index comprimé. Le suivi des pas
## ne visite que les cases du regard, du corps et les cases encore chargées.


func _candidats(q:Vector3, rayon:float, suite:Dictionary) -> void:
	var position:=Vector2(q.x,q.z)
	var premier:=Vector2i(((position-Vector2.ONE*rayon)/MAILLE).floor())
	var dernier:=Vector2i(((position+Vector2.ONE*rayon)/MAILLE).floor())
	for x in range(premier.x,dernier.x+1):
		for z in range(premier.y,dernier.y+1):
			var k:=Vector2i(x,z)
			if cellules.has(k): suite[k]=cellules[k]


func _cases_a_suivre(oeil:Vector3,pied:Vector3) -> Dictionary:
	# La phase fine reste celle des quartiers. Le mètre de marge garde
	# aussi une case qui finit exactement au bord inférieur du carré.
	var appui:=MARGE_APPUI+1.
	var rayon:=portee+MARGE_OUVERTURE+1. if rendu else appui
	if cellules.size()<pow(2.*rayon/MAILLE+2.,2.)+16.:
		return cellules
	var proches:Dictionary={}
	for k:Vector2i in jardin: proches[k]=cellules[k]
	_candidats(oeil,rayon,proches)
	_candidats(pied,appui,proches)
	return proches
