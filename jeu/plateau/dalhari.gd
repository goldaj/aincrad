extends "res://plateau/sites.gd"

# Les affleurements ajoutent leur propre banque aux grandes parois du nord.
# Même projection, même règle de restitution, registres de placement séparés.
var famille: String
var assises: Dictionary={}

func _init(collection:="Dalhari") -> void:
	name=collection
	famille=collection.to_lower()

func initialiser(lieu: Node3D) -> void:
	monde=lieu
	dossier="res://art/"+famille+"/"
	_pierre()
	var guide: Dictionary=monde._json(famille)
	if guide.get("format","")!="aincrad."+famille+"/1":
		_erreur("index de géologie")
		return
	assises=guide.get("assises",{})
	for id: String in guide.lots:
		var d: Dictionary=guide.lots[id]
		var p:=Vector2(d.centre[0],d.centre[1])
		liste.append({"id":id,"centre":p,"position":Vector3(p.x,0.,p.y),
				"rayon":float(d.rayon),"banque":str(d.banque)})

# Coordonnées des marches visibles depuis l'extérieur. La pose en vol,
# les semelles et les triangles de contact partagent les mêmes cotes.
func palier(p: Vector3) -> float:
	var id:="Sortie" if p.z< -1913. else "Ruines"
	if not assises.has(id): return -INF
	var d:Dictionary=assises[id]
	var q:=(Vector2(p.x,p.z)-Vector2(d.pivot[0],d.pivot[1]))
	if q.length_squared()>169.: return -INF
	var axe:=Vector2(d.axe[0],d.axe[1])
	if absf(axe.dot(q))>.5*float(d.largeur): return -INF
	var v:=axe.cross(q)
	for a:Array in d.appuis:
		if v>=a[0] and v<=a[1]: return lerpf(a[2],a[3],(v-a[0])/(a[1]-a[0]))
	return -INF

func bilan() -> Dictionary:
	var chiffres:=super.bilan()
	if famille=="dalhari": chiffres.corniches=chiffres.visibles
	return chiffres
