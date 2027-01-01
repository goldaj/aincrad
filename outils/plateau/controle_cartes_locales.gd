extends SceneTree
## Recette graphique du plan et de ses deux mini-cartes, sans charger le monde 3D.
## Le premier argument est un dossier de captures existant ou « - » pour ne
## rien écrire. La liste facultative des destinations suit le dossier.
const Passage=preload("res://interface/plan_passage.gd")
const Plan=preload("res://interface/carte_etage.gd")
const Karluin=preload("res://plateau/karluin.gd")
const Logis=preload("res://interface/plan_logis.gd")
const Atlas=preload("res://plateau/atlas.gd")
var ecran:=SubViewport.new()
var carte:=Passage.new()
var rue:=Passage.new()
var quartier:=Passage.new()
var erreurs:=0
var prises:=0
var maxi:=0
var relectures:=0
var lectures:=0
var temps:Array[int]=[]
var rappel:=0
var debut:=0
var dessins:=0

func _initialize() -> void:
	_lancer.call_deferred()

func _verifier(ok:bool,erreur:String) -> void:
	if not ok:
		erreurs+=1
		push_error(erreur)

func _fin() -> void:
	if not debut: return
	dessins+=1
	rappel+=Time.get_ticks_usec()-debut
	debut=0

func _ouvrir(c:Control,d:Dictionary,p:Vector2,s:Vector2,mini:bool) -> void:
	c.position=p
	c.size=s
	c.initialiser(d,ThemeDB.fallback_font,mini)

func _regard(d:Dictionary,i:int) -> void:
	# La sélection du menu et la couche de la mini-carte sont indépendantes.
	# La marche en situation vérifie séparément le changement réel de couche.
	d.sous_voute=(int(d.premier)+i) in d.sous_roche
	var pose:Array=d.poses[i]
	var p:=Vector2(pose[0],pose[2])
	var cap:=(-Vector2(pose[3],pose[4])+p).angle()-PI*.5
	for c:Control in [carte,rue,quartier]: c.altitude=pose[1]
	carte.accent=i
	carte.suivre(p,cap,2)
	Plan.localiser(carte,i)
	rue.suivre(p,cap,0)
	quartier.suivre(p,cap,1)

func _compter() -> int:
	return carte.relief_local.lectures+rue.relief_local.lectures+quartier.relief_local.lectures

func _verifier_plan(c:Control,sous:bool,id:int) -> void:
	var r=c.relief_local
	var n:int=r.actifs.size()
	maxi=maxi(maxi,n)
	var karluin:=Karluin.destination(id)
	var coupe:=karluin and not Logis.choisir(c).is_empty()
	var masque:=sous or coupe
	_verifier(r.visible!=masque and (n==0)==masque and n<=r.MAX_SECTEURS,"Secteurs %d"%id)
	_verifier((karluin or c.cadastre!=null) and c.sous_roche()==sous,"Couche %d"%id)
	if not coupe: _verifier(c.ouvrages!=null,"Ouvrages %d"%id)
	if masque: return
	for coin:Vector2 in [c.ici,c.centre,c.centre+c.size*c.pas*.5]:
		_verifier((r.transform*coin).distance_to(c.localiser(coin))<.01,"Décalage des axes %d"%id)
	for cle in r.actifs:
		_verifier(c.plan.secteurs.has(str(cle)),"Secteur absent %d"%id)

func _tester(d:Dictionary,i:int,sortie:String) -> void:
	var id:=int(d.premier)+i
	var avant:=_compter()
	var date:=Time.get_ticks_usec()
	_regard(d,i)
	await RenderingServer.frame_post_draw
	temps.append(Time.get_ticks_usec()-date)
	for c:Control in [carte,rue,quartier]: _verifier_plan(c,d.sous_voute,id)
	var apres:=_compter()
	lectures+=apres-avant
	var stable:=carte.cadastre
	var lots:=carte.ouvrages
	for j in 8:
		debut=Time.get_ticks_usec()
		_regard(d,i)
		await RenderingServer.frame_post_draw
	relectures+=_compter()-apres
	_verifier(_compter()==apres and carte.cadastre==stable and lots==carte.ouvrages,"Nouvelle lecture à vue fixe %d"%id)
	var image:=ecran.get_texture().get_image()
	_verifier(image.get_size()==ecran.size,"Dimensions %d"%id)
	# Une tuile peut déborder sur les marges si la hiérarchie de découpe change.
	for p:Vector2i in [Vector2i(588,140),Vector2i(588,300),Vector2i(778,232)]:
		var col:=image.get_pixelv(p)
		_verifier(col.r<.065 and col.g<.12 and col.b<.17,"Débordement %d"%id)
	if sortie!="-":
		var site:="karluin" if Karluin.destination(id) else Atlas.depuis_plan(d).to_lower()
		var fichier:=sortie.path_join(site+"_"+str(id)+".png")
		_verifier(image.save_png(fichier)==OK,"Écriture %d"%id)
	prises+=1

func _lancer() -> void:
	var args:=OS.get_cmdline_user_args()
	var sortie:="-" if args.is_empty() else args[0]
	if DisplayServer.get_name()=="headless" or (sortie!="-" and not DirAccess.dir_exists_absolute(sortie)):
		push_error("Utiliser le bureau graphique isolé avec un dossier de sortie existant ou -")
		quit(2)
		return
	ecran.size=Vector2i(835,466)
	ecran.render_target_update_mode=SubViewport.UPDATE_ALWAYS
	ecran.disable_3d=true
	root.add_child(ecran)
	var fond:=ColorRect.new()
	fond.color=Color("07141c")
	fond.size=Vector2(ecran.size)
	ecran.add_child(fond)
	for c:Control in [carte,rue,quartier]: ecran.add_child(c)
	quartier.draw.connect(_fin)
	var ids:={}
	for a in args.slice(1):
		if not a.is_valid_int() or (not Karluin.destination(a.to_int()) and Atlas.destination(a.to_int())==""):
			push_error("Destination inconnue")
			quit(2)
			return
		ids[a.to_int()]=true
	for nom:String in ["Karluin"]+Atlas.SITES.keys():
		var d:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://monde/"+nom.to_lower()+".json"))
		d.sous_roche=d.get("sous_roche",[]).map(func(id): return int(id))
		_ouvrir(carte,d,Vector2(4,4),Vector2(581,458),false)
		_ouvrir(rue,d,Vector2(591,4),Vector2(240,226),true)
		_ouvrir(quartier,d,Vector2(591,236),Vector2(240,226),true)
		for i in d.stations.size():
			if ids.is_empty() or ids.has(int(d.premier)+i): await _tester(d,i,sortie)
		carte.cadrer()
		rue.cadrer()
		quartier.effacer()
		await RenderingServer.frame_post_draw
		for c:Control in [carte,rue,quartier]:
			var r=c.relief_local
			_verifier(not r.visible and r.actifs.is_empty() and not r.flux,"Libération "+nom)
			c.effacer()
	_verifier(prises>0 and (ids.is_empty() or prises==ids.size()) and dessins==8*prises,"Nombre de vues")
	if not temps.is_empty():
		temps.sort()
		print("Premier affichage en µs · médiane ",temps[floori(temps.size()*.5)]," · maximum ",temps[-1])
	print(prises," lieux · ",lectures," secteurs lus · ",maxi," simultanés par vue · ",relectures," relectures")
	print(dessins," rafraîchissements · moyenne en µs ",roundi(rappel/maxf(1.,dessins))," · ",erreurs," erreurs")
	quit(1 if erreurs else 0)
