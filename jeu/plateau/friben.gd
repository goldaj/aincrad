extends "res://plateau/paysage.gd"
## Couronne des bois, ponts du lac et jardin royal.
const RANG=8
const SEUIL=901
const PARVIS=924
const RAYON=4720.
const PIED_TOUR=Vector3(0.,13.,-4088.5)
const AXE_TOUR=Vector3.FORWARD
const PORTE=Vector3(-2568.92474733,12.,3622.81896555)
const SORTIE=Vector3(.6164982214,0.,.7873562999)
const CARTE=preload("res://interface/carte_friben.gd")

static func destination(id:int) -> bool:
	return id>=SEUIL and id<SEUIL+CARTE.NOMBRE

static func position(d:Dictionary,id:int) -> Vector3:
	var t:Array=d.poses[id-SEUIL]
	return Vector3(t[0],t[1]+.065,t[2])

static func direction(d:Dictionary,id:int) -> float:
	var t:Array=d.poses[id-SEUIL]
	return atan2(t[0]-t[3],t[2]-t[4])

func proche(p:Vector3) -> int:
	var pied:=PIED_TOUR-p
	if absf(pied.y)<.46 and absf(pied.dot(AXE_TOUR.cross(Vector3.UP)))<1.6 and pied.dot(AXE_TOUR)>-.31 and pied.dot(AXE_TOUR)<2.55:
		return PARVIS
	var q:=p-PORTE
	var d:=q.dot(SORTIE)
	if absf(q.y)<.46 and absf(q.dot(SORTIE.cross(Vector3.UP)))<1.8 and d>.3 and d<3.12:
		return SEUIL
	return -1

func abrite(q:Vector3) -> bool:
	var a:=q-PORTE
	if absf(a.dot(SORTIE))<3.6 and absf(a.dot(SORTIE.cross(Vector3.UP)))<5.4 and a.y<6.: return true
	return q.y<55. and Vector2(q.x+1920.,q.z-3900.).length()<18.

static func toponyme(q:Vector3) -> String:
	var p:=Vector2(q.x,q.z)
	if p.distance_to(Vector2(PORTE.x,PORTE.z))<47.: return "Escalier de Friben"
	if p.distance_to(Vector2(-1920.,3900.))<27.:
		if absf(q.y-51.)<2.2: return "Taverne de Friben"
		return "Friben"
	if p.distance_to(Vector2(0.,1700.))<452.: return "Suruva"
	if p.distance_to(Vector2(-282.,-304.))<55.: return "Le bassin turquoise"
	if p.distance_to(Vector2(0.,-320.))<456.: return "Château royal"
	if p.distance_to(Vector2(0.,-4140.))<104.: return "La tour des Nacres"
	if absf(q.x)<57.:
		if absf(q.z)>2870. and absf(q.z)<3715.: return "Pont sud" if q.z>0. else "Pont nord"
		if q.z>210. and q.z<1160.: return "Le mail des deux étangs"
	if p.distance_to(Vector2(1470.,-475.))<74.: return "Sanctuaire de la clé"
	if p.distance_to(Vector2(-2700.,-2930.))<115.: return "Les Trois Chênes"
	if p.distance_to(Vector2(2470.,-3200.))<83.: return "Relais des géodes"
	if p.distance_to(Vector2(2080.,260.))<89.: return "Serres de l’est"
	if p.distance_to(Vector2(-1350.,-1780.))<72.: return "Les hautes branches"
	if p.length()>2910. and p.length()<3620. and q.y<5.: return "Le lac annulaire"
	return ""

func lieu(q:Vector3) -> String:
	return toponyme(q)

func preparer(d:Dictionary) -> bool:
	if not _ouvrir(d,"friben","P008",CARTE.NOMBRE,RAYON,preload("res://plateau/sol_stachion.gdshader")): return false
	terre.set_shader_parameter("plateau",RANG)
	terre.set_shader_parameter("rayon_sol",RAYON)
	return true

func construire(p:Node) -> void:
	_installer(p,"friben",Vector2(0.,-4140.))
	quartiers.appuis.merge({"lisiere":true,"roseliere":true})

func regler(p:Node,opt:Dictionary) -> void:
	super.regler(p,opt)
	climat.fog_light_color=climat.fog_light_color.lerp(Color("cae9e4"),.28*(1.-opt.soir))
