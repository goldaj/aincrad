extends "res://plateau/ensembles.gd"
## Une seule galerie active. Les coordonnées en plan restent celles du plateau.
## Le masque exclusif dissocie la dalle supérieure et le sol du passage.
const COUCHE := 32
const Urbus=preload("res://plateau/urbus.gd")
var vallee:Urbus
const Zumfut=preload("res://plateau/zumfut.gd")
var foret:Zumfut
const Rovia=preload("res://plateau/rovia.gd")
var canaux:Rovia
const Karluin=preload("res://plateau/karluin.gd")
var ruines:Karluin
const Stachion=preload("res://plateau/stachion.gd")
const Lexio=preload("res://plateau/lexio.gd")
const Friben=preload("res://plateau/friben.gd")
const Atlas=preload("res://plateau/atlas.gd")
const Paysage=preload("res://plateau/paysage.gd")
var paysage:Paysage
var talpha:Stachion:
	get: return paysage as Stachion
const SolUrbus=preload("res://plateau/sol_urbus.gd")
var sol_urbus:SolUrbus
const Galerie=preload("res://plateau/galerie_urbus.gd")
var galerie:=Galerie.new()
const Interieurs001=preload("res://plateau/interieurs_001.gd")
var interieurs:=Interieurs001.new()
const MONTEE=301
const DESCENTE=302
const PARVIS=303
const RACINES=304
const TOUR_SOMBRE=305
const BARQUE=306
const TOUR_GRANIT=307
const FORTERESSE=308
const Cristal=preload("res://plateau/cristal_005.gd")
const TOUR_DUNES=312
const PORTE_VENT=313
const TOUR_AIGUILLES=314
const PORTE_LAC=315
const TOUR_NACRES=316
# Une même entrée fournit le trajet direct, le retour, le texte et l'orientation.
const RACCORDS={
	PORTE_VENT:{"depart":Stachion.PARVIS,"arrivee":Lexio,"titre":"du vent"},
	PORTE_LAC:{"depart":Lexio.PARVIS,"arrivee":Friben,"titre":"du lac"}
}
# Les tours à parures propres partagent le lecteur, les paliers, la carte et la halte.
# Le nombre de niveaux ne modifie jamais le rang du plateau.
const TOURS={
	Rovia.PARVIS:{"plateau":4,"serie":"granit","nombre":20,"titre":"Tour du sud","fin":FORTERESSE},
	Stachion.PARVIS:{"plateau":6,"serie":"dunes","local":true,"nombre":10,"titre":"Tour du désert","fin":PORTE_VENT},
	Lexio.PARVIS:{"plateau":7,"serie":"aiguilles","local":true,"nombre":20,"titre":"Tour des aiguilles","fin":PORTE_LAC},
	Friben.PARVIS:{"plateau":8,"serie":"nacres","local":true,"nombre":20,"titre":"Tour des Nacres","fin":-1}
}
const PORTES={TOUR_NACRES:Friben.PARVIS,TOUR_AIGUILLES:Lexio.PARVIS,TOUR_GRANIT:Rovia.PARVIS,TOUR_DUNES:Stachion.PARVIS,TOUR_SOMBRE:Zumfut.PARVIS,PARVIS:Urbus.PARVIS}
const SEUIL_002:=Vector3(2245.,0.,8120.)
const AXE_002:=Vector3(.6,0.,.8)
const CENTRE_002:=Vector3(2320.,0.,8220.)
var niveau:=0
const Halte=preload("res://plateau/halte.gd")
var halte:Halte
var registre:Dictionary={}
var verre:ShaderMaterial
var entree_vallee_ms:Dictionary={}

func tour_005() -> bool:
	return niveau>0 and entree==Karluin.PARVIS

func entrer_cristal(acces:int) -> void:
	Cristal.installer(self,acces)

func _haut() -> Vector3:
	if tour_005(): return Cristal.palier(plan,Cristal.SORTIE)
	var a:Array=plan.axe[-1]
	# Dans le premier plan historique du 001, le dernier point de l’axe
	# est ajouté après les cotes. La volée porte l’altitude du palier.
	var y:float=plan.volees[-1][4] if entree==42 and niveau==1 else plan.cotes[-1]
	return Vector3(a[0],y,a[1])

func _bas() -> Vector3:
	if tour_005(): return Cristal.palier(plan,Cristal.BAS)
	var a:Array=plan.axe[0]
	return Vector3(a[0],0.,a[1])

func tour_002() -> bool:
	return niveau>0 and entree==Urbus.PARVIS

func tour_003() -> bool:
	return niveau>0 and entree==Zumfut.PARVIS

func tour_004() -> bool:
	return niveau>0 and entree==Rovia.PARVIS

func tour_propre() -> bool:
	return niveau>0 and TOURS.has(entree)

func nombre_niveaux() -> int:
	return TOURS[entree].nombre if tour_propre() else 20

func plateau() -> int:
	if tour_propre(): return TOURS[entree].plateau
	if paysage: return Atlas.SITES[site].RANG
	if ruines or tour_005(): return 5
	if canaux: return 4
	if foret or tour_003(): return 3
	if vallee or tour_002(): return 2
	return 1

func _porche(delta:Vector3,exterieur:bool) -> bool:
	var d:=delta.dot(AXE_002)
	return absf(delta.y)<.49 and d>=(1. if exterieur else -.01) and d<=7. and absf(delta.dot(Vector3(.8,0.,-.6)))<2.35

func _palier(p:Vector3) -> int:
	if tour_005(): return Cristal.proche(plan,p-salle.position)
	if vallee:
		var action:=galerie.proche(p-salle.position)
		if action>=0 or galerie.active(): return action
		if _porche(p-salle.position-SEUIL_002,true): return PARVIS
		var q:=p-salle.position-vallee.position(Urbus.FALAISE)
		return DESCENTE if absf(q.y)<.51 and absf(q.x)<2.05 and absf(q.z)<1.46 else -1
	var ici:=p-salle.position
	if tour_002() and niveau==1 and _porche(ici+CENTRE_002-SEUIL_002,false): return DESCENTE
	if (niveau>1 or tour_003() or tour_propre()) and ici.distance_to(_bas())<1.85: return DESCENTE
	var d:=ici-_haut()
	if absf(d.y)<.182 and d.length()<1.77:
		if tour_propre() and niveau==nombre_niveaux(): return TOURS[entree].fin
		if tour_003() and niveau==20: return BARQUE
		return RACINES if tour_002() and niveau==20 else MONTEE
	return -1

func changer_niveau(sens:int) -> void:
	if tour_005(): return
	var autre:=tour_002()
	var sombre:=tour_003()
	var porte:=entree if tour_propre() else -1
	var n:=niveau+sens if not vallee else 20
	if porte>=0 and n==0:
		_vers_parvis(porte,true)
		return
	if TOURS.has(porte) and TOURS[porte].get("local",false) and n>nombre_niveaux():
		var fin:int=TOURS[porte].fin
		if RACCORDS.has(fin): vers_atlas(RACCORDS[fin].arrivee.SEUIL)
		return
	if porte==Rovia.PARVIS and n>nombre_niveaux():
		vers_karluin(Karluin.SEUIL)
		return
	if sombre and n==0:
		vers_zumfut(Zumfut.PARVIS,true)
		return
	if sombre and n>20:
		vers_rovia(Rovia.SEUIL)
		return
	if autre and n==0:
		vers_urbus(Urbus.PARVIS,true)
		return
	if autre and n>20: return
	if n==21:
		vers_urbus(Urbus.FALAISE)
		return
	if n<1 or n>nombre_niveaux(): return
	var voile:=fondu
	if actif(): liberer(true)
	fondu=voile
	entrer(porte if porte>=0 else (Zumfut.PARVIS if sombre else (Urbus.PARVIS if autre else 42)),n,sens<0)

func _vers_parvis(id:int,retour:=false) -> void:
	if Atlas.destination(id)!="": vers_atlas(id,retour)
	elif id==Rovia.PARVIS: vers_rovia(id,retour)

func _quitter_palier(n:int,retour:bool) -> void:
	var q:=_haut() if retour else _bas()
	var voisin:Array=plan.axe[-2 if retour else 1]
	if not retour:
		# Certaines galeries repartent exactement dans l'axe du palier bas.
		var issue:Array=plan.axe[2]
		var horizon:=Vector2(issue[0]-voisin[0],issue[1]-voisin[1]).normalized()
		var premier:=Vector2(voisin[0]-q.x,voisin[1]-q.z)
		if premier.dot(horizon)<-1.: voisin=issue
		else: voisin=[voisin[0]+horizon.x*2.6,voisin[1]+horizon.y*2.6]
	var dir:=Vector3(voisin[0]-q.x,0.,voisin[1]-q.z)
	if plan.has("regard_bas") and plan.has("regard_haut"):
		var regard:Array=plan.regard_haut if retour else plan.regard_bas
		dir=Vector3(regard[0],0.,regard[1])
	joueur.placer(salle.position+q+Vector3.UP*.063,atan2(-dir.x,-dir.z),-.247 if retour else -.087,true)
	jeu.interface.hud.lieu(plan.nom)
	var aide:="Suis les chevrons    ·    M   Plan de la tour"
	if retour:
		if n==nombre_niveaux(): aide="Descends le colimaçon    ·    M   Plan" if tour_004() else "Prends le colimaçon à droite    ·    M   Plan"
		elif n>1: aide="Vers le niveau %d    ·    Tab   Mini-carte"%(n-1)
		elif entree==Stachion.PARVIS: aide="Retour au désert    ·    M   Plan"
		elif entree==Friben.PARVIS: aide="Retour au lac    ·    M   Plan"
		elif entree==Lexio.PARVIS: aide="Retour aux aiguilles    ·    M   Plan"
		else: aide="Retour au quai du canyon    ·    M   Plan" if tour_004() else "Retour à la porte sud    ·    M   Plan"
	jeu.interface.hud.avis(aide,3.7)
const SEUILS := {
	17:["Grotte",0,"Grotte d’Horunka", "Bouche sud",Vector2(-441,-1360),Vector2.DOWN],
	33:["Grotte",1,"Grotte d’Horunka", "Belvédère",Vector2(-283,-1701),Vector2.UP],
	49:["Medai",0,"Ruines de Medai", "Porte en ruine",Vector2(5126,-1810),Vector2(-.628793,.777573)],
	50:["Medai",1,"Ruines de Medai", "Portique supérieur",Vector2(4964,-2009),Vector2(.522687,-.852525)],
	42:["Tour",0,"Tour du labyrinthe", "Entrée du niveau 1",Vector2(2751,-4351),Vector2.DOWN]
}
const MAT = preload("res://rendu/matieres.gd")
const SURFACE = preload("res://plateau/passages.gdshader")
var joueur:CharacterBody3D
var jeu:Node3D
var site := ""
var plan:Dictionary={}
var salle:Node3D
var surface:ShaderMaterial
var jour:ShaderMaterial
var rais:ShaderMaterial
var lampe_allumee:=true
var lanterne:OmniLight3D
var lumieres:Dictionary={}
var mur_cache:AnimatableBody3D
var proche:=Vector3.INF

var bascule:=-1
var fondu:=.0
var entree:=-1

func installer(app:Node3D) -> void:
	jeu=app
	halte=Halte.new(jeu.test)
	joueur=jeu.joueur
	monde=jeu.village
	dossier="res://art/passages/"
	name="Passages"
	interieurs.installer(monde._json("interieurs_001"),Interieurs001.Adresses.lire_index())

func actif() -> bool:
	return not site.is_empty()

func titre() -> String:
	if interieurs.numeros.has(entree): return plan.nom
	if galerie.active(): return "Urbus   ·   Maison du nord et galerie"
	if paysage or tour_005() or ruines or canaux or foret or vallee or niveau>1 or tour_002() or tour_003() or tour_propre(): return plan.nom
	return SEUILS[entree][2] if actif() else ""

func position_seuil(id:int, interieur:bool) -> Vector3:
	var d:Array=SEUILS[id]
	if not interieur:
		var q:Vector2=d[4]
		var point:=Vector3(q.x,0.,q.y)
		point.y=monde.altitude(point,true)
		return point
	var i:=0 if d[1]==0 else -1
	var uv:Array=plan.axe[i]
	return salle.position+Vector3(uv[0],plan.cotes[i],uv[1])

func trouver() -> int:
	if joueur.libre or joueur.mode_vr: return -1
	if paysage:
		var action:=paysage.proche(joueur.position)
		if action<0: return -1
		if action==Stachion.SEUIL: return Cristal.SORTIE
		for cle:int in RACCORDS:
			if action==RACCORDS[cle].arrivee.SEUIL: return cle
		if PORTES.values().has(action): return PORTES.find_key(action)
		return -1
	if ruines:
		var action:=ruines.proche(joueur.position)
		if action==Karluin.PARVIS: return Cristal.BAS
		if action==Karluin.HAUT: return Cristal.RONDE
		return DESCENTE if action==Karluin.SEUIL else -1
	if canaux:
		var action:=canaux.proche(joueur.position)
		if action==Rovia.PARVIS: return TOUR_GRANIT
		return DESCENTE if action==Rovia.SEUIL else -1
	if foret:
		var action:=foret.proche(joueur.position)
		if action==Zumfut.PARVIS: return TOUR_SOMBRE
		return DESCENTE if action==Zumfut.SEUIL else -1
	var p:Vector3=joueur.position
	if vallee or niveau>0:
		var interieur:=_palier(p)
		if interieur>=0 or tour_005() or niveau>1 or vallee or tour_002() or tour_003() or tour_propre(): return interieur
	var seuil_001:=interieurs.proche(self,p)
	if seuil_001>=0: return seuil_001
	var xz:=Vector2(p.x,p.z)
	for id:int in SEUILS:
		var a:Array=SEUILS[id]
		if actif():
			if a[0]!=site: continue
			var porte:=position_seuil(id,true)
			if p.distance_squared_to(porte)<15.21: return id
		else:
			var ecart:Vector2=xz-a[4]
			if ecart.length_squared()>144.: continue
			var avant:Vector2=a[5]
			var recul:=avant.dot(ecart)
			var largeur:=5.97 if id==42 else (3.53 if id in [49,50] else 2.92)
			if recul< -10.59 or recul>5.85 or absf(avant.cross(ecart))>largeur: continue
			if absf(p.y-position_seuil(id,false).y)<3.05: return id
	return -1

func _indication(id:int) -> String:
	if id<0:
		if galerie.active(): return ""
		if vallee:
			var vue:Vector3=joueur.mobile.global_position if joueur.libre else joueur.position
			if vallee.au_bord(vue-salle.position): return "Limite de la vallée    ·    M   Carte"
		return ""
	var bouton:="E / B" if joueur.manette>=0 else "E"
	if interieurs.numeros.has(id):
		var texte:=interieurs.indication(self,id)
		return bouton+"    "+texte if not texte.is_empty() else ""
	if vallee and Galerie.CONSEILS.has(id): return bouton+"    "+Galerie.CONSEILS[id]
	if id==Cristal.SORTIE and talpha:
		return bouton+"    Revenir dans la chambre du cristal    ·    Plateau 005" if joueur.camera.global_basis.z.dot(Stachion.SORTIE)>.09 else ""
	if id in [Cristal.BAS,Cristal.RONDE,Cristal.SORTIE]: return Cristal.indication(self,id,bouton)
	if id==PARVIS: return bouton+"    Entrer dans la tour du 002    ·    Niveau 1"
	if id==FORTERESSE:
		return bouton+"    Franchir la porte de la forteresse    ·    Plateau 005"
	if id==BARQUE:
		return bouton+"    Franchir la porte à la barque    ·    Plateau 004" if joueur.camera.global_basis.z.z>.05 else ""
	if RACCORDS.has(id):
		var lien:Dictionary=RACCORDS[id]
		var cible:Script=lien.arrivee
		if paysage and paysage.get_script()==cible:
			var precedent:Dictionary=TOURS[lien.depart]
			var retour:="    Revenir dans la %s    ·    Plateau %03d"%[String(precedent.titre).replace("Tour ","tour "),precedent.plateau]
			return bouton+retour if joueur.camera.global_basis.z.dot(cible.SORTIE)>.09 else ""
		if entree!=lien.depart or niveau!=nombre_niveaux(): return ""
		var avant:Array=plan.axe[-2]
		var dernier:Vector3=_haut()
		var sens:=Vector3(dernier.x-avant[0],0.,dernier.z-avant[1]).normalized()
		var texte_porte:="    Franchir la porte %s    ·    Plateau %03d"%[lien.titre,cible.RANG]
		return bouton+texte_porte if joueur.camera.global_basis.z.dot(sens)<-.04 else ""
	if PORTES.has(id) and TOURS.get(PORTES[id],{}).get("local",false):
		var modele:Script=Atlas.SITES[Atlas.destination(PORTES[id])]
		var nom_tour:=String(TOURS[PORTES[id]].titre)
		var etiquette:="    Entrer dans la %s    ·    Niveau 1"%nom_tour.replace("Tour ","tour ")
		return bouton+etiquette if joueur.camera.global_basis.z.dot(modele.AXE_TOUR)<-.05 else ""
	if id==TOUR_GRANIT:
		return bouton+"    Entrer dans la tour du sud    ·    Niveau 1" if joueur.camera.global_basis.z.z<-.05 else ""
	if id==TOUR_SOMBRE:
		if joueur.camera.global_basis.z.z<.05: return ""
		return bouton+"    Entrer dans la tour sombre    ·    Niveau 1"
	if id==RACINES: return bouton+"    Franchir la porte aux racines    ·    Plateau 003"
	if id==MONTEE:
		# Le regard porte déjà vers le nouvel escalier après une descente.
		var haut:=_haut()
		var avant:Array=plan.axe[-2]
		if Vector3(haut.x-avant[0],0.,haut.z-avant[1]).dot(-joueur.camera.global_basis.z)<-.14: return ""
		return bouton+("    Sortir sur le plateau 002    ·    Falaise d’Urbus" if niveau==nombre_niveaux() else "    Monter au niveau %d sur %d"%[niveau+1,nombre_niveaux()])
	if id==DESCENTE:
		if ruines:
			return bouton+"    Revenir dans la tour du sud    ·    Niveau 20" if joueur.camera.global_basis.z.dot(Karluin.NORD_EST)>.04 else ""
		if canaux:
			return bouton+"    Redescendre dans la tour sombre    ·    Niveau 20" if joueur.camera.global_basis.z.z>.05 else ""
		if niveau==1 and TOURS.get(entree,{}).get("local",false):
			var modele:Script=Atlas.SITES[Atlas.destination(entree)]
			return bouton+"    Sortir sur le parvis du %03d"%modele.RANG if joueur.camera.global_basis.z.dot(modele.AXE_TOUR)>.05 else ""
		if tour_004() and niveau==1:
			return bouton+"    Sortir sur le parvis du 004" if joueur.camera.global_basis.z.z>.05 else ""
		if foret:
			if joueur.camera.global_basis.z.z>-.05: return ""
			return bouton+"    Redescendre dans la tour du 002    ·    Niveau 20"
		if vallee:
			if joueur.camera.global_basis.z.z<.05: return ""
			return bouton+"    Revenir dans la tour    ·    Niveau 20"
		if tour_003() and niveau==1:
			return bouton+"    Sortir sur le parvis du 003" if joueur.camera.global_basis.z.z<-.05 else ""
		if tour_002() and niveau==1:
			return bouton+"    Sortir sur le parvis du 002" if joueur.camera.global_basis.z.dot(AXE_002)>.0 else ""
		var bas:=_bas()
		var apres:Array=plan.axe[1]
		var loin:Array=plan.axe[2]
		if Vector2(bas.x-apres[0],bas.z-apres[1]).dot(Vector2(loin[0]-apres[0],loin[1]-apres[1]))>0.:
			apres=loin
		if Vector3(bas.x-apres[0],0.,bas.z-apres[1]).dot(-joueur.camera.global_basis.z)<-.14: return ""
		return bouton+"    Descendre au niveau %d sur %d"%[niveau-1,nombre_niveaux()]
	if actif():
		var delta:Vector3=position_seuil(id,true)-joueur.position
		if delta.length_squared()>.61 and delta.dot(-joueur.camera.global_basis.z)<.05: return ""
	return bouton+"    "+(("Sortir    ·    "+SEUILS[id][3]) if actif() else ("Entrer    ·    "+SEUILS[id][2]))

func demander() -> void:
	if galerie.sens:
		galerie.sens=-galerie.sens
		joueur.tangage=-joueur.tangage
		joueur.camera.rotation.x=joueur.tangage
		return
	if fondu<=0. and bascule<0 and joueur.is_on_floor():
		bascule=trouver()
		if interieurs.numeros.has(bascule) and _indication(bascule).is_empty(): bascule=-1
		if RACCORDS.has(bascule) or bascule in [TOUR_NACRES,TOUR_AIGUILLES,BARQUE,TOUR_SOMBRE,TOUR_GRANIT,TOUR_DUNES,FORTERESSE,Cristal.BAS,Cristal.RONDE,Cristal.SORTIE] or (bascule==DESCENTE and (ruines or canaux or foret or ((tour_002() or tour_003() or tour_propre()) and niveau==1))):
			if _indication(bascule).is_empty(): bascule=-1
		if vallee and bascule==Galerie.CACHE:
			galerie.ouvrir()
			bascule=-1
		elif vallee and bascule==Galerie.ECHELLE:
			galerie.grimper(self,1)
			bascule=-1
		if bascule>=0: joueur.velocity=Vector3.ZERO

func transition(dt:float) -> bool:
	var hud:Control=jeu.interface.hud
	if interieurs.focale_libre and not joueur.libre: interieurs.restituer(joueur)
	if galerie.active() and fondu<=0. and bascule<0 and galerie.avancer(self,dt): return true
	if bascule>=0:
		fondu=minf(1.,fondu+dt*5.2)
		if fondu>=1.:
			var id:=bascule
			bascule=-1
			if vallee and id>=Galerie.MAISON and id<=Galerie.CRETE:
				galerie.changer(self,id)
			elif PORTES.has(id):
				var etat:=fondu
				liberer(true)
				fondu=etat
				entrer(PORTES[id])
			elif RACCORDS.has(id):
				var lien:Dictionary=RACCORDS[id]
				if paysage and paysage.get_script()==lien.arrivee:
					var etat:=fondu
					liberer(true)
					fondu=etat
					entrer(lien.depart,TOURS[lien.depart].nombre,true)
				else:
					vers_atlas(lien.arrivee.SEUIL)
			elif id==Cristal.SORTIE:
				if tour_005(): vers_stachion(Stachion.SEUIL)
				elif talpha: entrer_cristal(Cristal.SORTIE)
			elif id in [Cristal.BAS,Cristal.RONDE]:
				if tour_005(): vers_karluin(Karluin.HAUT if id==Cristal.RONDE else Karluin.PARVIS,true)
				else: entrer_cristal(id)
			elif id==FORTERESSE:
				vers_karluin(Karluin.SEUIL)
			elif id==BARQUE:
				vers_rovia(Rovia.SEUIL)
			elif id==RACINES:
				vers_zumfut(Zumfut.SEUIL)
			elif (foret or canaux or ruines) and id==DESCENTE:
				var parvis:=Rovia.PARVIS if ruines else (Zumfut.PARVIS if canaux else Urbus.PARVIS)
				var etat:=fondu
				liberer(true)
				fondu=etat
				entrer(parvis,20,true)
			elif id==MONTEE or id==DESCENTE:
				changer_niveau(1 if id==MONTEE else -1)
			elif actif():
				sortir(id)
			else:
				entrer(id)
	elif fondu>0.:
		fondu=maxf(0.,fondu-dt*2.9)
	hud.voile=fondu
	hud.passage=_indication(trouver()) if fondu<=0. else ""
	if fondu>0. or hud.voile>0.: hud.queue_redraw()
	return bascule>=0 or fondu>.89

func lieu(p:Vector3) -> String:
	if paysage: return paysage.lieu(p)
	if ruines: return ruines.lieu(p)
	if tour_005(): return Cristal.nom(p.y-salle.position.y)
	if not actif(): return ""
	if canaux: return canaux.lieu(p)
	if interieurs.numeros.has(entree): return interieurs.lieu(plan,p-salle.position)
	if foret: return foret.lieu(p)
	if galerie.active():
		var q:=p-salle.position
		if q.z< -137. and q.x< -48.: return "Puits de la crête"
		if q.z< -100.: return "Galerie du nord"
		if q.z< -95.: return "Les vingt marches"
		return "Maison du nord"
	if tour_003() and niveau==20:
		var q:=p-salle.position
		if q.y>12.41 and q.distance_to(_haut())<6.56: return "La porte à la barque"
		if Vector2(q.x+4.83,q.z-6.69).length()<7.08: return "La spirale"
	if tour_004() and niveau==20:
		var q:=p-salle.position
		if q.y>12.29: return "Porte du 005"
		if q.z<8.51: return plan.stations[3][0]
		if q.z<44.8: return "La chambre des eaux"
		if q.z<48.8: return "Les grands battants"
		if q.z<74.1: return "La rotonde"
		return "Descente au niveau 19"
	if tour_002() and niveau==20:
		var cote:=p.y-salle.position.y
		var local:=p-salle.position
		if cote>12.31 and local.distance_to(_haut())<9.5: return "Porte aux racines"
		if Vector2(local.x,local.z).distance_to(Vector2(0.,-116.))<9.5 and cote<1.6:
			return "Départ de la montée"
		if Vector2(local.x,local.z).length()>111. and cote>.16:
			var quart:=clampi(roundi(cote/3.15),0,3)
			return "Galerie des racines" if quart==0 or cote>11.1 else plan.stations[3+quart][0]
	var ici:=Vector2(p.x-salle.position.x,p.z-salle.position.z)
	var mini:=9.4
	var nom:=""
	for t:Array in plan.stations:
		var d:=ici.distance_to(Vector2(t[1],t[2]))
		if d<mini:
			mini=d
			nom=t[0]
	if niveau>0 and niveau<nombre_niveaux() and p.y-salle.position.y>_haut().y-.2: return "Palier du niveau %d"%(niveau+1)
	if niveau>1 and not nom.is_empty(): return "%02d   ·   "%niveau+nom
	return nom

func _matiere(issue:bool) -> ShaderMaterial:
	var mat:=ShaderMaterial.new()
	mat.shader=SURFACE
	mat.set_shader_parameter("bruit",monde.ambiance.bruit)
	mat.set_shader_parameter("lieu",-3 if site=="Zumfut" else ["Grotte","Medai","Tour"].find(site))
	mat.set_shader_parameter("ouverture",issue)
	mat.set_shader_parameter("salle_du_trone",niveau==20 and plateau()==1)
	mat.set_shader_parameter("arene_002",niveau==20 and tour_002())
	for parametre:String in MAT.PLANS.values():
		mat.set_shader_parameter(parametre,monde.terre.get_shader_parameter(parametre))
	return mat

func _ambiance() -> Environment:
	var e:=Environment.new()
	e.background_mode=Environment.BG_COLOR
	e.background_color=Color("0c151d")
	e.ambient_light_source=Environment.AMBIENT_SOURCE_COLOR
	e.ambient_light_color=Color("91a5bd") if site=="Grotte" else Color("98afc4")
	e.ambient_light_energy=.177 if site=="Grotte" else (.245 if site=="Medai" else .19)
	e.reflected_light_source=Environment.REFLECTION_SOURCE_DISABLED
	e.tonemap_mode=Environment.TONE_MAPPER_ACES
	e.tonemap_exposure=.965
	e.tonemap_white=4.
	e.fog_enabled=true
	e.fog_density=.017 if site=="Grotte" else .0123
	e.fog_light_color=Color("719096") if site=="Medai" else Color("58748e")
	e.fog_light_energy=.327
	if niveau>1 or tour_002() or tour_003() or tour_propre():
		e.ambient_light_color=Color("abb9d1").lerp(Color(plan.lueur),.17)
		e.ambient_light_energy=.239
		e.fog_light_color=Color("505882").lerp(Color(plan.pierre),.322)
		e.fog_density=.008 if niveau==nombre_niveaux() else .011
		e.fog_light_energy=.236
	e.fog_sky_affect=0.
	e.glow_enabled=true
	e.glow_intensity=.395
	e.glow_bloom=.033
	e.glow_blend_mode=Environment.GLOW_BLEND_MODE_ADDITIVE
	return e

func regler() -> void:
	if not actif(): return
	var opt:Dictionary=jeu.profil.donnees
	if paysage:
		paysage.regler(self,opt)
		return
	if ruines:
		ruines.regler(self,opt)
		return
	if canaux:
		canaux.regler(self,opt)
		return
	if interieurs.numeros.has(entree):
		Interieurs001.regler(self,Portees.niveau(opt),opt.ombres>0,opt.soir)
		return
	if foret:
		rais.set_shader_parameter("soir",opt.soir)
		surface.set_shader_parameter("soir",opt.soir)
		surface.set_shader_parameter("qualite",Portees.niveau(opt))
		foret.regler(self,opt)
		return
	if vallee:
		surface.set_shader_parameter("soir",opt.soir)
		surface.set_shader_parameter("qualite",Portees.niveau(opt))
		vallee.regler(self,opt)
		return
	for mat:ShaderMaterial in [surface,jour]:
		mat.set_shader_parameter("soir",opt.soir)
		mat.set_shader_parameter("qualite",Portees.niveau(opt))
	rais.set_shader_parameter("soir",opt.soir)
	var e:Environment=joueur.camera.environment
	e.ssao_enabled=Portees.niveau(opt)>=2
	e.ssao_radius=1.042
	e.ssao_intensity=2.46
	e.glow_enabled=Portees.niveau(opt)>=1
	lanterne.shadow_enabled=opt.ombres>0
	lanterne.shadow_bias=.046
	lanterne.shadow_normal_bias=.53
	proche=Vector3.INF

func _coque(banque:Dictionary) -> void:
	var corps_fixe:=StaticBody3D.new()
	corps_fixe.collision_layer=COUCHE
	corps_fixe.collision_mask=0
	salle.add_child(corps_fixe)
	for nom:String in banque:
		var mesh:Mesh=banque[nom]
		if vallee and (nom.begins_with("Galerie") or nom.begins_with("AppuisGalerie")): continue
		if vallee and nom.begins_with("AppuisVolee"):
			vallee.poser_volee(corps_fixe,mesh)
			continue
		# Les contacts ordinaires ont été lus directement dans les GLB.
		# La galerie et les volées conservent leurs traitements ci-dessus.
		if vallee and sol_urbus and nom.begins_with("Appuis"): continue
		var terrain:=nom.begins_with("Relief") and not (vallee and (nom.ends_with("_Fond") or (sol_urbus and nom.begins_with("Relief_"))))
		if nom.begins_with("Appuis") or terrain or (vallee and nom in ["Roches","Porte"]):
			var forme:=CollisionShape3D.new()
			var f:=mesh.create_trimesh_shape()
			f.backface_collision=true
			forme.shape=f
			corps_fixe.add_child(forme)
		if nom.begins_with("Appuis"): continue
		if tour_004() and nom.begins_with("PierreLevante"):
			mur_cache=AnimatableBody3D.new()
			mur_cache.collision_layer=COUCHE
			mur_cache.collision_mask=0
			salle.add_child(mur_cache)
			var dormant:=CollisionShape3D.new()
			var volume:=BoxShape3D.new()
			volume.size=Vector3(.229,2.97,2.789)
			dormant.shape=volume
			dormant.position=Vector3(2.078,1.48,-6.)
			mur_cache.add_child(dormant)
			var dalle:=MeshInstance3D.new()
			dalle.mesh=mesh
			dalle.material_override=surface
			mur_cache.add_child(dalle)
			continue
		var m:=MeshInstance3D.new()
		m.mesh=mesh
		if vallee and nom=="Tour002_Lointaine": vallee.tour=m
		m.material_override=jour if nom.begins_with("Issues") else surface
		if tour_005() and nom.begins_with("Obsidienne"):
			m.material_override=Cristal.matiere()
		if tour_004() and nom.begins_with("Deversoir"):
			var eau:=ShaderMaterial.new()
			eau.shader=preload("res://plateau/deversoir.gdshader")
			eau.set_shader_parameter("bruit",monde.ambiance.bruit)
			m.material_override=eau
			m.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		if foret and (nom.begins_with("Chute003") or nom.begins_with("Ecume003")):
			m.material_override=foret.chutes[1 if nom.begins_with("Ecume003") else 0]
			m.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		if foret and nom=="MoulinAiles":
			foret.ailes=m
			m.position=Vector3(645.,28.72,-2103.521)
		if foret and nom.begins_with("Vasque"):
			m.material_override=foret.eau
			m.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		if vallee and (nom.begins_with("Relief_") or nom=="TablierSud"): m.material_override=vallee.prairie
		if vallee and (nom in ["Roches","Talus","GresSpire","GresLevre","GresBelvedere","GresBalcon","CornicheArbresClairs"] or nom.begins_with("GresSavane") or nom.begins_with("GresSud")): m.material_override=vallee.gres
		if vallee and nom in ["MareRoseaux","MareMassette"]: m.material_override=vallee.roseaux
		if vallee and nom in ["EauTravertin","FilsTravertin","EauCiterne","EauPuits","EauOcres","SourceMesa"]:
			m.material_override=vallee.gours["FiletsArgent" if nom=="FilsTravertin" else "GoursEau"]
			m.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		if vallee and vallee.gours.has(nom):
			m.material_override=vallee.gours[nom]
			m.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		if vallee and nom=="MareSurface":
			m.material_override=vallee.mare
			m.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		if vallee and nom in ["EauAbreuvoir","EauSourceTaran"]:
			var eau:=ShaderMaterial.new()
			eau.shader=preload("res://plateau/abreuvoir.gdshader")
			eau.set_shader_parameter("bruit",monde.ambiance.bruit)
			eau.set_shader_parameter("taran",nom=="EauSourceTaran")
			m.material_override=eau
			m.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		if nom.begins_with("Vitraux"):
			verre=ShaderMaterial.new()
			verre.shader=preload("res://plateau/verre.gdshader")
			verre.set_shader_parameter("bruit",monde.ambiance.bruit)
			m.material_override=verre
			m.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		if nom.begins_with("Voiles"):
			m.material_override=rais
			m.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		m.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
		salle.add_child(m)

func _motifs() -> void:
	# La boite de visibilité d'un lot ne couvre qu'une galerie voisine.
	for nom:String in plan.motifs:
		var lots:={}
		for t:Array in plan.motifs[nom]:
			var cellule:=Vector2i(floori(t[0]/37.),floori(t[2]/37.))
			if not lots.has(cellule): lots[cellule]=[]
			var axes:=Basis(Vector3.UP,-t[3])*Basis.from_scale(Vector3(t[4],t[5],t[6]))
			lots[cellule].append(Transform3D(axes,Vector3(t[0],t[1],t[2])))
		for poses:Array in lots.values():
			var mm:=MultiMesh.new()
			mm.transform_format=MultiMesh.TRANSFORM_3D
			if tour_propre(): mm.mesh=banques[TOURS[entree].serie+"_parures"][nom]
			else: mm.mesh=banques.motifs[nom] if banques.motifs.has(nom) else banques.parures[nom]
			mm.instance_count=poses.size()
			for i in poses.size(): mm.set_instance_transform(i,poses[i])
			var m:=MultiMeshInstance3D.new()
			m.multimesh=mm
			m.material_override=surface
			m.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
			salle.add_child(m)

func _foyer(couleur:String,portee:float,energie:float) -> OmniLight3D:
	var l:=OmniLight3D.new()
	l.light_color=Color(couleur)
	l.omni_range=portee
	l.omni_attenuation=1.24
	l.light_energy=energie
	l.light_specular=.45
	salle.add_child(l)
	return l

func suivre(oeil:Vector3,_pied:=Vector3.ZERO,force:=false) -> void:
	if not actif(): return
	var q:=oeil-salle.position
	lanterne.position=q+Vector3.DOWN*.16
	if interieurs.numeros.has(entree):
		# Les tons de la pièce suivent le déplacement des yeux.
		Interieurs001.lumiere(self,q)
	if galerie.active(): return
	if sol_urbus: sol_urbus.suivre(q,joueur.position-salle.position)
	if vallee: vallee.suivre(q)
	if foret: foret.suivre(q,joueur.position,force)
	if canaux: canaux.suivre(q,joueur.position,force)
	if paysage: paysage.suivre(q,joueur.position,force)
	if ruines: ruines.suivre(q,joueur.position,force)
	if is_instance_valid(mur_cache):
		# La branche est dans le prolongement de la salle cachée. Traverser
		# la galerie ou voler au-dessus du seuil ne suffit pas à la révéler.
		var pied:Vector3=joueur.position-salle.position
		var face:=pied.x>.128 and pied.x<4.786 and absf(pied.z+6.)<1.646
		var ouverture:=1. if face else .0
		if face and absf(pied.x-2.)<.82: mur_cache.position.y=3.159
		else: mur_cache.position.y=move_toward(mur_cache.position.y,ouverture*3.159,12.6*get_physics_process_delta_time())
	if force or q.distance_squared_to(proche)>4.:
		proche=q
		var rayon:=30. if tour_005() else (57. if site=="Tour" else 72.)
		for i in plan.lumieres.size():
			var t:Array=plan.lumieres[i]
			var a:=Vector3(t[0],t[1],t[2])
			var d:=a.distance_to(q)
			if d<rayon+float(t[4]):
				if not lumieres.has(i):
					var l:=_foyer(t[3],t[4],t[5])
					l.position=a
					lumieres[i]=l
				lumieres[i].light_energy=t[5]*(1.-smoothstep(rayon-19.,rayon,d))
			elif lumieres.has(i):
				lumieres[i].queue_free()
				lumieres.erase(i)
	var temps:=Time.get_ticks_msec()*.001
	for i:int in lumieres:
		var t:Array=plan.lumieres[i]
		var l:OmniLight3D=lumieres[i]
		if t[6]>0. and l.position.distance_squared_to(q)<625.:
			var f:float=temps*t[6]+i*3.781
			l.light_energy=t[5]*(1.+.054*sin(f*2.1)+.038*sin(f*3.77))


func vers_stachion(id:int,retour:=false) -> void:
	if Stachion.destination(id): vers_atlas(id,retour)

func vers_atlas(id:int,retour:=false) -> void:
	var nom:=Atlas.destination(id)
	if nom.is_empty(): return
	var modele:Script=Atlas.SITES[nom]
	if not paysage or site!=nom:
		var secteur:Paysage=modele.new()
		if not secteur.preparer(monde._json(nom.to_lower())):
			jeu.interface.hud.avis("Plan de "+nom+" indisponible")
			return
		var voile:=fondu
		if actif(): liberer()
		fondu=voile
		site=nom
		paysage=secteur
		plan=paysage.plan
		salle=Node3D.new()
		salle.name=site
		add_child(salle)
		monde.plateau.suspendre()
		monde.hide()
		monde.set_process(false)
		dossier="res://art/"+nom.to_lower()+"/"
		paysage.construire(self)
		lanterne=_foyer("ffe5b6",6.,.94)
		joueur.collision_mask=COUCHE
		regler()
		jeu.son.passage(site,plan)
	entree=id
	lanterne.visible=false
	proche=Vector3.INF
	var cible:Vector3=modele.position(plan,id)
	var cap:float=modele.direction(plan,id)+(PI if retour else .0)
	joueur.placer(cible,cap,-.062 if retour else plan.poses[id-modele.SEUIL][5],true)
	paysage.suivre(cible,cible,true)
	jeu.interface.hud.guide=null
	jeu.interface.hud.passage=""
	jeu.interface.hud.lieu(plan.nom)
	var titre_lieu:String=plan.stations[id-modele.SEUIL][0]
	jeu.interface.hud.avis(titre_lieu+"    ·    M   Carte",4.4)
	jeu.journal.ecrire("arrivee_%03d"%modele.RANG,{"site":site,"repere":id})

func vers_karluin(id:int,retour:=false) -> void:
	if not Karluin.destination(id): return
	if not ruines:
		var secteur:=Karluin.new()
		if not secteur.preparer(monde._json("karluin")):
			jeu.interface.hud.avis("Plan des ruines indisponible")
			return
		var voile:=fondu
		if actif(): liberer()
		fondu=voile
		site="Karluin"
		ruines=secteur
		plan=ruines.plan
		salle=Node3D.new()
		salle.name=site
		add_child(salle)
		monde.plateau.suspendre()
		monde.hide()
		monde.set_process(false)
		dossier="res://art/karluin/"
		ruines.construire(self)
		lanterne=_foyer("ffe5b6",6.,.94)
		joueur.collision_mask=COUCHE
		regler()
		jeu.son.passage(site,plan)
	entree=id
	lanterne.visible=false
	proche=Vector3.INF
	var cible:=Karluin.position(plan,id)
	var cap:=Karluin.direction(plan,id)+(PI if retour else .0)
	joueur.placer(cible,cap,-.062 if retour else plan.poses[id-Karluin.SEUIL][5],true)
	ruines.suivre(cible,cible,true)
	jeu.interface.hud.guide=null
	jeu.interface.hud.passage=""
	jeu.interface.hud.lieu(plan.nom)
	var titre_lieu:String=plan.stations[id-Karluin.SEUIL][0]
	jeu.interface.hud.avis(titre_lieu+"    ·    M   Carte",4.4)
	jeu.journal.ecrire("arrivee_005",{"site":site,"repere":id})

func vers_rovia(id:int,retour:=false) -> void:
	if not Rovia.destination(id): return
	if not canaux:
		var secteur:=Rovia.new()
		if not secteur.preparer(monde._json("rovia")):
			jeu.interface.hud.avis("Plan des canaux indisponible")
			return
		var voile:=fondu
		if actif(): liberer()
		fondu=voile
		site="Rovia"
		canaux=secteur
		plan=canaux.plan
		salle=Node3D.new()
		salle.name=site
		add_child(salle)
		monde.plateau.suspendre()
		monde.hide()
		monde.set_process(false)
		dossier="res://art/rovia/"
		canaux.construire(self)
		lanterne=_foyer("ffe5b6",6.,.94)
		joueur.collision_mask=COUCHE
		regler()
		jeu.son.passage(site,plan)
	entree=id
	lanterne.visible=false
	proche=Vector3.INF
	canaux.galerie.placer(id in plan.sous_roche)
	var cible:=Rovia.position(plan,id)
	joueur.placer(cible,.27 if retour else Rovia.direction(plan,id),-.062 if retour else plan.poses[id-Rovia.SEUIL][5],true)
	canaux.suivre(cible,cible,true)
	jeu.interface.hud.guide=null
	jeu.interface.hud.passage=""
	jeu.interface.hud.lieu(plan.nom)
	var titre_lieu:String=plan.stations[id-Rovia.SEUIL][0]
	jeu.interface.hud.avis(("Descends vers la rive    ·    La barque prend le relais au fil de l’eau" if id==Rovia.SEUIL else titre_lieu)+"    ·    M   Carte",5.2)
	jeu.journal.ecrire("arrivee_004",{"site":site,"repere":id})

func vers_zumfut(id:int,retour:=false) -> void:
	if not Zumfut.destination(id): return
	if not foret:
		var secteur:=Zumfut.new()
		if not secteur.preparer(monde._json("zumfut")):
			jeu.interface.hud.avis("Plan de la forêt indisponible")
			return
		var voile:=fondu
		if actif(): liberer()
		fondu=voile
		site="Zumfut"
		foret=secteur
		plan=foret.plan
		salle=Node3D.new()
		salle.name=site
		add_child(salle)
		monde.plateau.suspendre()
		monde.hide()
		monde.set_process(false)
		surface=_matiere(false)
		rais=ShaderMaterial.new()
		rais.shader=preload("res://plateau/rais.gdshader")
		rais.set_shader_parameter("bruit",monde.ambiance.bruit)
		dossier="res://art/zumfut/"
		var lots:=["sylve","entree","marche","septentrion","atelier","echoppes","camp_sud","camp_rive","camp_nord","borne","grotte","auges","dedale","levant_vert","couchant","chaumes","lauzes","dessell","rives","arete","passe","cuvette_verte","voile","galets","moulin","colliers","sureau","basalte"]
		for cle:String in lots: _preparer(cle)
		for cle:String in lots: _charger(cle,true)
		if not banques.has_all(lots):
			liberer()
			joueur.repartir(42)
			jeu.interface.hud.avis("Décors du 003 indisponibles")
			return
		foret.construire(self)
		for cle:String in lots:
			if cle not in ["sylve","chaumes","lauzes"]: _coque(banques[cle])
		lanterne=_foyer("ffe5b6",6.,.94)
		joueur.collision_mask=COUCHE
		regler()
		jeu.son.passage(site,plan)
	entree=id
	lanterne.visible=false
	proche=Vector3.INF
	var cible:=Zumfut.position(plan,id)
	foret.suivre(cible,cible,true)
	joueur.placer(cible,PI-.083 if retour else Zumfut.direction(plan,id),-.062 if retour else plan.poses[id-Zumfut.SEUIL][5],true)
	jeu.interface.hud.guide=null
	jeu.interface.hud.passage=""
	jeu.interface.hud.lieu(plan.nom)
	var titre_lieu:String=plan.stations[id-Zumfut.SEUIL][0]
	jeu.interface.hud.avis(("Vers Zumfut    ·    Suis le chemin de pierre" if id==Zumfut.SEUIL else titre_lieu)+"    ·    M   Carte",4.7)
	jeu.journal.ecrire("arrivee_003",{"site":site,"repere":id})

func vers_urbus(id:int,depuis_tour_002:=false) -> void:
	var debut:=Time.get_ticks_usec()
	# Un déplacement de surface sur le même disque réemploie le décor et
	# les plans. La galerie et les transitions entre étages gardent leur
	# propre cycle de libération des appuis, des plans et de la caméra.
	if vallee and site=="Urbus" and not depuis_tour_002 and not galerie.active() and bascule<0 and fondu<=0.:
		entree=id
		lanterne.visible=false
		jeu.interface.hud.passage=""
		_presenter_vallee(id,false)
		jeu.journal.ecrire("trajet_002",{"repere":id,"duree_ms":(Time.get_ticks_usec()-debut)*.001})
		return
	var d:Dictionary=monde._json("urbus")
	var attente_avant:=fondu
	if actif(): liberer()
	dossier="res://art/urbus/"
	var lecture:=Time.get_ticks_usec()
	for cle in ["vallee","quartiers","ouest","sud","levant","marome","bassin","cuvette","defile","foret","chaussee","taran","mare","brume","craie","falun","centre","flanc","terrasses","dunes","sables","talweg","oued","jardin","tranche"]: _preparer(cle)
	_charger("vallee",true)
	_charger("quartiers",true)
	_charger("ouest",true)
	_charger("sud",true)
	_charger("levant",true)
	_charger("marome",true)
	_charger("bassin",true)
	_charger("cuvette",true)
	_charger("defile",true)
	_charger("foret",true)
	_charger("chaussee",true)
	_charger("taran",true)
	_charger("mare",true)
	_charger("brume",true)
	_charger("craie",true)
	for cle in ["falun","centre","flanc","terrasses","dunes","sables","talweg","oued","jardin","tranche"]: _charger(cle,true)
	if not banques.has_all(["vallee","quartiers","ouest","sud","levant","marome","bassin","cuvette","defile","foret","chaussee","taran","mare","brume","craie","falun","centre","flanc","terrasses","dunes","sables","talweg","oued","jardin","tranche"]) or d.is_empty():
		jeu.interface.hud.avis("Vallée indisponible    ·    Vérifie les fichiers")
		banques.clear()
		dossier="res://art/passages/"
		joueur.repartir(42)
		return
	var charge:=Time.get_ticks_usec()
	fondu=attente_avant
	entree=id
	site="Urbus"
	plan=d
	salle=Node3D.new()
	salle.name=site
	salle.position=Vector3(plan.centre[0],0.,plan.centre[2])
	add_child(salle)
	surface=_matiere(false)
	vallee=Urbus.new()
	monde.plateau.suspendre()
	vallee.construire(self)
	var lots:=Time.get_ticks_usec()
	sol_urbus=SolUrbus.new()
	if sol_urbus.ouvrir(salle,COUCHE):
		sol_urbus.suivre(vallee.position(id),vallee.position(id))
	else:
		push_warning("Secteurs de collision du 002 absents ou invalides. Utilisation des maillages.")
		sol_urbus=null
		SolUrbus.troncs_de_secours(salle,COUCHE,plan)
	_coque(banques.vallee)
	var ville:=Time.get_ticks_usec()
	_coque(banques.ouest)
	var ouest:=Time.get_ticks_usec()
	_coque(banques.sud)
	var sud:=Time.get_ticks_usec()
	_coque(banques.levant)
	_coque(banques.marome)
	var marome:=Time.get_ticks_usec()
	_coque(banques.bassin)
	_coque(banques.cuvette)
	var cuvette:=Time.get_ticks_usec()
	_coque(banques.defile)
	_coque(banques.foret)
	var foret:=Time.get_ticks_usec()
	_coque(banques.chaussee)
	_coque(banques.mare)
	_coque(banques.brume)
	_coque(banques.craie)
	for cle in ["falun","centre","flanc","terrasses","dunes","sables","talweg","oued","jardin","tranche"]: _coque(banques[cle])
	_coque(banques.taran)
	var taran:=Time.get_ticks_usec()
	lanterne=_foyer("ffe5b6",6.,.94)
	lanterne.visible=false
	monde.hide()
	monde.set_process(false)
	joueur.collision_mask=COUCHE
	_presenter_vallee(id,depuis_tour_002)
	entree_vallee_ms={"plan":(lecture-debut)*.001,"banques":(charge-lecture)*.001,
		"lots":(lots-charge)*.001,"vallee":(ville-lots)*.001,"ouest":(ouest-ville)*.001,
		"sud":(sud-ouest)*.001,"marome":(marome-sud)*.001,"cuvette":(cuvette-marome)*.001,"foret":(foret-cuvette)*.001,"taran":(taran-foret)*.001,"presentation":(Time.get_ticks_usec()-taran)*.001}
	jeu.journal.ecrire("arrivee_002",{"site":site,"repere":id,"etapes_ms":entree_vallee_ms})

func _presenter_vallee(id:int,depuis_tour_002:bool) -> void:
	var inclinaison:=.069 if id==Urbus.PLACE else (-.17 if id==Urbus.FALAISE else -.07)
	if id==Urbus.MESA: inclinaison=-.191
	if id==Urbus.LISIERE: inclinaison=.021
	if id==Urbus.CASCADE: inclinaison=.213
	if id==Urbus.SPIRE: inclinaison=.53
	if id in [Urbus.SAILLIE,Urbus.LEVRE]: inclinaison=.243
	if id==Urbus.VERGER: inclinaison=.045
	if id==Urbus.SPIRALE: inclinaison=.135
	if id==Urbus.REFUGE: inclinaison=.071
	if id==Urbus.CLOCHER: inclinaison=.124
	if id==Urbus.PIGEONNIER: inclinaison=.176
	if id==Urbus.CARRIERE: inclinaison=.062
	if id==Urbus.AIGUILLES: inclinaison=.384
	if id==Urbus.CITERNE: inclinaison=-.066
	if id==Urbus.PUITS: inclinaison=-.078
	if id==Urbus.AQUEDUC: inclinaison=.117
	if id==Urbus.SELLE: inclinaison=.254
	if id==Urbus.OCRES: inclinaison=-.031
	if id==Urbus.ARC: inclinaison=.34
	if id==Urbus.REBORD: inclinaison=-.04
	if id==Urbus.CHUTES: inclinaison=.204
	if id==Urbus.COL: inclinaison=.098
	if id==Urbus.RAMPE: inclinaison=.076
	if id==Urbus.GROTTE: inclinaison=.095
	if depuis_tour_002:
		joueur.placer(salle.position+SEUIL_002+AXE_002*4.+Vector3.UP*.061,atan2(.6,.8),-.044,true)
	else:
		joueur.placer(salle.position+vallee.position(id),vallee.direction(id),inclinaison,true)
	regler()
	suivre(joueur.camera.global_position,Vector3.ZERO,true)
	jeu.interface.hud.guide=null
	jeu.son.passage(site,plan)
	jeu.interface.hud.lieu(plan.nom)
	var avis:="Vers Urbus    ·    Descends à gauche    ·    Tab   Mini-carte"
	if id==Urbus.PLACE: avis="Les sept passerelles    ·    M   Carte"
	if Urbus.PISTES.has(id): avis=Urbus.POINTS[id]+"    ·    Tab   Mini-carte    ·    M   Carte"
	jeu.interface.hud.avis(avis,5.2)

func entrer(id:int,n:=1,retour:=false) -> void:
	if interieurs.numeros.has(id):
		interieurs.entrer(self,id)
		return
	var sombre:=id==Zumfut.PARVIS
	var specifique:=TOURS.has(id)
	var autre:=id==Urbus.PARVIS or sombre or specifique
	var parures:String=TOURS[id].serie+"_parures" if specifique else "parures"
	var a:Array=SEUILS[42 if autre else id]
	var nom:String=a[0]
	var cle:=nom.to_lower()
	var d:Dictionary
	dossier="res://art/passages/"
	if not specifique: _charger("motifs",true)
	if autre:
		var nom_plan:String=TOURS[id].serie if specifique else ("sombre" if sombre else "labyrinthe")
		var format_plan:="aincrad."+nom_plan+"/1"
		if registre.get("format","")!=format_plan: registre=monde._json(nom_plan)
		if registre.get("format","")==format_plan:
			d=registre.niveaux.get(str(n),{})
		cle=(nom_plan if specifique or sombre else "lab")+"%02d"%n
		if not specifique:
			dossier="res://art/ascension/"
			_charger("parures",true)
		dossier="res://art/"+nom_plan+"/"
		if specifique: _charger(parures,true)
	elif n>1:
		if registre.get("format","")!="aincrad.ascension/1": registre=monde._json("ascension")
		if registre.get("format","")=="aincrad.ascension/1":
			d=registre.niveaux.get(str(n),{})
		cle="tour%02d"%n
		dossier="res://art/ascension/"
		_charger("parures",true)
	else:
		var index:Dictionary=monde._json("passages")
		if index.get("format","")=="aincrad.passages/1": d=index.lieux[nom]
	_charger(cle,true)
	var equipe:=banques.has(parures) if specifique else banques.has("motifs") and (not (n>1 or autre) or banques.has("parures"))
	if not banques.has(cle) or not equipe or d.is_empty():
		liberer()
		if specifique: _vers_parvis(id)
		elif sombre: vers_zumfut(Zumfut.PARVIS)
		elif autre: vers_urbus(Urbus.PARVIS)
		else: joueur.repartir(42 if n>1 else id)
		jeu.interface.hud.avis("Passage indisponible    ·    Vérifie les fichiers du jeu")
		return
	entree=id
	site=nom
	niveau=n if nom=="Tour" else 0
	plan=d
	# Les contacts sur une hélice étroite deviennent instables à plusieurs
	# kilomètres de l'origine. Seul l'intérieur actif se place en repère
	# local. L'adresse du plateau est conservée et les altitudes restent liées.
	if specifique and TOURS[id].get("local",false):
		plan=d.duplicate(false)
		plan.centre_plateau=d.centre
		plan.centre=[0.,d.centre[1],0.]
	salle=Node3D.new()
	salle.name=site
	salle.position=Vector3(plan.centre[0],plan.centre[1],plan.centre[2])
	if niveau>0 and not autre: salle.position.y+=position_seuil(id,false).y
	add_child(salle)
	surface=_matiere(false)
	jour=_matiere(true)
	rais=ShaderMaterial.new()
	rais.shader=preload("res://plateau/rais.gdshader")
	rais.set_shader_parameter("bruit",monde.ambiance.bruit)
	_coque(banques[cle])
	_motifs()
	lanterne=_foyer("ffe3bd",6.58,1.45 if site=="Grotte" else .947)
	lanterne.visible=lampe_allumee
	joueur.camera.environment=_ambiance()
	joueur.mobile.environment=joueur.camera.environment
	regler()
	monde.hide()
	monde.set_process(false)
	joueur.collision_mask=COUCHE
	if n>1 or autre: monde.plateau.suspendre()
	if n>1 or retour or autre:
		_quitter_palier(n,retour)
	else:
		var q:=position_seuil(id,true)
		var vue:=Vector3.FORWARD if a[1]==0 else Vector3.BACK
		if id==17: vue=Vector3(-.2,0.,-.98)
		var angle:=-.204 if id in [33,49,50] else -.063
		joueur.placer(q+vue*.96+Vector3.UP*.082,atan2(-vue.x,-vue.z),angle,true)
	suivre(joueur.camera.global_position)
	jeu.interface.hud.guide=null
	jeu.son.passage(site,plan)
	if n==1 and not retour and not autre:
		jeu.interface.hud.lieu(plan.nom)
		jeu.interface.hud.avis("Tab   Mini-carte    ·    M   Plan    ·    L   Lanterne    ·    E   Sortir au seuil",4.6)
	jeu.journal.ecrire("entree_passage",{"site":site,"niveau":niveau,"repere":id,"retour":retour,"plateau":plateau()})

func sortir(id:int) -> void:
	if interieurs.numeros.has(id):
		interieurs.rejoindre(self,id,true)
		return
	var d:Array=SEUILS[id]
	var ext:Vector2=d[5]
	var q:=position_seuil(id,false)+Vector3(ext.x,0.,ext.y)*3.17
	var f:=fondu
	liberer()
	joueur.placer(q,atan2(-ext.x,-ext.y),-.057)
	fondu=f
	jeu.interface.hud.lieu(d[3])
	jeu.interface.hud.avis("Retour à la lumière    ·    M   Carte du plateau")
	jeu.journal.ecrire("sortie_passage",{"repere":id})

func liberer(en_chaine:=false) -> void:
	interieurs.restituer(joueur)
	galerie.fermer(self)
	if ruines: joueur.posture(Vector3.ZERO)
	bascule=-1
	fondu=.0
	jeu.interface.hud.voile=.0
	jeu.interface.hud.passage=""
	if not en_chaine: registre={}
	if not actif() and banques.is_empty(): return
	joueur.collision_mask=1|2|4
	joueur.camera.environment=null
	joueur.mobile.environment=null
	if (vallee or foret or canaux or ruines or paysage) and jeu.interface.mini: jeu.interface.mini.quitter_vallee()
	paysage=null
	ruines=null
	foret=null
	canaux=null
	vallee=null
	sol_urbus=null
	dossier="res://art/passages/"
	niveau=0
	verre=null
	if salle:
		salle.hide()
		remove_child(salle)
		salle.queue_free()
	salle=null
	lumieres.clear()
	mur_cache=null
	surface=null
	jour=null
	rais=null
	lanterne=null
	plan={}
	if en_chaine and site=="Tour":
		for k:String in banques.keys():
			if k not in ["motifs","parures"] and not k.ends_with("_parures"): banques.erase(k)
	else: banques.clear()
	site=""
	entree=-1
	jeu.son.passage("")
	if not en_chaine:
		monde.plateau.en_veille=false
		monde.set_process(true)
		monde.show()

# Toute visée distante, y compris les contrôles de façade, doit charger
# les cellules traversées avant la requête physique. La galerie est isolée.
func sonder(rayon:PhysicsRayQueryParameters3D) -> Dictionary:
	if sol_urbus and not galerie.active():
		sol_urbus.sonder(rayon.from-salle.position,rayon.to-salle.position)
	return get_world_3d().direct_space_state.intersect_ray(rayon)

func deplacement(a:Vector3, ecart:Vector3) -> Vector3:
	if ecart.is_zero_approx(): return a
	# Ne pas traverser par mégarde la voûte ou une galerie voisine en vol libre.
	var dir:=ecart.normalized()
	var rayon:=PhysicsRayQueryParameters3D.create(a,a+ecart+dir*.24,COUCHE)
	var choc:=sonder(rayon)
	if choc.is_empty(): return a+ecart
	return a+dir*maxf(0.,a.distance_to(choc.position)-.24)

func appui(q:Vector3) -> Vector3:
	if paysage:
		if Vector2(q.x,q.z).length()>=float(plan.rayon)-2.1: return Vector3.INF
		paysage.suivre(q,joueur.position)
	if ruines:
		if Vector2(q.x,q.z).length()>=Karluin.RAYON-2.1: return Vector3.INF
		ruines.suivre(q,joueur.position)
	if canaux:
		if Vector2(q.x,q.z).length()>=4847.9: return Vector3.INF
		canaux.suivre(q,joueur.position)
	if foret:
		if Vector2(q.x,q.z).length()>=4917.9: return Vector3.INF
		foret.suivre(q,joueur.position)
	var rayon:=PhysicsRayQueryParameters3D.create(q,q-Vector3.UP*(240. if foret or canaux or ruines or paysage else 30.),COUCHE)
	var choc:=sonder(rayon)
	# Certains rayons sur la diagonale exacte de deux triangles manquent
	# les deux faces. Interpoler seulement entre deux contacts voisins
	# du même corps ou du même terrain, de hauteur et pente compatibles.
	if (vallee or foret or canaux or ruines or tour_005() or paysage) and choc.is_empty():
		var rive:Dictionary={}
		for dx in [-.002,.002]:
			rayon.from=q+Vector3.RIGHT*dx
			rayon.to=rayon.from-Vector3.UP*30.
			var voisin:=sonder(rayon)
			if voisin.is_empty() or voisin.normal.y<.75: return Vector3.INF
			if not rive.is_empty():
				if voisin.rid!=rive.rid and not (sol_urbus and sol_urbus.corps.has(voisin.rid) and sol_urbus.corps.has(rive.rid)): return Vector3.INF
				if absf(voisin.position.y-rive.position.y)>.0036: return Vector3.INF
				return Vector3(q.x,(voisin.position.y+rive.position.y)*.5+.061,q.z)
			rive=voisin
	if choc.is_empty() or choc.normal.y<.75: return Vector3.INF
	return choc.position+Vector3.UP*.061

func basculer_lanterne() -> void:
	if not actif(): return
	if vallee or foret or canaux or ruines or paysage:
		lanterne.visible=not lanterne.visible
		return
	lampe_allumee=not lampe_allumee
	lanterne.visible=lampe_allumee
	jeu.interface.hud.avis("Lanterne allumée" if lampe_allumee else "Lanterne éteinte",1.3)

func sol(q:Vector3) -> String:
	if paysage: return paysage.sol(q)
	if ruines: return ruines.sol(q)
	if canaux: return canaux.sol(q)
	if foret:
		if Vector2(q.x-780.,q.z-1840.).length()<65.: return "bois"
		if q.z>3890. or q.z< -2890.: return "pierre"
		return "terre"
	if vallee and q.distance_to(salle.position)>150. and q.z> -4328.: return "terre"
	return "terre" if site=="Grotte" and q.z> -1382. else "pierre"
