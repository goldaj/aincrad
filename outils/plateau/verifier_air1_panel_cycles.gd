extends SceneTree
## Banc de visites courtes/reprises, pas un substitut à verifier_acces_001.
var jeu:Node3D
var p:Node3D
var j:CharacterBody3D
var n:=0
var echecs:=0
var args:Dictionary={}
const LOTS={"e00003":30,"e00004":32,"e00016":121}
func _initialize() -> void: call_deferred("_lancer")
func controle(ok:bool,nom:String) -> bool:
	n+=1
	if not ok:
		echecs+=1
		printerr("ECART_CYCLE ",nom)
	return ok
func attendre(tours:=15) -> void:
	for i in tours: await physics_frame
func face(cap:float) -> void:
	j.cap=cap
	j.tangage=0.
	j.camera.rotation=Vector3(0.,cap,0.)
func franchir(id:int,dedans:bool) -> bool:
	if not controle(j.is_on_floor() and p.trouver()==id and not p._indication(id).is_empty(),"seuil E "+str(id)):return false
	p.demander()
	print("AIR_GATE ",p.interieurs.air1.actif," ",p.interieurs.air1.erreur_config," / ",p.interieurs.erreur_entree()," ",p.interieurs.air1.metrics)
	if not controle(p.bascule==id,"début fondu"):return false
	await attendre(ceili(Engine.physics_ticks_per_second*.89))
	return controle(p.actif()==dedans and p.fondu<=0. and p.bascule==-1,"fin fondu")
func telemetrie(cle:String,i:int,etape:String,ms:float) -> void:
	print("CYCLE_AIR1 ",JSON.stringify({"cle":cle,"i":i,"etape":etape,"utc":Time.get_unix_time_from_system(),"ms":ms,"memoire_godot":OS.get_static_memory_usage(),"montes":p.interieurs.paquets.montes.size(),"air":p.interieurs.air1.metrics,"salle":p.salle!=null,"banques":p.banques.size()}))
func _lancer() -> void:
	print("CYCLE_PID ",OS.get_process_id())
	for a in OS.get_cmdline_user_args():args[a.get_slice("=",0)]=a.get_slice("=",1)
	jeu=load("res://horunka.tscn").instantiate()
	jeu.anomalies=jeu.Anomalies.new()
	OS.add_logger(jeu.anomalies)
	root.add_child(jeu)
	jeu.test=true
	jeu.commande_test=Vector3.ZERO
	p=jeu.passages
	j=jeu.joueur
	if not jeu.demarre:jeu._jouer()
	await attendre()
	if args.has("--reprendre"):
		await reprise()
	else:
		var cles:Array=Array(String(args.get("--lieu","e00003,e00004,e00016")).split(","))
		for cle:String in cles:
			controle(LOTS.has(cle),"panel ID "+cle)
		var tours:=int(args.get("--visites","10"))
		for i in tours:
			if not await visite(cles[i%cles.size()],i+1):break
	controle(jeu.anomalies.bilan().scripts==0 and jeu.anomalies.bilan().shaders==0,"moteur")
	print("Cycles AIR1 : ",n," contrôles, ",echecs," écarts")
	jeu._fermer(1 if echecs else 0)
func visite(cle:String,i:int) -> bool:
	var d:Dictionary=p.interieurs.plan_du_lieu(cle)
	if not controle(not d.is_empty(),"plan "+cle):return false
	var id:=int(d.id)
	p.interieurs.rejoindre(p,id)
	await attendre(24)
	var angle:=atan2(d.dehors[0],d.dehors[1])
	face(angle)
	var pos:Vector3=j.position
	telemetrie(cle,i,"rue",0.)
	if args.has("--refus-air"):
		controle(p.trouver()==id,"seuil E existant")
		p.demander()
		controle(p.bascule==-1 and p.fondu<=0. and not p.actif() and p.banques.is_empty(),"refus avant fondu et banques intactes")
		controle(String(args["--refus-air"]) in p.interieurs.erreur_entree(),"motif refus")
		await attendre(6)
		controle(j.position.distance_to(pos)<.2 and j.is_on_floor(),"rue intacte")
		return true
	var debut:=Time.get_ticks_usec()
	if not await franchir(id,true):return false
	telemetrie(cle,i,"entree",(Time.get_ticks_usec()-debut)*.001)
	controle(p.banques.has(cle) and p.banques[cle].size()==LOTS[cle],"expected native bank lot count")
	controle(p.interieurs.air1.valide(cle) and p.interieurs.air1.cache_sha==p.interieurs.air1.entries[cle].sha256,"exact AIR1 provider identity")
	controle(p.surface is ShaderMaterial and p.surface.shader is Shader,"native shader material attached")
	controle(j.camera.environment!=null and j.mobile.environment==j.camera.environment,"native camera environment")
	controle(p.site==cle and p.entree==id and p.salle!=null and p.banques.has(cle),"identité et banque")
	controle(not jeu.village.visible and not jeu.village.is_processing() and j.collision_mask==p.COUCHE,"secteur isolé")
	controle(j.is_on_floor() and j.accessible(j.position),"appui intérieur")
	if args.has("--sauve-haut"): return await sauver_haut(d)
	# Une courte avance et son retour, sans téléportation dans la salle.
	var accueil:Vector3=j.position
	face(0.)
	jeu.commande_test=Vector3.FORWARD*.35
	await attendre(12)
	jeu.commande_test=Vector3.ZERO
	await attendre(5)
	controle(j.position.distance_to(accueil)>.06 and j.is_on_floor(),"pas intérieur")
	jeu.commande_test=Vector3.BACK*.35
	await attendre(12)
	jeu.commande_test=Vector3.ZERO
	await attendre(6)
	controle(j.position.distance_to(accueil)<.30 and j.is_on_floor(),"retour à l'accueil")
	if i<=4 or i%10==0:
		jeu._menu("plan")
		await process_frame
		controle(jeu.interface.souterrain==cle and jeu.interface.carte.plan.id==id,"carte distincte")
		jeu._jouer()
	if args.has("--halte-temoin"):
		controle(p.halte.retenir(p)==ERR_UNAVAILABLE,"halte intérieure non prise en charge dans le témoin")
	if args.has("--sauve"):
		var q:Vector3=j.position-p.salle.position
		controle(p.halte.retenir(p)==OK,"halte écrite")
		var lu:Dictionary=p.halte.lire()
		controle(lu.get("air_sha256")==p.interieurs.air1.cache_sha,"identite recette sauvegardee")
		controle(lu.get("cle")==cle and lu.get("id")==id and Vector3(lu.get("x",INF),lu.get("y",INF),lu.get("z",INF)).distance_to(q)<.001,"halte exacte")
		print("PAQUET_HALTE_SAUVEE ",JSON.stringify(lu))
	face(PI)
	debut=Time.get_ticks_usec()
	if not await franchir(id,false):return false
	await attendre(5)
	telemetrie(cle,i,"sortie",(Time.get_ticks_usec()-debut)*.001)
	controle(not p.actif() and p.salle==null and p.banques.is_empty() and p.lumieres.is_empty(),"salle libérée")
	controle(jeu.village.visible and jeu.village.is_processing() and j.collision_mask==7 and j.is_on_floor(),"rue restaurée")
	controle(Vector2(j.position.x,j.position.z).distance_to(Vector2(pos.x,pos.z))<.2,"même seuil extérieur")
	return true
# Suivre le parcours déclaré jusqu'à deux appuis du dernier niveau,
# sans téléportation interne. Une sauvegarde haute ne prétend pas refaire la descente.
func sauver_haut(d:Dictionary) -> bool:
	var hauts:=0
	var altitude_max:=0.
	for piece:Array in d.pieces:altitude_max=maxf(altitude_max,float(piece[4]))
	if not controle(altitude_max>.6 and d.has("parcours"),"upper floor route declared"):return false
	for cible:Array in d.parcours:
		var b:Vector3=p.salle.position+Vector3(cible[0],float(cible[2]) if cible.size()>2 else .0,cible[1])
		var delta:Vector3=b-j.position
		delta.y=0.
		var delai:=ceili((delta.length()/4.12+1.25)*Engine.physics_ticks_per_second)
		while delta.length()>.116 and delai>0:
			face(atan2(-delta.x,-delta.z))
			jeu.commande_test=Vector3.FORWARD*minf(1.,delta.length()*2.9)
			await physics_frame
			delta=b-j.position
			delta.y=0.
			delai-=1
		jeu.commande_test=Vector3.ZERO
		await attendre(7)
		if not controle(j.position.distance_to(b)<.245 and j.is_on_floor(),"trajet vers halte haute "+str(cible)):return false
		if cible.size()>2 and float(cible[2])>altitude_max-.05:hauts+=1
		if hauts>=2:
			controle(p.halte.retenir(p)==OK,"halte du niveau haut écrite")
			var lu:Dictionary=p.halte.lire()
			controle(lu.get("y",0.)>altitude_max-.10 and lu.get("cle")==p.site,"coordonnée haute sauvegardée")
			print("PAQUET_HALTE_SAUVEE ",JSON.stringify(lu))
			return true
	return controle(false,"aucun appui du niveau haut atteint")

func reprise() -> void:
	var d:Dictionary=p.halte.lire()
	if args.has("--refus-halte"):
		var position:Vector3=j.position
		controle(d.is_empty(),"halte incompatible refusée à la lecture")
		await p.halte.reprendre(p)
		await attendre(6)
		controle(not p.actif() and j.position.distance_to(position)<.2 and p.banques.is_empty(),"halte incompatible sans déplacement")
		return
	if not controle(not d.is_empty(),"halte lue dans un nouveau processus"):return
	controle(not p.actif(),"avant reprise, banque absente et jeu dans rue")
	var pos:Vector3=j.position
	await p.halte.reprendre(p)
	await attendre(16)
	if args.has("--refus-reprise"):
		controle(not p.actif() and j.position.distance_to(pos)<.2 and p.banques.is_empty(),"reprise indisponible sans déplacement")
		return
	controle(p.interieurs.air1.valide(d.cle) and p.interieurs.air1.cache_sha==d.get("air_sha256",""),"same runtime recipe after restart")
	controle(p.actif() and p.site==d.cle and p.entree==int(d.id) and j.is_on_floor(),"reprise pièce / ID / appui")
	var q:Vector3=p.salle.position+Vector3(d.x,d.y,d.z)
	controle(j.position.distance_to(q)<.20,"reprise position relative")
	controle(absf(wrapf(j.cap-float(d.cap),-PI,PI))<.02 and absf(j.tangage-float(d.tangage))<.02,"reprise orientation")
	jeu._menu("plan")
	await process_frame
	controle(jeu.interface.souterrain==d.cle and jeu.interface.carte.plan.id==int(d.id),"reprise carte")
	if args.has("--haut"):
		var altitude_max:=0.
		for piece:Array in p.plan.pieces:altitude_max=maxf(altitude_max,float(piece[4]))
		controle(float(d.y)>altitude_max-.10 and absf(jeu.interface.carte.altitude-float(d.y))<.2,"carte et position du niveau haut au redémarrage")
		jeu._jouer()
		return
	jeu._jouer()
	face(PI)
	if not await franchir(int(d.id),false):return
	controle(p.salle==null and p.banques.is_empty() and jeu.village.visible,"sortie après reprise")
