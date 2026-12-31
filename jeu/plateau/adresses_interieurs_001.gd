extends RefCounted
## Index métrique des seules adresses. Aucun plan, maillage ou texture chargé ici.
const MAILLE:=16.
const DOSSIER:="res://monde/interieurs_001_additions/"
const REGISTRE:="res://monde/interieurs_001_adresses.json"
const FORMAT:="aincrad.adresses_interieurs/1"
var cellules:Dictionary={}
var points:Dictionary={}
var primaires:Dictionary={}
var dernier_examen:=0

static func cle_cellule(q:Vector2) -> Vector2i:
	return Vector2i(floori(q.x/MAILLE),floori(q.y/MAILLE))

static func identifiant(cle:String) -> int:
	# Les E sont des dessins numérotés à 5 chiffres à partir de 1.
	# Rues et logettes emploient l'index d'implantation à 4 chiffres et zéro admis.
	var famille:=["e","r","l"].find(cle.left(1))
	if famille<0: return -1
	var largeur:=5 if famille==0 else 4
	if cle.length()!=largeur+1 or not cle.substr(1).is_valid_int(): return -1
	var q:=int(cle.substr(1))
	if q<(1 if famille==0 else 0) or q>=100000 or str(q).pad_zeros(largeur)!=cle.substr(1): return -1
	return (famille+1)*100000+q

static func lire_index() -> Dictionary:
	if not FileAccess.file_exists(REGISTRE): return {}
	var index:Variant=JSON.parse_string(FileAccess.get_file_as_string(REGISTRE))
	if not index is Dictionary or index.get("format")!=FORMAT or not index.get("lieux") is Dictionary:
		push_error("Répertoire des adresses complémentaires du 001 invalide")
		return {}
	return index.lieux

static func lire_plan(cle:String,adresse:Dictionary) -> Dictionary:
	if identifiant(cle)!=int(adresse.id): return {}
	var plan:Variant=JSON.parse_string(FileAccess.get_file_as_string(DOSSIER+cle+".json"))
	if not plan is Dictionary or plan.get("format")!="aincrad.interieur/1":
		push_error("Plan complémentaire 001 absent ou invalide · "+cle)
		return {}
	for champ:String in adresse:
		if not plan.has(champ) or plan[champ]!=adresse[champ]:
			push_error("Adresse et plan complémentaire 001 divergent · "+cle+" / "+champ)
			return {}
	return plan

func effacer() -> void:
	cellules.clear()
	points.clear()
	primaires.clear()
	dernier_examen=0

func ajouter(id:int,q:Vector2,primaire:bool) -> void:
	var cell:=cle_cellule(q)
	if not cellules.has(cell): cellules[cell]=[]
	cellules[cell].append(id)
	points[id]=q
	if primaire: primaires[id]=true

func _plus_proche(a:int,b:int,centre:Vector2) -> bool:
	var a_dist:float=centre.distance_squared_to(points[a])
	var b_dist:float=centre.distance_squared_to(points[b])
	return a<b if a_dist==b_dist else a_dist<b_dist

func dans(zone:Rect2,primaire:=false,maximum:=0) -> Array[int]:
	var ids:Array[int]=[]
	var debut:=cle_cellule(zone.position)
	var fin:=cle_cellule(zone.end)
	var n:=(fin.x-debut.x+1)*(fin.y-debut.y+1)
	var cases:Array=[]
	dernier_examen=0
	# Une carte à grande échelle ne doit pas parcourir des milliers de cases vides.
	if n<=cellules.size():
		for x in range(debut.x,fin.x+1):
			for y in range(debut.y,fin.y+1):
				var cell:=Vector2i(x,y)
				if cellules.has(cell): cases.append(cell)
	else:
		for cell:Vector2i in cellules:
			if cell.x>=debut.x and cell.x<=fin.x and cell.y>=debut.y and cell.y<=fin.y: cases.append(cell)
	for cell:Vector2i in cases:
		for id:int in cellules[cell]:
			dernier_examen+=1
			if primaire and not primaires.has(id): continue
			if zone.has_point(points[id]): ids.append(id)
	var centre:=zone.get_center()
	ids.sort_custom(func(a:int,b:int):return _plus_proche(a,b,centre))
	if maximum>0 and ids.size()>maximum: ids.resize(maximum)
	return ids
