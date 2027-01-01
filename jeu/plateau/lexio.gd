extends "res://plateau/paysage.gd"
## Les routes du vent, de la terrasse haute aux lagunes de la côte.
const RANG=7
const SEUIL=801
const PARVIS=831
const RAYON=4760.
const PIED_TOUR=Vector3(-4389.43,11.,109.69)
const AXE_TOUR=Vector3(-.9806262,0.,.1958885)
const PORTE=Vector3(4192.,17.,-1056.)
const SORTIE=Vector3(-.44863163,0.,.89371677)
const CARTE=preload("res://interface/carte_lexio.gd")
var bains:=ShaderMaterial.new()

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
	if q.y<11. and q.z>3509. and q.z<3583. and q.x>805. and q.x<865.: return true
	return q.y<26. and Vector2(q.x+145.,q.z-5.).length()<23.5

static func toponyme(q:Vector3) -> String:
	var p:=Vector2(q.x,q.z)
	if p.distance_to(Vector2(4192.,-1056.))<42.: return "Escalier de Lexio"
	if p.distance_to(Vector2(3740.,316.))<23.: return "L’enseigne ronde"
	if p.distance_to(Vector2(3860.,180.))<312.: return "Lexio"
	if p.distance_to(Vector2(-2330.,-2640.))<187.: return "Tripla"
	if p.distance_to(Vector2(-1760.,-2930.))<334.: return "Étang des hauteurs"
	if p.distance_to(Vector2(-2270.,2700.))<221.: return "Pramio"
	if p.distance_to(Vector2(-4440.,120.))<70.: return "Tour des aiguilles"
	if p.distance_to(Vector2(2810.,1720.))<242.: return "Prairie de Verdia"
	if p.distance_to(Vector2(-145.,5.))<76.: return "Harin"
	if p.distance_to(Vector2(800.,3600.))<81.: return "Casino de Volupta"
	if p.distance_to(Vector2(800.,3500.))<43.: return "Cour des écuries"
	if p.distance_to(Vector2(565.,3480.))<149.: return "Volupta"
	if p.distance_to(Vector2(565.,3770.))<140.: return "Terrasses basses"
	if p.distance_to(Vector2(325.,3950.))<126.: return "Plage de Volupta"
	if q.y<2.1 and q.z>3760.: return "Mer du sud"
	if q.y<8. and p.length()<1550.: return "Bois des galeries"
	if q.x< -3340.: return "Les aiguilles"
	return ""

func lieu(q:Vector3) -> String:
	return toponyme(q)

func sol(q:Vector3) -> String:
	if q.z>3880. and q.y<2.5: return "terre"
	if q.y<9. and Vector2(q.x,q.z).length()<1550.: return "bois"
	return super.sol(q)

func preparer(d:Dictionary) -> bool:
	if not _ouvrir(d,"lexio","P007",CARTE.NOMBRE,RAYON,preload("res://plateau/sol_stachion.gdshader")): return false
	terre.set_shader_parameter("plateau",7)
	terre.set_shader_parameter("rayon_sol",RAYON)
	bains.shader=preload("res://plateau/eau_logis.gdshader")
	bains.set_shader_parameter("origine_piece",Vector3.ZERO)
	bains.set_shader_parameter("arrivee",Vector2(859.25,3572.6))
	return true

func construire(p:Node) -> void:
	bains.set_shader_parameter("bruit",p.monde.ambiance.bruit)
	_installer(p,"lexio",Vector2(-4440.,120.))
	quartiers.appuis.merge({"lisiere":true,"roseliere":true})

func regler(p:Node,opt:Dictionary) -> void:
	super.regler(p,opt)
	bains.set_shader_parameter("soir",opt.soir)
	bains.set_shader_parameter("qualite",Portees.niveau(opt))
	climat.fog_light_color=climat.fog_light_color.lerp(Color("dbf2ee"),.21*(1.-opt.soir))

func _matiere(nom:String) -> ShaderMaterial:
	if nom.begins_with("BainLexio"): return bains
	return super._matiere(nom)
