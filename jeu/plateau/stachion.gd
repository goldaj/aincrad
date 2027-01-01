extends "res://plateau/paysage.gd"
## Les cinq rives du 006. Distinguer les galeries sous la ville et la lande.
const RANG=6
const SEUIL=701
const PARVIS=707
const RAYON=4800.
const PIED_TOUR=Vector3(3342.09287,13.,2706.71029)
const AXE_TOUR=Vector3(.7939257,0.,.6080147)
const PORTE=Vector3(3150.,7.04,-3500.)
const SORTIE=Vector3(-.89442719,0.,.44721360)
const CARTE=preload("res://interface/carte_stachion.gd")
var passages_bas:=preload("res://plateau/galeries_stachion.gd").new()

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
	if absf(q.y)<.46 and absf(q.dot(SORTIE.cross(Vector3.UP)))<1.7 and d>.41 and d<2.1:
		return SEUIL
	return -1

func sous_goskai(q:Vector3) -> bool:
	return q.y<-.5 and Vector2(q.x-35.,q.z-3230.).length()<276.

func abrite(q:Vector3) -> bool:
	if sous_goskai(q) or passages_bas.voie(q)>=0: return true
	if dans_auberge(q): return true
	if absf(q.x-805.)<13.7 and absf(q.z+2880.)<9.3 and q.y<18.6: return true
	if absf(q.x-707.)<12.5 and absf(q.z+2760.)<3. and q.y>7.5: return true
	var a:=q-PORTE
	return absf(a.dot(SORTIE))<3.6 and absf(a.dot(SORTIE.cross(Vector3.UP)))<6.4 and a.y<5.4

static func dans_auberge(q:Vector3) -> bool:
	return absf(q.x-2420.)<11.95 and absf(q.z+2438.)<8.08 and q.y>=14.9 and q.y<22.6

func lieu(q:Vector3) -> String:
	if sous_goskai(q): return "Goskai"
	var galerie:=passages_bas.voie(q)
	if galerie>=0: return plan.titres[galerie]
	var galey:=Vector2(q.x+2570.,q.z+3680.)
	if absf(galey.x)<7. and absf(galey.y-180.)<=35.: return "Pont de Galey"
	if galey.length()<143.:
		if q.y<29.: return "Bains de Galey"
		if q.y>56.: return "Crête de Galey"
		return "Château de Galey"
	if Vector2(q.x+1880.,q.z+1570.).length()<215.: return "Collines aux cactus"
	if Vector2(q.x-3360.,q.z-2720.).length()<68.: return "Tour du désert"
	if Vector2(q.x+1460.,q.z+2670.).length()<113.: return "Aralo"
	if Vector2(q.x+3710.,q.z+2210.).length()<69.: return "Les strates sonores"
	if Vector2(q.x-3211.,q.z-1702.).length()<16.: return "Source du désert"
	if Vector2(q.x-3240.,q.z-1720.).length()<110.: return "Village du désert"
	if Vector2(q.x-3970.,q.z-440.).length()<148.: return "Arches de gypse"
	if Vector2(q.x-3100.,q.z-1210.).length()<320.: return "Désert oriental"
	if Vector2(q.x-2240.,q.z+2510.).length()<37.: return "Auberge blanche"
	if Vector2(q.x-2200.,q.z+2220.).length()<73.: return "Les paliers du sud"
	if Vector2(q.x+350.,q.z+320.).length()<53.: return "Grève blanche"
	if Vector2(q.x,q.z).length()<597. and q.y>-.5: return "Lac de Talpha"
	if Vector2(q.x+4180.,q.z-1170.).length()<113.: return "Passerelle des hérons"
	if q.x< -1980. and q.z> -1090. and q.z<2040.: return "Marais de l’ouest"
	if dans_auberge(q):
		if q.y>18.8 and q.x>2427.37 and q.z>-2434.3: return "Chambre 201"
		return "Auberge de l’Est"
	if Vector2(q.x-2200.,q.z+2675.).length()<57.: return "Résidence haute"
	if Vector2(q.x-560.,q.z+4440.).length()<56.: return "Pilier du nord"
	if Vector2(q.x-536.,q.z+4330.).length()<76.: return "Cascade de Suribus"
	if Vector2(q.x-3390.,q.z+1440.).length()<44.: return "Les abris de la lisière"
	if absf(q.x-805.)<14. and absf(q.z+2880.)<9.6: return "Auberge des balcons"
	if absf(q.x-707.)<13. and absf(q.z+2760.)<3.6: return "Pont habité"
	if Vector2(q.x-735.,q.z+2720.).length()<239.: return "Suribus"
	if q.distance_to(PORTE)<28.: return "Pavillon de la Pluie"
	if maxf(absf(q.x-2200.),absf(q.z+2420.))<339.: return "Stachion"
	return ""

func preparer(d:Dictionary) -> bool:
	if not _ouvrir(d,"stachion","ST6N",CARTE.NOMBRE,RAYON,preload("res://plateau/sol_stachion.gdshader")): return false
	passages_bas.indexer(plan.voutes)
	return true

func construire(p:Node) -> void:
	_installer(p,"stachion",Vector2(3360.,2720.))

func _sous_voute(q:Vector3) -> bool:
	return sous_goskai(q) or passages_bas.voie(q)>=0

func _lointain(cle:String) -> bool:
	return cle.begins_with("talpha_cap_")

func _horizon(cle:String,pied:Vector3,limite:float) -> float:
	if capture and _lointain(cle): return maxf(limite,1250.)
	if cle.begins_with("galey_") and Vector2(pied.x+2570.,pied.z+3680.).length()<250.:
		return maxf(limite,390.)
	return limite

func _rive() -> void:
	var carte_rive:=FileAccess.get_file_as_bytes("res://monde/talpha.bin")
	if carte_rive.size()==512*512:
		var image:=Image.create_from_data(512,512,false,Image.FORMAT_R8,carte_rive)
		image.generate_mipmaps()
		eau.set_shader_parameter("rive",ImageTexture.create_from_image(image))
		eau.set_shader_parameter("bassin",Vector3(0.,0.,1536.))
	else: push_error("Rives de Talpha illisibles")
