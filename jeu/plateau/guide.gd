extends RefCounted
## Le guide reste facultatif. On projette la position réelle du marcheur
## sur la polyligne, sans déplacer la capsule ni bloquer une bifurcation.
const GROUPES := ["Découvertes","Routes","Traversées","Détours","Cité","Paysages"]
const CHOIX := [
	[
		["Horunka","Lisière","lisiere"],
		["Verger","Racines","pommiers"],
		["Tolbana","Ferme","ferme"],
		["Dernier bois","Clairière","clair"],
		["Grand axe","Armurerie","armurerie"],
		["Trois îlots","Pavillon","ilot"],
		["Portail","Bord du vide","parvis-r"],
		["Pâturages","Petit port","quai"],
	],
	[
		["Horunka","Porte N.-O.","ouest"],
		["Horunka","Grotte","nord-bois"],
		["Porte N.-O.","Place","vers-place"],
		["Place","Pointe sud","sud-cite"],
		["Embranchement","Rēzeru","vallon"],
		["Porte nord","Tolbana","direct","nord-raccord","col"],
		["Tolbana","Tour","tour"],
		["Porte N.-E.","Ruines","est"],
	],
	[
		["Horunka","Tour","ouest","voie-haute","tour"],
		["Horunka","Grande place","ouest","vers-place"],
		["Porte N.-O.","Tolbana","voie-haute"],
		["Place","Ruines","chemin-est"],
		["Place","District est 5","passage-est"],
		["Belvédère","Tolbana","sortie","col"],
		["Portique","Tolbana","est-raccord","fin-est","col"],
		["Prairie","Pâturages","traverse"],
	],
	[
		["Anse nord","Anse est","anse"],
		["Fontaine","Amphithéâtre","theatre"],
		["Prairie","Jetée du lac","reflet"],
		["Petit port","Ponton","port-est"],
		["Medai","Boutique","boutique"],
		["Place","Palais","dessous"],
		["Oratoire","Jardin clos","oratoire"],
		["District est 7","Terrain vague","venelles"],
	],
	[
		["District est 6","Rive opposée","rue-40"],
		["Place","Basilique","vers-transept"],
		["Parvis du Palais","Marché","parvis-marche"],
		["Marché","Oratoire","marche-oratoire"],
		["Avenue sud","Trois îlots","rue-23"],
		["Quai amont","Quai aval","entre-quais"],
		["Porte nord","Corniche est","rue-04"],
		["Corniche ouest","Haut rempart","rue-04-bis"],
	],
	[
		["Corniche","Aiguilles","eperon"],
		["Bois","Prairie","chataigniers"],
		["Herbages","Couchant","couchant"],
		["Joncs","Brumes","deux-mares"],
		["Défilé","Haut de Rata","defile"],
		["Carrefour","Sorbier du col","vue-moulin"],
		["Falaise","Pont des Hauts","pont-hauts"],
		["Belvédère","Chute des lacs","greve-est"],
	],
]
var groupe:=1
var indice:=0
var inverse:=false
var depart: String
var but: String
var points:=PackedVector2Array()
var cumuls:=PackedFloat32Array()
var longueur:=0.
var avance:=0.
var ecart:=0.
var direction:=0.
var denivele:=0.
var precedent:=Vector2.INF

static func mesure(m: float) -> String:
	return ("%.2f km"%(m*.001)).replace(".",",") if m>=1000. else "%d m"%roundi(m)

func preparer(reseau: Dictionary, lot: int, ligne: int, retour: bool) -> void:
	denivele=0.
	groupe=lot
	indice=ligne
	inverse=retour
	var choix:Array=CHOIX[groupe][indice]
	depart=choix[1 if retour else 0]
	but=choix[0 if retour else 1]
	points.clear()
	cumuls.clear()
	for i in range(2,choix.size()):
		var section:Array=reseau.routes[choix[i]]
		for q in section:
			var p:=Vector2(q[0],q[1])
			if points.is_empty() or points[-1]!=p: points.append(p)
	if retour: points.reverse()
	longueur=0.
	cumuls.append(.0)
	for i in range(1,points.size()):
		longueur+=points[i-1].distance_to(points[i])
		cumuls.append(longueur)
	precedent=Vector2.INF
	suivre(points[0])

func position_a(metres: float) -> Vector2:
	if metres<=.0: return points[0]
	if metres>=longueur: return points[-1]
	var i:=clampi(cumuls.bsearch(metres),1,points.size()-1)
	return points[i-1].lerp(points[i],inverse_lerp(cumuls[i-1],cumuls[i],metres))

func _visee(projection: Vector2, ici: int) -> Vector2:
	# La longue visée stabilise le cap en ligne droite. Dans un lacet,
	# limiter à 27 cm la coupe de la corde à chaque sommet intermédiaire.
	var loin:=minf(longueur-avance,lerpf(9.,2.,smoothstep(.72,4.,ecart)))
	if loin<=1.55: return position_a(avance+loin)
	var pres:=1.55
	var cible:=position_a(avance+loin)
	for essai in 5:
		var vise:=loin if essai==0 else .5*(pres+loin)
		var point:=cible if essai==0 else position_a(avance+vise)
		var direct:=true
		var j:=ici
		while j<points.size() and cumuls[j]<avance+vise:
			var u:=(cumuls[j]-avance)/vise
			if points[j].distance_squared_to(projection.lerp(point,u))>.0729:
				direct=false
				break
			j+=1
		if direct:
			if essai==0: return point
			pres=vise
		else:
			loin=vise
	return position_a(avance+pres)

func suivre(p: Vector2) -> void:
	if precedent.distance_squared_to(p)<.026: return
	var projection:=points[0]
	var minimum:=INF
	var ici:=0
	# Poser l'index sur le segment le plus proche. Un petit déplacement
	# n'impose pas de parcourir tout le plateau à chaque pas.
	var distance:=precedent.distance_to(p)
	var debut:=1
	var fin:=points.size()
	if distance<25. and ecart<15.:
		var marge:=maxf(42.,2.*(distance+ecart)+5.)
		debut=maxi(1,cumuls.bsearch(avance-marge))
		fin=mini(fin,cumuls.bsearch(avance+marge)+1)
	for i in range(debut,fin):
		var q:=Geometry2D.get_closest_point_to_segment(p,points[i-1],points[i])
		var e:=q.distance_squared_to(p)
		if e<minimum:
			minimum=e
			projection=q
			ici=i
	avance=cumuls[ici-1]+projection.distance_to(points[ici-1])
	ecart=sqrt(minimum)
	var visee:=_visee(projection,ici)
	var axe:=visee-p
	direction=atan2(-axe.x,-axe.y)
	precedent=p

func arrive() -> bool:
	return precedent.distance_squared_to(points[-1])<6.25 and longueur-avance<3.6

func terme(p: Vector3, village: Node3D) -> bool:
	# La projection plane peut confondre deux sols superposés. On ne
	# termine un parcours terrestre qu'au niveau du dernier jalon.
	denivele=0.
	if not arrive(): return false
	var dy:float=village.altitude(Vector3(p.x,0.,p.z))-p.y
	if absf(dy)<1.: return true
	denivele=dy
	return false

func a_voir(horizon: float) -> String:
	# La même halte se visite dans les deux sens. Aucun indice ne doit
	# exiger de modifier la portée du joueur pour apercevoir son sujet.
	var section:String=CHOIX[groupe][indice][2]
	match section:
		"eperon":
			return "Deux aiguilles de schiste encadrent la plaine."
		"chataigniers":
			return "Depuis le pont, regarde où s’ouvre le bois."
		"couchant":
			if horizon>=640.: return "Au soleil bas, le lac se teinte de cuivre."
			return "Observe la lumière du soir sur les herbes."
		"deux-mares":
			return "Épis cuivrés aux Joncs, épis blancs aux Brumes."
		"defile":
			return "Lève les yeux entre les parois du défilé."
		"vue-moulin":
			if horizon>=750.: return "Au col, cherche les ailes du moulin au nord."
			return "Le sorbier porte des grappes orange vif."
		"pont-hauts":
			return "Regarde les croisillons de la charpente."
		"greve-est":
			return "La chute se brise sur des bancs de pierre claire."
	return ""


func indication() -> String:
	if denivele!=0.:
		return "Tracé    ·    "+mesure(absf(denivele))+(" plus haut" if denivele>0. else " plus bas")
	if ecart>10.: return "Hors tracé    ·    "+mesure(ecart)
	return "Vers "+but+"    ·    "+mesure(maxf(0.,longueur-avance))
