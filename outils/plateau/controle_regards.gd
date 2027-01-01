extends SceneTree
# Contrôle hors écran par défaut. Les prises facultatives emploient un vrai
# rendu et attendent la fin de l'image. Aucun événement n'est envoyé au bureau.
func _initialize():
	debut.call_deferred()

# Le contrôle peut lire les poses compilées dans le dossier de travail.
# Les deux scripts viennent toujours du répertoire de cet outil. Aucun autoload
# et aucun fichier supplémentaire dans la copie du joueur.
func _preparer(fichier: String) -> bool:
	if root.has_node("Regards") or not FileAccess.file_exists(fichier): return false
	var poses = JSON.parse_string(FileAccess.get_file_as_string(fichier))
	if not poses is Array or poses.is_empty(): return false
	for vue in poses:
		if not vue is Dictionary or not vue.has_all(["axe","appui","mode","id","groupe","champ","soir"]):
			return false
	var base: String = get_script().resource_path.get_base_dir()
	var lecteur := GDScript.new()
	var objectif := GDScript.new()
	lecteur.source_code=FileAccess.get_file_as_string(base.path_join("visiter.gd"))
	objectif.source_code=FileAccess.get_file_as_string(base.path_join("objectif.gd"))
	if lecteur.reload()!=OK or objectif.reload()!=OK: return false
	var outils = lecteur.new()
	outils.name="Regards"
	outils.promenade=poses
	outils.objectif=objectif
	root.add_child(outils)
	return true

func debut():
	for arg in OS.get_cmdline_user_args():
		if arg.begins_with("--stations=") and not _preparer(arg.trim_prefix("--stations=")):
			printerr("Vérifier le fichier des stations ou la présence d’un autoload Regards")
			quit(3)
			return
	if change_scene_to_file("res://horunka.tscn") != OK:
		quit(3)
		return
	for k in range(18):
		await process_frame
	var v = root.get_node_or_null("Regards")
	if not v or not v.get("cadre") or not v.cadre.current:
		printerr("Contrôler le démarrage du visiteur")
		quit(4)
		return
	var jeu = current_scene
	var p:Dictionary=jeu.profil.donnees.duplicate()
	var erreurs:=0
	var liste:Array=[]
	var photos := ""
	var attente := 6
	var attente_visite := GDScript.new()
	for arg in OS.get_cmdline_user_args():
		if arg.begins_with("--circuit="):
			liste.append_array(arg.trim_prefix("--circuit=").split(",",false))
		if arg.begins_with("--photos="): photos = arg.trim_prefix("--photos=")
		if arg.begins_with("--stabilisation="):
			attente = clampi(int(arg.trim_prefix("--stabilisation=")), 6, 240)
	if photos:
		if DisplayServer.get_name() == "headless":
			printerr("Une prise de vue demande un afficheur graphique")
			quit(6)
			return
		photos = photos.replace("\\","/").simplify_path()
		var projet := ProjectSettings.globalize_path("res://").simplify_path().to_lower()
		if not photos.is_absolute_path() or photos.contains("://") or photos.to_lower().begins_with(projet):
			printerr("Indiquer un dossier de captures absolu hors du jeu")
			quit(6)
			return
		if DirAccess.make_dir_absolute(photos) != OK:
			printerr("Choisir un nouveau dossier de captures")
			quit(6)
			return
		var base: String = get_script().resource_path.get_base_dir()
		attente_visite.source_code = FileAccess.get_file_as_string(base.path_join("attente_visite.gd"))
		if attente_visite.reload() != OK:
			printerr("Contrôle du chargement absent ou invalide")
			quit(6)
			return
		jeu.interface.visible = false
		print("Profil ",p.qualite," · échelle ",root.scaling_3d_scale," · taille ",root.size)
	if liste.is_empty():
		for rec in v.promenade: liste.append(rec.id)
	for nom in liste:
		var indice:=-1
		for i in v.promenade.size():
			if v.promenade[i].id==nom: indice=i
		if indice==-1:
			printerr("Nom introuvable ",nom)
			erreurs+=1
			continue
		v.visiter(indice)
		# Une vue en vol conserve les appuis du marcheur. Les salles
		# indépendantes de la tour ont leur propre cycle de chargement.
		if photos and not jeu.passages.actif():
			if not v.cadre or not await attente_visite.charger(self,jeu.village,v.cadre.global_position,jeu.joueur.global_position):
				printerr("Vue incomplète ",nom)
				erreurs+=1
				continue
		for k in range(attente): await process_frame
		var rec:Dictionary=v.promenade[indice]
		if not v.cadre or not v.cadre.current:
			printerr("Cadre libéré tôt ",nom," ",v.origine," ",jeu.joueur.position," ",jeu.joueur.mobile.global_position," ",v.cap," ",jeu.joueur.cap)
			erreurs+=1
			continue
		var centre=jeu.passages.salle.global_position if jeu.passages.actif() else Vector3.ZERO
		var but=centre+Vector3(rec.axe[3],rec.axe[4],rec.axe[5])
		var ecart=v.cadre.unproject_position(but).distance_to(root.get_visible_rect().size*.5)
		var besoin_pied=centre+Vector3(rec.appui[0],rec.appui[1]-1.67,rec.appui[2])
		var delta=jeu.joueur.position.distance_to(besoin_pied)
		var dans_salle:bool = rec.has("passage")
		var niveau_ok:bool = not dans_salle or (jeu.passages.entree == int(rec.passage) and jeu.passages.niveau == int(rec.niveau))
		var mise_au_point:Vector3 = centre + Vector3(rec.axe[0],rec.axe[1],rec.axe[2])
		if not niveau_ok or jeu.passages.actif()!=dans_salle or v.cadre.global_position.distance_to(mise_au_point)>.002:
			printerr("Vérifier l'origine et le palier ", nom)
			erreurs+=1
		if not is_finite(ecart) or ecart>.51 or jeu.joueur.libre!=(rec.mode=="vol") or delta>.42:
			printerr("Écart ", nom," axe ",ecart, " pied ", delta)
			erreurs+=1
		print("Contrôle ",nom," · visée ",ecart," · pieds ",delta)
		if photos:
			await RenderingServer.frame_post_draw
			var fichier := photos.path_join(str(p.qualite)+"-"+nom+".png")
			var image := root.get_texture().get_image()
			if not image or FileAccess.file_exists(fichier) or image.save_png(fichier) != OK:
				printerr("Échec de la capture ",nom)
				erreurs+=1
	jeu.joueur.cap+=.021
	await process_frame
	await process_frame
	if v.cadre or root.get_camera_3d() not in [jeu.joueur.mobile,jeu.joueur.camera]:
		printerr("Objectif encore actif")
		erreurs+=1
	var reprise:int=v.indice
	var precedent:int=posmod(reprise-1,v.promenade.size())
	var chapitre:int=int(v.promenade[reprise].groupe)
	var suivant:int=v.debuts[posmod(chapitre+1,v.debuts.size())]
	var essais:=[
		[KEY_F5,false,reprise],
		[KEY_F7,false,precedent],
		[KEY_F8,false,reprise],
		[KEY_F8,true,suivant],
		[KEY_F7,true,v.debuts[chapitre]],
		[KEY_F4,false,v.debuts[chapitre]]
	]
	for essai in essais:
		var e=InputEventKey.new()
		e.pressed=true
		e.shift_pressed=essai[1]
		e.keycode=essai[0]
		# Vérifier aussi qu’aucun menu de la promenade ne capte ces touches.
		# push_input reste dans le viewport local du projet de visite.
		root.push_input(e,true)
		var relache:=e.duplicate() as InputEventKey
		relache.pressed=false
		root.push_input(relache,true)
		for k in range(5): await process_frame
		if v.indice!=essai[2] or (e.keycode!=KEY_F4 and not v.cadre):
			printerr("Navigation inattendue ", essai," · indice ",v.indice)
			erreurs+=1
	if v.cadre or v.ambiance or jeu.profil.donnees!=p:
		printerr("État non restitué")
		erreurs+=1
	print("Fin de visite · ",len(liste)," stations · ",erreurs," erreurs")
	await jeu._fermer(0 if not erreurs else 5)
