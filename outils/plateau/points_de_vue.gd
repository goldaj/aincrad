extends SceneTree
## Contrôle local des yeux à 1,67 m et des appuis des décors du 001.
## Uniquement les poses piétonnes demandées. Aucune entrée ou préférence lue.
const Monde = preload("res://paysage.gd")
const Marche = preload("res://marche.gd")
const Preferences = preload("res://preferences.gd")

var village := Monde.new()
var joueur := Marche.new()
var dt := 1./Engine.physics_ticks_per_second
var erreurs := 0
var sondes := 0

func _initialize() -> void:
	examiner.call_deferred()

func noter(ok:bool,nom:String,ecart:float) -> void:
	sondes+=1
	if not ok: erreurs+=1
	print("OK " if ok else "ÉCHEC ",nom," · écart ",snappedf(ecart,.001)," m · ",joueur.position)

func poser(position:Vector3,cote:float,nom:String) -> void:
	if not joueur.libre: joueur.basculer()
	joueur.mobile.global_position=position
	joueur._poser()
	for i in 12:
		await physics_frame
		if not joueur.libre: joueur.avancer(Vector3.ZERO,Marche.VITESSE,dt)
	var ecart:=joueur.position.distance_to(Vector3(position.x,cote,position.z))
	noter(not joueur.libre and joueur.is_on_floor() and ecart<.15,nom,ecart)

func marches_stele() -> void:
	# La plaque fait face à l'est du boulevard. Partir au-delà du premier
	# nez, traverser les quatre girons, lire le panneau puis redescendre.
	var centre:=Vector3(2856.24,0.,2945.86)
	centre.y=village.altitude(centre)
	var cote:=Vector3(sin(.591),0.,cos(.591))
	joueur.placer(centre+cote*5.73,.591,0.)
	for i in 12:
		await physics_frame
		joueur.avancer(Vector3.ZERO,Marche.VITESSE,dt)
	for sens:float in [-1.,1.]:
		var attendu:=centre+cote*(1.68 if sens<0. else 5.73)
		if sens<0.: attendu.y+=.588
		for i in 155:
			await physics_frame
			joueur.avancer(cote*sens,3.8,dt)
			if (attendu-joueur.position).dot(cote)*sens<=.057: break
		for i in 22:
			await physics_frame
			joueur.avancer(Vector3.ZERO,Marche.VITESSE,dt)
		var ecart:=attendu.distance_to(joueur.position)
		noter(joueur.is_on_floor() and ecart<.157,"lecture" if sens<0. else "redescente",ecart)

func seuil_galerie() -> void:
	# La marche de 15 cm est juste devant la première pile à l'est.
	# La ligne d'essai traverse son travertin à 3,55 m de l'axe du fût.
	var axe:=Vector3(sin(PI*.05),0.,-cos(PI*.05))
	var pivot:=Vector3(2834.,0.,3062.)+3.55*Vector3(cos(PI*.05),0.,sin(PI*.05))
	var pied:=pivot+axe*200.61
	pied.y=village.altitude(pied)
	joueur.placer(pied,-PI*.05,0.)
	for i in 12:
		await physics_frame
		joueur.avancer(Vector3.ZERO,Marche.VITESSE,dt)
	for sens:float in [1.,-1.]:
		var attendu:=pivot+axe*(205.18 if sens>0. else 200.61)
		attendu.y=village.altitude(attendu)
		if sens>0.: attendu.y+=.16
		for i in 130:
			await physics_frame
			joueur.avancer(axe*sens,3.8,dt)
			if (attendu-joueur.position).dot(axe)*sens<=.045: break
		for i in 19:
			await physics_frame
			joueur.avancer(Vector3.ZERO,Marche.VITESSE,dt)
		var ecart:=attendu.distance_to(joueur.position)
		noter(joueur.is_on_floor() and ecart<.12,"ressaut" if sens>0. else "sortie du portique",ecart)

func liaison(noms:PackedStringArray,poses:Dictionary) -> void:
	# La capsule parcourt les segments sans replacer le joueur au virage.
	# La cote du dernier point tient compte des appuis et des seuils.
	if noms.size()<2:
		erreurs+=1
		push_error("La traversée exige deux poses ou plus.")
		return
	var debut:Array=poses[noms[0]]
	joueur.placer(Vector3(debut[0],debut[1]-Marche.YEUX,debut[2]),0.,0.)
	for i in 12:
		await physics_frame
		joueur.avancer(Vector3.ZERO,Marche.VITESSE,dt)
	var trajet:=noms.duplicate()
	for i in range(noms.size()-2,-1,-1): trajet.append(noms[i])
	for j in range(1,trajet.size()):
		var p:Array=poses[trajet[j]]
		var but:=Vector3(p[0],p[1]-Marche.YEUX,p[2])
		var distance:=joueur.position.distance_to(but)
		for i in ceili(65.+distance/(dt*3.1)):
			var cap:=but-joueur.position
			cap.y=0.
			if cap.length()<.046: break
			await physics_frame
			joueur.avancer(cap.normalized(),minf(4.1,cap.length()*6.9),dt)
		for i in 11:
			await physics_frame
			joueur.avancer(Vector3.ZERO,Marche.VITESSE,dt)
		var ecart:=but.distance_to(joueur.position)
		noter(joueur.is_on_floor() and ecart<.149,"trajet "+trajet[j-1]+" → "+trajet[j],ecart)
		if ecart>=.149: return

func traversee_pavillon() -> void:
	# Repère du pavillon sur pilotis, en mètres. Repasser par la même allée au retour.
	var origine:=Vector3(2694.,0.,3843.)
	var axes:Array[Array]=[]
	for z:float in [-11.36,-4.737,-2.953,0.,2.953,4.737,11.36]:
		axes.append([-22.08,z,22.08,z])
	for x:float in [-20.662,-14.8,-12.,-4.,-1.224,1.224,4.,12.,14.8,20.662]:
		axes.append([x,-14.53,x,14.53])
	for x:float in [-12.,-4.,4.]:
		axes.append([x,-12.,x+8.,12.])
	axes.append([-18.213,17.4,-18.213,9.288])
	var metres:=0.
	for i in axes.size():
		var a:=axes[i]
		var poses:Dictionary={}
		var noms:=PackedStringArray()
		for j in [0,2]:
			var point:=origine+Vector3(a[j],0.,a[j+1])
			var nom:="pavillon %02d " % (i+1)+("A" if j==0 else "B")
			noms.append(nom)
			poses[nom]=[point.x,village.altitude(point)+Marche.YEUX,point.z]
		await liaison(noms,poses)
		metres+=2.*Vector2(a[0]-a[2],a[1]-a[3]).length()
	noter(village.plateau.seuils_001.objets.has("pavillon"),"seuil du pavillon chargé",.0)
	print("Sous le pavillon · ",axes.size()," allers-retours prévus · ",snappedf(metres,.01)," m en plan")

func examiner() -> void:
	var anomalies:=preload("res://anomalies.gd").new()
	OS.add_logger(anomalies)
	var serie:String=get_script().resource_path.get_base_dir().path_join("cotes.json")
	var noms:=PackedStringArray()
	var relier:=PackedStringArray()
	var jardins:=false
	var stele:=false
	var galerie:=false
	var pavillon:=false
	for a in OS.get_cmdline_user_args():
		if a.begins_with("--serie="): serie=a.trim_prefix("--serie=")
		elif a.begins_with("--vues="): noms=a.trim_prefix("--vues=").split(",",false)
		elif a.begins_with("--relier="): relier=a.trim_prefix("--relier=").split(",",false)
		elif a=="--jardins": jardins=true
		elif a=="--stele": stele=true
		elif a=="--galerie": galerie=true
		elif a=="--pavillon": pavillon=true
		else:
			push_error("Option inconnue "+a)
			quit(2)
			return
	var poses:Variant=JSON.parse_string(FileAccess.get_file_as_string(serie))
	if not poses is Dictionary or (noms.is_empty() and relier.is_empty() and not jardins and not stele and not galerie and not pavillon):
		push_error("Indiquer --vues=a,b ou --jardins et une série de poses absolues lisible.")
		quit(2)
		return
	for id in noms+relier:
		if not poses.has(id) or not poses[id] is Array or poses[id].size()!=6:
			push_error("Pose inconnue ou incomplète "+id)
			quit(2)
			return
	root.add_child(village)
	village.construire()
	village.set_process(false)
	var options:=Preferences.BASE.duplicate()
	village.regler(options)
	root.add_child(joueur)
	joueur.installer(village,options,false)
	await physics_frame
	for id in noms:
		var pose:Array=poses[id]
		var cible:=Vector3(pose[0],pose[1]-Marche.YEUX,pose[2])
		joueur.placer(cible,0.,0.)
		for i in 12:
			await physics_frame
			joueur.avancer(Vector3.ZERO,Marche.VITESSE,dt)
		var ecart:=cible.distance_to(joueur.position)
		noter(joueur.is_on_floor() and ecart<.15 and joueur.accessible(joueur.position,false),id,ecart)
	if not relier.is_empty(): await liaison(relier,poses)
	if stele: await marches_stele()
	if galerie: await seuil_galerie()
	if pavillon: await traversee_pavillon()
	if jardins:
		for d in village.plateau.tables.plates:
			if not d.has("pres"): continue
			var p:Vector3=d.position
			await poser(p+Vector3.UP*6.,p.y,"dessus "+d.id)
			var bas:=p-Vector3.UP*4.
			# Le regard passe sous la plateforme. L'appui le plus proche
			# admissible doit redevenir celui de la prairie.
			var sol:=village.altitude(Vector3(p.x,0.,p.z))
			await poser(bas,sol,"dessous "+d.id)
	joueur.repartir(Marche.DEPART)
	for i in 12:
		await physics_frame
		joueur.avancer(Vector3.ZERO,Marche.VITESSE,dt)
	var bilan:Dictionary=village.plateau.tables.bilan()
	if pavillon: noter(not village.plateau.seuils_001.objets.has("pavillon"),"pavillon restitué",.0)
	noter(joueur.is_on_floor() and bilan.appuis==0 and bilan.erreurs==0 and bilan.apports==bilan.restitutions and village.plateau.erreurs==0,"retour",.0)
	print(sondes," sondes · ",erreurs," échecs")
	joueur.queue_free()
	village.queue_free()
	await process_frame
	await process_frame
	OS.remove_logger(anomalies)
	var bilan_logs:Dictionary=anomalies.bilan()
	quit(1 if erreurs or bilan_logs.shaders or bilan_logs.scripts else 0)
