extends SceneTree
## La rue d'un logis oblique reste dehors. Aucun chargement de monde.
const Plan=preload("res://interface/plan_logis.gd")
var total:=0
var echecs:=0

func _ok(vrai:bool,nom:String) -> void:
	total+=1
	if not vrai:
		printerr("ECHEC ",nom)
		echecs+=1

func _initialize() -> void:
	var doc:Dictionary={}
	Plan.charger(doc)
	var obliques:=0
	var anciens:=0
	for fiche:Dictionary in doc.releves:
		if not fiche.has("emprise"):
			var n:Dictionary=fiche.coupes[0]
			_ok(Plan.etage(doc,fiche.cadre.get_center(),n.hauteur)==n,n.titre)
			anciens+=1
			continue
		obliques+=1
		var e:Array=fiche.emprise
		var q:=Vector2(e[0],e[1])
		var z:=Vector2.DOWN.rotated(e[4])
		var n:Dictionary=fiche.coupes[0]
		var h:float=n.hauteur
		_ok(Plan.etage(doc,q,h)==n,n.titre+" · centre")
		_ok(Plan.etage(doc,q+z*(e[3]*.5-.457),h)==n,n.titre+" · dedans")
		_ok(Plan.etage(doc,q+z*(e[3]*.5+.268),h).is_empty(),n.titre+" · rue")
		_ok(Plan.etage(doc,q,h+3.).is_empty(),n.titre+" · au-dessus")
		_ok(Plan.etage(doc,q,h-.318).is_empty(),n.titre+" · au-dessous")
		_ok(n.escaliers.is_empty(),n.titre+" · de plain-pied")
		_ok(not n.formes[1].is_empty(),n.titre+" · mobilier")
		var coin:Vector2=fiche.cadre.position+Vector2(.092,.092)
		if absf(sin(e[4]*2.))>.1:
			_ok(Plan.etage(doc,coin,h).is_empty(),n.titre+" · hors du mur")
	_ok(anciens>=4 and obliques>=3,"Coupes présentes")
	print("Plans obliques · ",total," contrôles, ",echecs," écarts.")
	quit(1 if echecs else 0)
