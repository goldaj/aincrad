extends RefCounted
## La grande porte et la porte haute donnent sur la même scène.
## Les numéros 309 à 311 ne sont jamais des numéros de salle ou de plateau.
const BAS=309
const RONDE=310
const SORTIE=311
const FORMAT="aincrad.cristal/1"
const VERS_LE_FUT=[Vector3(.6,0.,-.8),Vector3(-.8,0.,-.6)]
const VERS_LA_PORTE=[Vector3.BACK,Vector3.RIGHT,Vector3.RIGHT]

static func point(t:Array) -> Vector3:
	return Vector3(t[0],t[1],t[2])

static func palier(plan:Dictionary,acces:int) -> Vector3:
	if acces==SORTIE: return point(plan.montee[-1])
	return point(plan.seconde[0]) if acces==RONDE else point(plan.montee[0])

static func proche(plan:Dictionary,p:Vector3) -> int:
	for id:int in [BAS,RONDE,SORTIE]:
		var d:=p-palier(plan,id)
		if absf(d.y)>.232 or d.length_squared()>4.41: continue
		var face:Vector3=VERS_LA_PORTE[id-BAS]
		if absf(d.dot(face.cross(Vector3.UP)))>(1.845 if id==BAS else .986): continue
		return id
	return -1

static func nom(h:float) -> String:
	if h>91.11: return "Palier du 006"
	if h>76.81: return "Escalier de cristal"
	if h>76.33: return "La chambre du cristal noir"
	if h>72.14: return "Galerie des inscriptions"
	if h>38.46: return "Rampe des constellations"
	if h>37.99: return "Pont des faucons"
	if h>18.83: return "Galerie des orfèvres"
	if h>18.28: return "Porte du chemin de ronde"
	return "Nef des astres"

static func indication(p:Node,id:int,bouton:String) -> String:
	var interieur:bool=p.tour_005()
	if id==SORTIE and not interieur: return ""
	var dir:Vector3=VERS_LA_PORTE[id-BAS] if interieur else VERS_LE_FUT[id-BAS]
	if dir.dot(-p.joueur.camera.global_basis.z)<.09: return ""
	if id==SORTIE: return bouton+"    Franchir le seuil du pavillon    ·    Plateau 006"
	if interieur:
		return bouton+("    Rejoindre le chemin de ronde" if id==RONDE else "    Revenir dans le dédale")
	return bouton+("    Petite porte de la tour" if id==RONDE else "    Entrer dans la tour du cristal")

static func matiere() -> ShaderMaterial:
	var mat:=ShaderMaterial.new()
	mat.shader=preload("res://plateau/obsidienne_005.gdshader")
	return mat

static func installer(p:Node,acces:int) -> void:
	if acces not in [BAS,RONDE,SORTIE]: return
	var d:Dictionary=p.monde._json("cristal")
	if d.get("format","")!=FORMAT or d.get("montee",[]).is_empty():
		p.jeu.interface.hud.avis("Plan de la tour indisponible")
		return
	var voile:float=p.fondu
	if p.actif(): p.liberer()
	p.fondu=voile
	p.dossier="res://art/karluin/"
	p._charger("tour_cristal",true)
	var lot:Dictionary=p.banques.get("tour_cristal",{})
	if not lot.has("AppuisChambreRonde") or not lot.has("AppuisPorteBasse") or not lot.has("AppuisRampeMurale"):
		p.liberer()
		p.vers_karluin(p.Karluin.HAUT if acces==RONDE else p.Karluin.PARVIS)
		p.jeu.interface.hud.avis("Vérifie les fichiers de la tour")
		return
	p.entree=p.Karluin.PARVIS
	p.site="Tour"
	p.niveau=1
	p.plan=d
	p.salle=Node3D.new()
	p.salle.name="TourDuCristal"
	p.salle.position=point(d.centre)
	p.add_child(p.salle)
	p.surface=p._matiere(false)
	p.jour=p._matiere(true)
	p.rais=ShaderMaterial.new()
	p.rais.shader=preload("res://plateau/rais.gdshader")
	p.rais.set_shader_parameter("bruit",p.monde.ambiance.bruit)
	p._coque(lot)
	p.lanterne=p._foyer("fff0d6",6.11,.833)
	p.lanterne.visible=p.lampe_allumee
	var climat:Environment=p._ambiance()
	climat.ambient_light_color=Color("abbfde")
	climat.ambient_light_energy=.286
	climat.fog_density=.0098
	climat.fog_light_color=Color("556d9e")
	climat.fog_light_energy=.279
	climat.glow_intensity=.626
	p.joueur.camera.environment=climat
	p.joueur.mobile.environment=climat
	p.monde.plateau.suspendre()
	p.monde.hide()
	p.monde.set_process(false)
	p.joueur.collision_mask=p.COUCHE
	p.regler()
	var pied:Vector3=p.salle.position+palier(d,acces)+Vector3.UP*.064
	var cap:float=.0 if acces==BAS else PI*.5
	p.joueur.placer(pied,cap,-.324 if acces==SORTIE else (.114 if acces==BAS else -.019),true)
	p.suivre(p.joueur.camera.global_position,pied,true)
	p.jeu.interface.hud.guide=null
	p.jeu.interface.hud.passage=""
	p.jeu.interface.hud.lieu(d.nom)
	var libelle:="Dernier palier" if acces==SORTIE else ("Chemin de ronde" if acces==RONDE else "Grande porte")
	p.jeu.interface.hud.avis(libelle+"    ·    M   Plan de la tour    ·    L   Lanterne",3.9)
	p.jeu.son.passage(p.site,d)
	p.jeu.journal.ecrire("entree_cristal",{"acces":acces,"plateau":5})
