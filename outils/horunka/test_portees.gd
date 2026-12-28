extends SceneTree
## Contrôles fonctionnels sans rendu des profils élevés ni accès au fichier du joueur.
const Prefs = preload("res://preferences.gd")
const Paysage = preload("res://paysage.gd")
const Portees = Prefs.Portees
const Menus = preload("res://interface/menus.gd")
const Immersion = preload("res://immersion.gd")
var total := 0
var echecs := PackedStringArray()

class ProfilBloque extends Prefs:
	var bloque:=false
	func sauver(section := "") -> Error:
		if bloque: return ERR_FILE_CANT_WRITE
		return super.sauver(section)

func _initialize() -> void:
	_verification.call_deferred()

func _ok(verifie: bool, test: String) -> void:
	total+=1
	if not verifie: echecs.append(test)

func _verification() -> void:
	_profils()
	_crans()
	_dispositifs()
	_reprises()
	_menus()
	if DisplayServer.get_name()=="headless" and "--options" not in OS.get_cmdline_user_args():
		_scene()
		if "--balayage" in OS.get_cmdline_user_args():
			await process_frame
			await _balayage()
	await process_frame
	print("Portées, %d contrôles, %d échecs"%[total,echecs.size()])
	for message in echecs: printerr(message)
	quit(0 if echecs.is_empty() else 1)

func _profils() -> void:
	var p := Prefs.new(true)
	for i in 5:
		p.qualite(i)
		var a := p.donnees
		_ok(a.horizon==[290,480,750,1140,1800][i] and a.vegetation==i and a.ombres==i,"Profil historique %d"%i)
		_ok(Portees.detail(a)==0. and Portees.niveau(a)==i,"Relais historiques %d"%i)
	p.qualite(5)
	var o := p.donnees
	_ok(o.qualite==5 and p.NOMS[5]=="Max" and Portees.niveau(o)==4 and o.vegetation==4 and o.ombres==4,"Préréglage Max")
	_ok(o.horizon==Portees.SANS_LIMITE and o.detail==-1 and Portees.detail(o)==Portees.SANS_LIMITE,"Max aux deux extrêmes")
	var resultat:=Portees.resume(o)
	_ok(resultat.contains("Sans limite") and resultat.contains("Jusqu’à l’horizon")
		and not resultat.contains(str(Portees.SANS_LIMITE)),"Rapport Max sans distance de garde")
	_ok(o.echelle==120 and o.aa==2 and p.charge_elevee(),"Échelle et anticrénelage distincts")
	p.qualite(2)
	_ok(Portees.resume(o).contains("750 m") and Portees.resume(o).contains("Selon le profil"),
			"Rapport des deux portées nominales")
	o.detail=2000
	_ok(Portees.resume(o).contains("2 km demandés") and Portees.resume(o).contains("750 m visibles"),
			"Demande momentanément réduite au rapport")
	for valeurs in [[Portees.SANS_LIMITE,0,0],[3000,500,500],[750,-1,750],[750,2000,750],[3000,2000,2000]]:
		o.horizon=valeurs[0]
		o.detail=valeurs[1]
		var b := Portees.bilan(o)
		_ok(b.detail_demande_m==valeurs[1] and b.detail_effectif_m==valeurs[2] and b.visibilite_m==valeurs[0],"Combinaison %s"%str(valeurs))
		_ok(Portees.etendre(48.,o)==maxf(48.,valeurs[2]),"Extension %s"%str(valeurs))
	_ok(Portees.SANS_LIMITE>Vector3(13000,15000,0).length(),"Plan lointain pour le rebord et le vol")
	_ok(Portees.plan_lointain(Vector3(2834.,8900.,101.),Vector2(2834.,-218.),5000.)==Portees.SANS_LIMITE,"Plan lointain en survol normal")
	_ok(Portees.plan_lointain(Vector3(2834.,40000.,-218.),Vector2(2834.,-218.),5000.)>45000.,"Plan lointain adapté hors du disque")
	var centre:=Vector2(2834.,-218.)
	var repere:=Vector3(centre.x,0.,centre.y)
	var bornes:=true
	var trajet:=true
	var niveaux:=true
	for axe in [Vector3.UP,Vector3.DOWN,Vector3.RIGHT,Vector3.FORWARD,Vector3(-1.,1.,1.).normalized()]:
		var avant:=repere
		for d in range(0,50001,250):
			var oeil:Vector3=repere+axe*d
			var index:=Portees.regard_des_secteurs(oeil,centre,Portees.SANS_LIMITE)
			if Portees.regard_des_secteurs(oeil,centre,12000.)!=oeil: bornes=false
			if index.distance_to(repere)+5100.>=Portees.SANS_LIMITE: bornes=false
			if index.distance_to(avant)>250.01 or (d<=18000 and index!=oeil): trajet=false
			if oeil!=index and index.distance_to(repere)-5100.<=Portees.DERNIER_METRE+550.: niveaux=false
			avant=index
	_ok(bornes,"Toutes les portées finies restent inchangées, le disque reste entièrement indexé en Sans limite")
	_ok(trajet and niveaux,"Cinq trajectoires sans rupture de la position de recherche ni du niveau de détail")
	_ok(Portees.fin_visible(32769.)==0. and Portees.fin_visible(12000.)==12000.,"Borne ouverte des groupes chargés")
	_ok(Portees.portee_shader(32768.)>50000. and Portees.portee_shader(12000.)==12000.,"Borne ouverte des matières")
	_ok(Portees.libelle(750)=="750 m" and Portees.libelle(1250)=="1,25 km" and Portees.libelle(3000)=="3 km","Unités")
	_ok(Portees.libelle(-1)=="Jusqu’à l’horizon" and Portees.libelle(0)=="Selon le profil" and Portees.libelle(Portees.SANS_LIMITE)=="Sans limite","Libellés extrêmes")

func _crans() -> void:
	for plein in [false,true]:
		for casque in [false,true]:
			var valeurs:=Portees.crans(plein,casque)
			var ordonnes:=valeurs[0]==(0 if plein else 120) and valeurs[-1]==(-1 if plein else Portees.SANS_LIMITE)
			for i in range(1,valeurs.size()-1):
				if valeurs[i]<=valeurs[i-1]: ordonnes=false
			_ok(ordonnes and valeurs.has(500) and valeurs.has(750) and valeurs.has(3000) and valeurs.has(12000),"Crans %s / %s"%[plein,casque])
			if casque:
				for i in valeurs.size():
					for signe in [-1,1]:
						var index:=clampi(i+int(signe),0,valeurs.size()-1)
						if Portees.cran_suivant(valeurs[i],signe,plein)!=valeurs[index]: ordonnes=false
				_ok(ordonnes,"Retour des crans en VR, %s"%str(plein))
	_ok(Portees.cran_suivant(420,1,false)==450 and Portees.cran_suivant(420,-1,false)==400,"Portée initiale du Quest")

func _dispositifs() -> void:
	var p:=Prefs.new(true)
	var table:={"pc":[2000,750],"cv1":[0,450],"quest":[-1,420],"vr":[500,3000]}
	for appareil in Prefs.PROFILS:
		p.charger(appareil)
		p.donnees.detail=table[appareil][0]
		p.donnees.horizon=table[appareil][1]
		_ok(p.sauver()==OK,"Enregistrement "+appareil)
	var q:=Prefs.new(true)
	_ok(q.configuration.parse(p.configuration.encode_to_text())==OK,"Relecture du fichier en mémoire")
	for appareil in Prefs.PROFILS:
		q.charger(appareil)
		_ok(q.donnees.detail==table[appareil][0] and q.donnees.horizon==table[appareil][1],"Rappel "+appareil)
	q.configuration.set_value("quest","fluidite",true)
	q.configuration.set_value("quest","horizon",Portees.SANS_LIMITE)
	q.configuration.set_value("quest","qualite",5)
	q.charger("quest",true)
	_ok(q.donnees.qualite==1 and q.donnees.horizon==420 and q.donnees.echelle==85 and q.donnees.detail==0 and q.donnees.fluidite,"Repli graphique du Quest avec ses commandes")
	q.sauver()
	q.charger("pc")
	_ok(Portees.detail(q.donnees)==750.,"Portée limitée")
	q.donnees.horizon=3000
	_ok(Portees.detail(q.donnees)==2000.,"Portée retrouvée")
	q.configuration.erase_section_key("pc","detail")
	q.charger("pc")
	_ok(q.donnees.detail==0 and q.donnees.horizon==750,"Lecture du format 0.2")
	for cle in ["qualite","detail","horizon"]:
		q.configuration.set_value("pc",cle,25000)
	q.charger("pc")
	_ok(q.donnees.qualite==2 and q.donnees.detail==0 and q.donnees.horizon==750,"Valeurs hors bornes rejetées")

func _reprises() -> void:
	# Seul ce témoin temporaire passe sur disque, jamais les profils du joueur.
	var chemin:="user://portees-%d-%d.cfg"%[OS.get_process_id(),Time.get_ticks_usec()]
	var interruption:=ConfigFile.new()
	interruption.set_value("session","processus",-1)
	for i in Prefs.NOMS.size():
		var p:=Prefs.new(true)
		p.suivi=chemin
		p.qualite(i)
		p.donnees.merge({"horizon":120,"detail":10,"auto_echelle":false,"echelle":55,
			"ombres":0,"vegetation":0,"aa":0,"vent":0.0,"fov":57,"limite":45},true)
		var attendu:=p.donnees.duplicate()
		attendu.qualite=mini(i,2)
		attendu.detail=Portees.SELON_PROFIL
		p.sauver()
		_ok(p.marquer_rendu()==OK and FileAccess.file_exists(p.suivi),"Témoin dès 10 m de plein détail, profil %d"%i)
		var q:=Prefs.new(true)
		q.suivi=p.suivi
		q.configuration.parse(p.configuration.encode_to_text())
		q.charger("pc")
		_ok(interruption.save(q.suivi)==OK and q.reprendre_rendu() and q.donnees==attendu,
			"Reprise sans hausse de qualité, de distance ou de coût manuel, profil %d"%i)
		_ok(q.marquer_rendu()==OK and not q.marque and not FileAccess.file_exists(q.suivi),"Témoin désarmé après reprise %d"%i)
		q.charger("pc")
		_ok(not q.reprendre_rendu() and q.donnees==attendu,"Deuxième démarrage sur le réglage allégé %d"%i)
	for i in 3:
		var p:=Prefs.new(true)
		p.suivi=chemin
		p.qualite(Portees.MAXIMUM)
		p.sauver()
		p.marquer_rendu()
		p.qualite(i)
		var attendu:=p.donnees.duplicate()
		_ok(p.marquer_rendu()==OK and not p.marque and not FileAccess.file_exists(p.suivi),"Désarmement dès le retour au profil %d"%i)
		p.charger("pc")
		_ok(interruption.save(p.suivi)==OK and not p.reprendre_rendu() and p.donnees==attendu and not FileAccess.file_exists(p.suivi),
			"Témoin résiduel supprimé sans modifier un profil léger %d"%i)
		p.donnees.detail=10
		_ok(interruption.save(p.suivi)==OK and p.reprendre_rendu() and p.donnees==attendu,
			"Incident au premier cran de détail, conservation du profil %d"%i)
		p.marquer_rendu()

	# Le profil reste en mémoire. Simuler un fichier encore verrouillé
	# pendant la reprise puis à la fermeture de cette deuxième session.
	var bloque:=ProfilBloque.new(true)
	bloque.suivi=chemin
	bloque.qualite(Portees.MAXIMUM)
	bloque.sauver()
	bloque.bloque=true
	_ok(interruption.save(chemin)==OK and bloque.reprendre_rendu() and not bloque.charge_elevee(),
		"Reprise allégée même si le fichier reste verrouillé")
	_ok(bloque.marquer_rendu()==ERR_FILE_CANT_WRITE and bloque.marque and FileAccess.file_exists(chemin),
		"Écriture refusée à la reprise, témoin conservé")
	_ok(bloque.fin_rendu(bloque.sauver())==ERR_FILE_CANT_WRITE and bloque.marque and FileAccess.file_exists(chemin),
		"Écriture refusée à la fermeture, témoin conservé")
	var reprise:=Prefs.new(true)
	reprise.suivi=chemin
	reprise.configuration.parse(bloque.configuration.encode_to_text())
	reprise.charger("pc")
	_ok(reprise.charge_elevee() and reprise.reprendre_rendu() and not reprise.charge_elevee(),
		"Le troisième démarrage allège à nouveau le profil resté lourd")
	_ok(reprise.fin_rendu(reprise.sauver())==OK and not FileAccess.file_exists(chemin),
		"Témoin retiré dès que le profil redevient inscriptible")
	reprise.charger("pc")
	_ok(not reprise.charge_elevee() and not reprise.reprendre_rendu(),"Relecture normale après déverrouillage")

func _menus() -> void:
	var p:=Prefs.new(true)
	var menu:=Menus.new()
	var monde:=Node3D.new()
	root.add_child(monde)
	root.add_child(menu)
	menu.initialiser(p,monde)
	var modifications: Array=[]
	menu.ajuster.connect(func(cle,valeur):
		modifications.append(cle)
		if cle=="qualite": p.qualite(valeur)
		else: p.donnees[cle]=valeur
		menu.estimer())
	for i in Prefs.NOMS.size():
		p.qualite(i)
		var avant:=p.donnees.duplicate()
		for onglet in [0,1,2,3,0]: menu._onglet(onglet)
		_ok(p.donnees==avant and modifications.is_empty(),"Visite des onglets sans changer le profil %d"%i)
	var prereglage:=menu.contenu.get_node("Prereglage") as OptionButton
	var plein:=menu.contenu.get_node("PleinDetail") as HSlider
	plein.value=0.
	_ok(prereglage.text.contains("ajusté") and prereglage.get_item_text(prereglage.selected)=="Max","Nom du préréglage modifié distinct du choix disponible")
	p.sauver()
	p.charger("pc")
	_ok(p.donnees.qualite==Portees.MAXIMUM and p.donnees.detail==0 and p.donnees.horizon==Portees.SANS_LIMITE,"Max ajusté au redémarrage")
	menu.ouvrir("options")
	prereglage=menu.contenu.get_node("Prereglage") as OptionButton
	prereglage.get_popup().index_pressed.emit(prereglage.selected)
	_ok(modifications==["detail","qualite"] and p.donnees.detail==-1 and prereglage.text=="Max","Un clic sur le même préréglage rappelle ses distances")
	p.qualite(2)
	menu.ouvrir("options")
	var vue:=menu.contenu.get_node("Visibilite") as HSlider
	var detail:=menu.contenu.get_node("PleinDetail") as HSlider
	var fits:=true
	for ligne in menu.contenu.get_children():
		if ligne is Control and ligne.position.y+ligne.size.y>menu.contenu.size.y+2.: fits=false
	_ok(fits and vue!=null and detail!=null,"Deux curseurs affichés dans le panneau")
	detail.value=1.
	_ok(p.donnees.detail==10 and menu.pied.text.contains("Plein détail") and menu.pied.text.contains("Charge"),"Coût du premier cran de détail sur écran")
	detail.value=0.
	_ok(not menu.pied.text.contains("Charge accrue"),"Fin de l’avertissement de plein détail")
	vue.value=vue.max_value
	_ok(p.donnees.horizon==Portees.SANS_LIMITE and p.donnees.detail==0,"Visibilité seule")
	detail.value=detail.max_value
	_ok(Portees.detail(p.donnees)==Portees.SANS_LIMITE and p.donnees.qualite==2,"Horizon sans changement de profil")
	detail.value=Portees.crans(true).find(2000)
	vue.value=Portees.crans(false).find(750)
	_ok(p.donnees.detail==2000 and Portees.detail(p.donnees)==750,"Deux commandes indépendantes")
	_ok(menu.pied.text.contains("limité à 750 m") and menu.pied.text.contains("Charge élevée"),"Avertissements du menu PC")
	vue.value=Portees.crans(false).find(3000)
	_ok(Portees.detail(p.donnees)==2000. and not menu.pied.text.contains("limité"),"Rétablissement du détail dans l’interface")
	detail.value=0.
	_ok(p.donnees.detail==0 and menu.pied.text.contains("Visibilité étendue"),"Retour aux relais sans réduire la visibilité")
	menu.free()
	monde.free()
	var xr:=Immersion.new()
	var marcheur:=CharacterBody3D.new()
	root.add_child(xr)
	root.add_child(marcheur)
	p.charger("vr")
	p.donnees.detail=2000
	xr.creer(marcheur,p.donnees,null,true)
	var applications: Array[Dictionary]=[]
	xr.rendu_valide.connect(func(changements):
		applications.append(changements)
		p.donnees.merge(changements,true))
	xr.regler.connect(func(cle,valeur): p.donnees[cle]=valeur)
	xr.menu(true)
	xr.choix=6
	xr._modifier(-1)
	_ok(xr.edition.donnees.horizon==700 and p.donnees.horizon==750 and xr.legende.text.contains("limité à 700 m"),"Aperçu de la visibilité en VR")
	xr.choix=7
	xr._modifier(1)
	_ok(xr.edition.donnees.detail==2250 and xr.texte.text.contains("Plein détail") and xr.legende.text.contains("Charge élevée"),"Aperçu du plein détail en VR")
	xr._naviguer(Vector2.ZERO)
	xr._naviguer(Vector2.RIGHT)
	xr._naviguer(Vector2.RIGHT,.44)
	_ok(xr.edition.donnees.detail==2500 and applications.is_empty(),"Un seul cran avant le délai de répétition")
	xr._naviguer(Vector2.RIGHT,.02)
	xr._naviguer(Vector2.RIGHT,.08)
	_ok(xr.edition.donnees.detail==3000 and p.donnees.detail==2000 and applications.is_empty(),"Répétition sans chargements intermédiaires")
	xr._action("ax_button",xr.droite)
	xr._naviguer(Vector2.RIGHT,.16)
	_ok(p.donnees.horizon==700 and p.donnees.detail==3000 and xr.edition.donnees.detail==3000 and applications.size()==1,"A applique une seule fois les deux portées")
	xr.choix=1
	xr._modifier(1)
	_ok(p.donnees.fluidite,"Commande de marche immédiate")
	xr.choix=5
	xr._modifier(-1)
	xr.choix=8
	xr._modifier(-1)
	xr._action("ax_button",xr.gauche)
	_ok(not xr.en_menu and xr.edition==null and not xr.pivot_libre and applications.size()==2,"X applique et ferme sans rotation involontaire")
	_ok(p.donnees.qualite==1 and p.donnees.echelle==85 and p.donnees.horizon==480 and p.donnees.detail==0 and p.donnees.fluidite,"Profil casque et échelle appliqués, commande préservée")
	xr.menu(true)
	xr.choix=6
	xr._modifier(1)
	xr._action("by_button",xr.droite)
	_ok(not xr.en_menu and p.donnees.horizon==480 and applications.size()==2,"B abandonne les réglages graphiques en attente")
	xr.menu(true)
	xr.menu(false)
	_ok(applications.size()==2,"Pas de mise à jour inutile")
	for i in Prefs.NOMS.size():
		p.qualite(i)
		p.donnees.detail=10
		var avant:=p.donnees.duplicate()
		xr.menu(true)
		if i<3: _ok(xr.legende.text.contains("Charge accrue"),"Détail court conservé et signalé dans le casque %d"%i)
		xr.choix=5
		xr._texte_menu()
		_ok(xr.texte.text.contains("ajusté") and xr.legende.text.contains("Y rappeler"),"Profil ajusté identifiable dans le casque %d"%i)
		xr.menu(false)
		_ok(p.donnees==avant and applications.size()==2,"Visite du menu VR sans rappel du profil %d"%i)
	xr.menu(true)
	xr.choix=5
	xr._action("by_button",xr.gauche)
	_ok(xr.edition.donnees.detail==-1 and p.donnees.detail==10 and applications.size()==2,"Y rappelle Max sans l’appliquer")
	xr._action("by_button",xr.droite)
	_ok(p.donnees.detail==10 and applications.size()==2,"B abandonne le rappel du préréglage")
	xr.menu(true)
	xr.choix=5
	xr._action("by_button",xr.gauche)
	xr._action("ax_button",xr.droite)
	xr._action("ax_button",xr.gauche)
	_ok(p.donnees.detail==-1 and applications.size()==3,"A après Y applique une seule fois le préréglage")
	p.qualite(1)
	xr.menu(true)
	xr.choix=7
	xr._modifier(1)
	_ok(xr.edition.donnees.detail==50 and xr.legende.text.contains("Charge accrue"),"Premier cran du casque signalé")
	xr._action("by_button",xr.droite)
	xr.menu(true)
	xr.choix=2
	xr._modifier(1)
	var avant_centrage:=p.donnees.duplicate()
	xr.choix=5
	for i in Portees.MAXIMUM-p.donnees.qualite: xr._modifier(1)
	_ok(xr.edition.donnees.qualite==Portees.MAXIMUM and p.donnees.qualite==1,"Max en aperçu avant le recentrage")
	xr.choix=10
	xr._action("ax_button",xr.droite)
	_ok(xr.doit_centrer and not xr.en_menu and not xr.edition and applications.size()==3 and p.donnees==avant_centrage,
		"Recentrer garde la rotation choisie sans appliquer Max")
	xr.free()
	marcheur.free()

func _canopes(panorama: Node3D, bornes: Array) -> bool:
	# Les trois maillages couvrent les mêmes pieds. Une borne de fin à
	# zéro laisse le dernier niveau ouvert à toute distance.
	var quantites:=[0,0,0]
	var passages:Vector2=panorama.futaie.get_shader_parameter("portees_bois")
	var fondus:Vector2=panorama.futaie.get_shader_parameter("fondus")
	if bornes.size()>2:
		if passages!=Vector2(bornes[1],bornes[2]): return false
	elif passages.x<1.e12 or passages.y<1.e12: return false
	if fondus.x<5. or fondus.y<10. or passages.x+fondus.x>=passages.y-fondus.y and bornes.size()>2: return false
	for lot:MultiMeshInstance3D in panorama.bosquets:
		var i:int=lot.get_meta("niveau")
		if lot.visible!=(i<bornes.size()-1): return false
		if not lot.visible: continue
		var lot_arbres:=lot.multimesh
		if not lot_arbres.use_custom_data: return false
		# Le serveur factice ne restitue pas les transformations de MultiMesh.
		# Le parcours --balcons avec rendu vérifie les pieds des trois lots.
		var ecart:float=lot.get_meta("deport")
		if ecart<=.0 or ecart>60.: return false
		var debut:=maxf(.0,bornes[i]-fondus[i-1]-ecart) if i>0 else .0
		var fin:=float(bornes[i+1])
		if i<2 and fin>.0: fin+=fondus[i]+ecart
		if not is_equal_approx(lot.visibility_range_begin,debut): return false
		if not is_equal_approx(lot.visibility_range_end,fin): return false
		quantites[i]+=lot.multimesh.instance_count
	if quantites[0]==0: return false
	for i in range(1,bornes.size()-1):
		if quantites[i]!=quantites[0]: return false
	return true

func _fermeture(village: Node3D) -> void:
	# Sortir avant le prochain appel de suivre(), même si la lecture a
	# déjà fini. Aucun des deux décors ne doit être assemblé à la sortie.
	var hauts:Node3D=village.plateau.hauts
	var bati:Node3D=village.plateau.bati
	hauts._preparer("brumes")
	bati._preparer("tour")
	_ok(hauts.attentes.has("brumes") and bati.chargements.has("tour"),"Deux banques en attente à la fermeture")
	root.remove_child(village)
	_ok(hauts.attentes.is_empty() and not hauts.banques.has("brumes"),"Fermeture de la lecture des Balcons sans assemblage")
	_ok(bati.chargements.is_empty() and not bati.palettes.has("tour"),"Fermeture de la lecture du bâti sans assemblage")

# Garder le pied des rameaux et toutes les extrémités, y compris au
# premier pas du fondu et après deux échelles non uniformes successives.
func _rameaux(f: Node3D) -> void:
	var proche:=true
	var loin:=true
	var tangents:=true
	var sortis:=true
	var rayon:=0.
	var plans:Array[Plane]=[]
	for i in 6: plans.append(Plane(Vector3.UP,10000.))
	var b:=Basis(Vector3(1.,.51,.1).normalized(),.83).scaled(Vector3(1.7,.45,.9))
	b*=Basis(Vector3(.17,-.05,1.).normalized(),1.19).scaled(Vector3(.44,1.31,1.77))
	var tr:=Transform3D(b,Vector3(3951.,16.,-2847.))
	var axe:=Vector3(.51,-.47,.828).normalized()
	var mini:=0.
	var maxi:=0.
	var marge:=.72
	var borne:float=f.RAYON_BRIN*f._majorant(b)
	var brins:={}
	for modele in f.dessins.values():
		var lot:int=modele.lot
		if brins.has(lot): continue
		brins[lot]=true
		for k in 2:
			var groupe:MultiMeshInstance3D=f.groupes[lot+k]
			var objet:Mesh=groupe.multimesh.mesh
			mini=0.
			for i in objet.get_surface_count():
				var points:PackedVector3Array=objet.surface_get_arrays(i)[Mesh.ARRAY_VERTEX]
				for p in points:
					rayon=maxf(rayon,p.length())
					maxi=maxf(maxi,(b*p).length())
					mini=minf(mini,axe.dot(b*p))
			if k==0: proche=proche and groupe.extra_cull_margin>=f.VENT_FIN-.0001
			else: loin=loin and groupe.extra_cull_margin>=f.VENT_LOIN-.0001
			for i in 6:
				# Le plan touche le point le plus exposé au terme du pas.
				plans[i]=Plane(axe,axe.dot(tr.origin)+mini-marge+.002)
				tangents=tangents and not f._exclu(tr,modele,plans,marge,borne)
				plans[i]=Plane(axe,axe.dot(tr.origin)-borne-marge-.01)
				sortis=sortis and f._exclu(tr,modele,plans,marge,borne)==(i!=1)
				plans[i]=Plane(Vector3.UP,10000.)
	_ok(brins.size()==4 and rayon>1. and rayon<=f.RAYON_BRIN,"Rayon local des huit modèles de rameaux importés")
	_ok(maxi>1. and maxi<=borne,"Dilatation des rameaux avec cisaillement")
	_ok(tangents and sortis,"Rameaux tangents aux six plans, sélection sur les cinq utiles")
	_ok(proche and loin,"Marge de vent des lots en mouvement")

# Le shader reçoit la pose de chaque rameau. Le sélecteur CPU prend la
# racine de l'arbre. Les deux critères doivent classer toutes les poses
# du même côté du plan qui sépare le village des quatre balcons.
func _intervalle(racine: Transform3D, dessin, bornes: Vector2) -> Vector2:
	bornes.x=minf(bornes.x,racine.origin.y)
	bornes.y=maxf(bornes.y,racine.origin.y)
	for branche:Transform3D in dessin.reperes:
		var y:float=(racine*branche.origin).y
		bornes.x=minf(bornes.x,y)
		bornes.y=maxf(bornes.y,y)
	return bornes

func _altitudes(village:Node3D) -> void:
	var c:Node3D=village.couvert
	var f:Node3D=village.frondaison
	var lecture:=preload("res://rendu/secteurs.gd").new()
	lecture.chemin=c.chemin
	for cle:Vector3i in c.adresses:
		if cle.y==c.ECORCE: lecture.adresses[cle]=c.adresses[cle]
	lecture.lire()
	var sol:=Vector2(INF,-INF)
	var perche:=Vector2(INF,-INF)
	var nb:=0
	var iles:=0
	for bloc:Array in lecture.resultat:
		for lot:Array in bloc[1]:
			var serie:PackedFloat32Array=lot[1]
			var ramure=f.dessins[c.ESSENCES[lot[0]]]
			for i in range(0,serie.size(),12):
				sol=_intervalle(c.Atelier.pose(serie,i),ramure,sol)
				nb+=1
	for arbres:Array in f.cellules.values():
		for arbre in arbres:
			var pied:Vector3=arbre.pied.origin
			# Ces deux groupes sont séparés de plus de 400 m en plan.
			if Vector2(pied.x,pied.z).length_squared()>500.*500.:
				perche=_intervalle(arbre.pied,arbre.rameaux,perche)
				iles+=1
			else:
				sol=_intervalle(arbre.pied,arbre.rameaux,sol)
	var niveau:float=f.ENTREE_BALCONS
	_ok(lecture.erreur.is_empty() and nb>3000 and iles>1000,"Inventaire en hauteur des arbres")
	_ok(sol.y<niveau and perche.x>niveau,"Rameaux et troncs de part et d'autre du plan des balcons")
	var portees:Vector3=f.materiau.get_shader_parameter("rayons")
	_ok(portees.z==niveau and portees.y>portees.x and f.seconde.get_shader_parameter("rayons")==portees,
			"Deux sélecteurs de distance pour les houppiers")
	print("Altitudes des rameaux et racines ",nb," arbres des secteurs ",sol,", ",iles," perchés ",perche)

func _scene() -> void:
	var p:=Prefs.new(true)
	var village:=Paysage.new()
	root.add_child(village)
	village.construire()
	var c:=village.couvert
	var f:=village.frondaison
	_rameaux(f)
	var pr:=village.prairie
	var t:=village.terroir
	var soleil:=village.ambiance.soleil
	var rel=FileAccess.file_exists("res://monde/plateau.json")
	_ok(village.ambiance.has_node("Cretes")!=rel and village.ambiance.balcons.size()==4,"Retrait du panorama artificiel avec le plateau")
	var pose:=Vector3(-14.34,4.474,15.389)
	var standard:=root.mesh_lod_threshold
	var effacement:=soleil.directional_shadow_fade_start
	village.regler(p.donnees)
	if rel: _altitudes(village)
	_ok(_canopes(village.ambiance,[0.,78.,286.,3450.]),"Trois relais de la canopée des îlots")
	var vues0:=c.niveaux.duplicate()
	var petits0:=c.portees.duplicate()
	var vitres:=village.atelier.groupes.filter(func(g): return g.get_meta("famille")=="fenetre")
	_ok(vues0==[67.,218.,821.] and vitres.size()>0 and vitres[0].visibility_range_end==82.,"Témoin Équilibré")
	_ok(is_equal_approx(soleil.directional_shadow_max_distance,61.) and is_equal_approx(soleil.directional_shadow_fade_start,effacement),"Cascades témoins")
	_ok(is_equal_approx(t.plein_detail,0.) and is_equal_approx(root.mesh_lod_threshold,standard),"Seuil de départ du terrain et des maillages")
	p.donnees.horizon=Portees.SANS_LIMITE
	village.regler(p.donnees)
	_ok(_canopes(village.ambiance,[0.,78.,286.,0.]),"Dernier relais ouvert en visibilité sans limite")
	_ok(c.niveaux[0]==67. and c.niveaux[1]==218. and c.niveaux[2]>10000.,"Visibilité seule, relais inchangés")
	_ok(soleil.directional_shadow_max_distance==61. and f.plein_detail==0. and pr.plein_detail==0.,"Détails et ombres inchangés")
	t.portee(Portees.SANS_LIMITE)
	t.ajuster(Vector3(0.,40000.,0.),2)
	_ok(t.patchs.all(func(carre): return carre.mesh==t.variantes[0]),"Plein détail du sol local pendant le vol extérieur")
	t.portee(0.)
	t.ajuster(Vector3(0.,40000.,0.),2)
	_ok(t.patchs.all(func(carre): return carre.mesh==t.variantes[2]),"Retour au modèle de vol du profil")
	p.donnees.horizon=3000
	p.donnees.detail=500
	village.regler(p.donnees)
	c.initialiser(pose)
	f.ajuster(pose)
	t.ajuster(pose,2)
	_ok(c.niveaux[0]>500. and c.portees[1]>0. and c.portees[2]>0. and c.portees.min()>=500.,"Portée de 500 m avec relais")
	_ok(vitres[0].visibility_range_end>500. and village.ambiance.eau.gouttes.visibility_range_end>500.,"Fenêtres et jets de la fontaine")
	_ok(pr.plein_detail==500. and pr.herbe.get_child_count()>0 and pr.cultures.get_child_count()>0,"Herbes et céréales")
	_ok(f.nombre>0 and f.semis>0 and not f.houppiers.is_empty() and not f.parterres.is_empty(),"Rameaux et végétaux au sol")
	_ok(t.patchs.all(func(carre): return carre.mesh==t.variantes[0]),"Terrain à sa finesse maximale")
	_ok(root.mesh_lod_threshold==0. and soleil.directional_shadow_max_distance>=500. and soleil.directional_shadow_split_1<.19,"Maillages et ombres")
	var matieres:=[village.enduit,village.feuilles,pr.tapis,f.materiau,village.ambiance.futaie,village.herbier.matieres[0]]
	_ok(matieres.all(func(m): return m.get_shader_parameter("plein_detail")==500.),"Effacements du matériau")
	p.donnees.horizon=750
	p.donnees.detail=-1
	village.regler(p.donnees)
	_ok(_canopes(village.ambiance,[0.,870.,964.,3450.]),"Canopée derrière le plein détail à 750 m")
	# Isoler les îlots. Ne jamais charger tout le plateau au plein détail.
	var essai:=p.donnees.duplicate()
	essai.horizon=120
	village.ambiance.regler(essai)
	_ok(_canopes(village.ambiance,[0.,240.,334.,3450.]),"Canopée derrière le plein détail à 120 m")
	essai.horizon=Portees.SANS_LIMITE
	village.ambiance.regler(essai)
	_ok(_canopes(village.ambiance,[0.,0.]),"Une seule canopée au plein détail sans limite")
	village.ambiance.regler(p.donnees)
	_ok(_canopes(village.ambiance,[0.,870.,964.,3450.]),"Rétablissement des relais à portée finie")
	c.initialiser(pose)
	_ok(c.portees[1]==0. and c.portees[2]==0. and c.actif_par_bande[1]==0 and c.actif_par_bande[2]==0,"Tous les arbres au modèle proche")
	_ok(c.portees[0]>750. and f.plein_detail==750. and f.nombre>0 and f.semis>0,"Plein détail à l’horizon de 750 m")
	_ok(soleil.directional_shadow_max_distance==750. and soleil.directional_shadow_fade_start==1.,"Pas d’effacement d’ombre prématuré")
	c.initialiser(Vector3(8200,8400,-2100))
	_ok(c.actifs.is_empty() and f.semis==0 and f.parterres.is_empty(),"Libération en vol")
	c.initialiser(pose)
	_ok(f.nombre>0 and f.semis>0 and not c.actifs.is_empty(),"Retour depuis le vol")
	p.qualite(2)
	village.regler(p.donnees)
	if rel: _altitudes(village)
	_ok(_canopes(village.ambiance,[0.,78.,286.,3450.]),"Retour de la canopée du profil")
	c.initialiser(pose)
	f.ajuster(pose)
	t.ajuster(pose,2)
	_ok(c.portees==petits0 and c.niveaux==vues0 and c.erreurs==0,"Retour du chargement initial")
	_ok(f.houppiers.is_empty() and f.parterres.is_empty() and pr.plein_detail==0.,"Retrait des ressources de plein détail")
	_ok(root.mesh_lod_threshold==standard and t.patchs.any(func(carre): return carre.mesh!=t.variantes[0]),"Retour des niveaux automatiques")
	_ok(vitres[0].visibility_range_end==82. and soleil.directional_shadow_max_distance==61. and is_equal_approx(soleil.directional_shadow_fade_start,effacement),"Restauration des fenêtres et ombres")
	if rel and "--brins" in OS.get_cmdline_user_args(): _brins(village.plateau,p.donnees.duplicate())
	if rel: _fermeture(village)
	village.free()

# Comparer la liste active et le maillage de chaque tuile à un parcours
# exhaustif, y compris au-delà du rebord et après des sauts de la caméra.
func _coherence(plateau: Node3D, position: Vector3) -> bool:
	var vue:float=minf(595.,plateau.horizon) if plateau.seul else plateau.horizon
	var centre:=Vector2(position.x,position.z)
	var proche:=maxf([69.,84.,115.,178.,271.][plateau.qualite],plateau.detail)
	var moyen:=maxf(356.,proche)
	var eloigne:=maxf(1225.,moyen)
	var erreurs:=0
	var actifs:=0
	var rives:=0
	for cle: Vector2i in plateau.grille:
		var q: Vector2=plateau.ORIGINE+(Vector2(cle)+Vector2(.5,.5))*plateau.METRES
		var distance:=centre.distance_to(q)-114.
		if distance>vue+75.: continue
		actifs+=1
		var eau:bool=plateau.nappes.has(cle)
		var attendu:int=0 if distance<proche+18. else 1 if distance<moyen else 2 if distance<eloigne else 3
		if eau:
			rives+=1
			if not plateau.plein_lac.has(cle) or attendu!=3: attendu=0
			if not plateau.liquides.has(cle) or plateau.liquides[cle].mesh!=plateau.dessins[attendu]: erreurs+=1
		if not plateau.actives.has(cle) or plateau.actives[cle].mesh!=plateau.dessins[attendu]: erreurs+=1
	if erreurs: print("%d dalles en écart au point %s, portée %s"%[erreurs,position,vue])
	return erreurs==0 and actifs==plateau.actives.size() and rives==plateau.liquides.size()

func _bords(modele:ArrayMesh, taille:float) -> Dictionary:
	var a:=modele.surface_get_arrays(0)
	var v:PackedVector3Array=a[Mesh.ARRAY_VERTEX]
	var bords:={}
	for i:int in a[Mesh.ARRAY_INDEX]:
		var p:=v[i]
		if p.x==0. or p.z==0. or p.x==taille or p.z==taille: bords[p]=true
	return bords

func _surface_complete(modele:ArrayMesh, taille:float, pas:float) -> bool:
	var a:=modele.surface_get_arrays(0)
	var v:PackedVector3Array=a[Mesh.ARRAY_VERTEX]
	var indices:PackedInt32Array=a[Mesh.ARRAY_INDEX]
	var aretes:={}
	var double_aire:=0.
	for k in range(0,indices.size(),3):
		var i:=indices[k]
		var j:=indices[k+1]
		var h:=indices[k+2]
		var aire:=(v[h]-v[i]).cross(v[j]-v[i]).y
		if aire<=0.: return false
		double_aire+=aire
		for sens in [Vector2i(i,j),Vector2i(j,h),Vector2i(h,i)]:
			if aretes.has(sens): return false
			aretes[sens]=true
	var bords:=0
	for sens:Vector2i in aretes:
		if aretes.has(Vector2i(sens.y,sens.x)): continue
		if v[sens.x].distance_to(v[sens.y])!=pas: return false
		bords+=1
	return double_aire==2.*taille*taille and bords*pas==4.*taille

func _lacs(plateau: Node3D) -> void:
	var n:int=plateau.COTE+1
	var cote:int=plateau.TUILE
	var eau:PackedFloat32Array=plateau.eaux
	var relief:PackedFloat32Array=plateau.niveaux
	var fonds:={}
	for cle:Vector2i in plateau.nappes:
		var debut:=(cle.x+n*cle.y)*cote
		var profond:=true
		for z in cote+1:
			for x in cote+1:
				var i:=debut+z*n+x
				if eau[i]!=eau[debut] or eau[i]-relief[i]<2.:
					profond=false
					break
			if not profond: break
		if profond: fonds[cle]=true
	_ok(not fonds.is_empty() and fonds==plateau.plein_lac,"Un seul niveau et deux mètres d’eau sur chaque tuile de plein lac")
	var bord:=_bords(plateau.dessins[0],plateau.METRES)
	_ok(bord.size()==4*cote and bord==_bords(plateau.dessins[3],plateau.METRES),"Mêmes 256 sommets de raccord de l’eau et du fond")
	for indice in [0,3]:
		_ok(_surface_complete(plateau.dessins[indice],plateau.METRES,plateau.PAS),"Tous les triangles jointifs et orientés de la grille %d"%indice)
	var fin:int=plateau.dessins[0].surface_get_array_index_len(0)/3
	var large:int=plateau.dessins[3].surface_get_array_index_len(0)/3
	print({"plein_lac":fonds.size(),"triangles_fins":fin,"triangles_lointains":large,"gain_max":2*(fin-large)*fonds.size()})

func _balayage() -> void:
	var p:=Prefs.new(true)
	var scene:=Paysage.new()
	root.add_child(scene)
	scene.construire()
	scene.regler(p.donnees)
	scene.set_process(false)
	var plateau:=scene.plateau
	# Le parcours étalon mesure le relief seul, avant les lots régionaux.
	plateau.milieux.clear()
	_lacs(plateau)
	# Chronométrer uniquement le relief sur le fil principal. Pas de rendu
	# graphique, de déplacement du marcheur ni de vérification dans la boucle.
	for i in 3:
		for h in [750,Portees.SANS_LIMITE,750]:
			p.donnees.horizon=h
			var avant:=Time.get_ticks_usec()
			plateau.regler(p.donnees)
			var reglages:=Time.get_ticks_usec()-avant
			var actifs:=plateau.actives.size()
			var nappes:=plateau.liquides.size()
			await process_frame
			var serie: Array[int]=[]
			for k in 41:
				var position:=Vector3(0.,2.1,16.*mini(k,40-k))
				var t:=Time.get_ticks_usec()
				plateau.suivre(position,Vector3.ZERO)
				serie.append(Time.get_ticks_usec()-t)
				await process_frame
			serie.sort()
			print({"passage":i,"v":h,"activation_us":reglages,"sols":actifs,"nappes":nappes,"retour":plateau.actives.size(),"p50_us":serie[20],"p95_us":serie[38],"pic_us":serie.back()})
			_ok(plateau.actives.size()==actifs and plateau.liquides.size()==nappes,"Retour au départ %d / %d"%[i,h])
	var tout:=Portees.SANS_LIMITE
	# Aller-retour de 1 200 m face aux lacs. Relever les échanges de mailles
	# au passage du seuil en laissant les appuis du marcheur au village.
	p.donnees.horizon=tout
	plateau.regler(p.donnees)
	var pics:Array[int]=[]
	var vue_lac:=Vector3(4928.,51.,-333.)
	plateau.suivre(vue_lac,Vector3.ZERO)
	var depart:=plateau.sols.duplicate()
	var echanges:=0
	var coherent:=true
	var precedents:={}
	for k in 151:
		var vue:=vue_lac+Vector3.RIGHT*16.*mini(k,150-k)
		var instant:=Time.get_ticks_usec()
		plateau.suivre(vue,Vector3.ZERO)
		pics.append(Time.get_ticks_usec()-instant)
		if not _coherence(plateau,vue): coherent=false
		for cle:Vector2i in plateau.liquides:
			var modele:Mesh=plateau.liquides[cle].mesh
			if precedents.has(cle) and precedents[cle]!=modele: echanges+=1
			precedents[cle]=modele
		await process_frame
	pics.sort()
	print({"echanges_lacs":echanges,"p95_us":pics[143],"pic_us":pics[150]})
	_ok(coherent and echanges>0 and echanges%2==0 and depart==plateau.sols,"Aller et retour des fonds immergés, sans déplacer les appuis")
	var poses:=[Vector3.ZERO,Vector3(-370.,55.,800.),Vector3(2834.,300.,-4000.),Vector3(7800.,15.,-218.),
		Vector3(10834.,15000.,-218.),Vector3(-5166.,1300.,-218.),Vector3(2834.,180.,-8218.),
		Vector3(2834.,400.,7782.),Vector3(1444.,130.,-2500.),Vector3(200.,6.,400.),Vector3.ZERO]
	for cas in [[tout,0],[tout,500],[tout,-1],[tout,1500],[12000,500],[750,-1],[120,0],[tout,0],[750,0]]:
		# Cibler uniquement le relief pour cette comparaison, sans activer
		# Max, Ultra ni la végétation à portée étendue.
		plateau.horizon=cas[0]
		plateau.detail=Portees.detail({"horizon":cas[0],"detail":cas[1]})
		for position in poses:
			plateau._vue(position)
			_ok(_coherence(plateau,position),"Emprise et indices %s / %s"%[cas,position])
			await process_frame
	scene.free()

# Démontrer les exclusions à partir des quatre voisins du filtre du shader,
# avec 29 cm de marge pour un déplacement maximal de 26,35 cm par axe.
func _sans_pied(terrain: Node3D, p: Vector2, cote: int) -> bool:
	var disque: Vector2=terrain.CENTRE
	var petit:=p-Vector2.ONE*.29
	var grand:=p+Vector2.ONE*(cote+.29)
	if disque.distance_to(disque.clamp(petit,grand))>4999.: return true
	if petit.abs().max(grand.abs()).length()<322.: return true
	var image: Image=terrain.couleurs
	var a:=Vector2i(((petit-terrain.ORIGINE)/terrain.PAS-Vector2.ONE*.5).floor())
	var b:=Vector2i(((grand-terrain.ORIGINE)/terrain.PAS-Vector2.ONE*.5).floor())
	var minimum:=Vector3.ONE
	for z in range(maxi(0,a.y),mini(image.get_height(),b.y+2)):
		for x in range(maxi(0,a.x),mini(image.get_width(),b.x+2)):
			var c:=image.get_pixel(x,z)
			minimum=minimum.min(Vector3(c.r,c.g,c.a*1.72))
	return minimum[minimum.max_axis_index()]>.423

# Chaque sommet de sol échantillonnable reste dans la boîte avec les
# débattements de la plus haute tige, des feuilles, du vent et du pas.
func _volume_suffisant(terrain: Node3D, objet: MultiMeshInstance3D, cote: int) -> bool:
	var boite:=objet.custom_aabb
	if maxf(boite.position.x,boite.position.z)>-2.84 or minf(boite.end.x,boite.end.z)<cote+2.84: return false
	var p: Vector2=Vector2(objet.position.x,objet.position.z)-terrain.ORIGINE
	var a:=Vector2i(((p-Vector2.ONE*2.84)/terrain.PAS).floor())
	var b:=Vector2i(((p+Vector2.ONE*(cote+2.84))/terrain.PAS).ceil())
	var pas: int=terrain.COTE+1
	var bas:=objet.position.y+boite.position.y+1.
	var haut:=objet.position.y+boite.end.y-6.
	var sol: PackedFloat32Array=terrain.niveaux
	for z in range(maxi(0,a.y),mini(pas,b.y+1)):
		for x in range(maxi(0,a.x),mini(pas,b.x+1)):
			var y:=sol[z*pas+x]
			if y<bas or y>haut: return false
	return true

# Pose et restitution immédiate d'une seule maille, sans dessiner le disque.
func _brins(terrain: Node3D, o: Dictionary) -> void:
	var f=terrain.flore
	var centre: Vector2=terrain.CENTRE
	o.horizon=1800
	for distance in [250,1500]:
		f._vider()
		o.detail=distance
		f._limites(o)
		var cote: int=f.mailles[f.HERBE]
		var debut:=Vector2i(((centre-Vector2.ONE*5000.)/cote).floor())
		var fin:=Vector2i(((centre+Vector2.ONE*5000.)/cote).floor())
		var nombre:=0
		var vides:=0
		var masques:=true
		var volumes:=true
		var lots:=true
		var temps:=PackedInt32Array()
		for x in range(debut.x,fin.x+1):
			for z in range(debut.y,fin.y+1):
				var p:=Vector2(x,z)*cote
				var q:=p+Vector2.ONE*(.5*cote)
				if q.distance_to(centre)>5000.+.708*cote or q.length()+.708*cote<322.: continue
				var cle:=Vector3i(x,f.HERBE,z)
				var t:=Time.get_ticks_usec()
				f._poser(cle,f.COUVERT)
				temps.append(Time.get_ticks_usec()-t)
				var parcelle=f.actifs[cle]
				if not parcelle.instances:
					vides+=1
					if not _sans_pied(terrain,p,cote): masques=false
				else:
					nombre+=parcelle.instances
					if parcelle.objets.size()!=4: lots=false
					var modele: MultiMeshInstance3D=parcelle.objets[0]
					if not _volume_suffisant(terrain,modele,cote): volumes=false
					for i in parcelle.objets.size():
						var objet: MultiMeshInstance3D=parcelle.objets[i]
						if objet.multimesh!=f.gabarits[f.HERBE+10*i] or objet.custom_aabb!=modele.custom_aabb or objet.position!=modele.position: lots=false
				f._restituer(cle)
		temps.sort()
		print({"maille_m":cote,"parcelles":temps.size(),"vides":vides,"mottes":nombre,"p95_pose_us":temps[ceili(.95*temps.size())-1]})
		_ok(masques and vides>0,"Exclusions prouvées sur le masque %d m"%cote)
		_ok(volumes and nombre>0,"Enveloppes des brins %d m"%cote)
		_ok(lots and f.instances==0 and f.actifs.is_empty(),"Gabarits et restitution %d m"%cote)
