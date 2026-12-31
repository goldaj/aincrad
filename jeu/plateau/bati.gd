extends Node3D
## Extérieurs du plateau 001. Chaque secteur regroupe ses propres MultiMesh
## sans lier les obstacles du marcheur au rayon de la caméra en vol.
const Portees = preload("res://rendu/portees.gd")
const Atelier = preload("res://rendu/atelier.gd")
const Ensembles = preload("res://plateau/ensembles.gd")
const INDEX = "res://monde/bati.json"
const DONNEES = "res://monde/bati.bin"
const AXE := Vector3(0.,18.55,7.2)
const VITESSE_AILES:=.486
const BUDGET_US := 1550
const PAS_VUE := 6.
const PAS_PIED := 7.
const CONTACT := 68.
const AVANCE := 158.
# Fin du fondu du relief dans air.gdshaderinc. Une courtine peut couper
# plusieurs secteurs, chacun doit rester présent jusqu’au bout du fondu.
const FONDU := 45.

var monde: Node3D
var reserve: FileAccess
var catalogue: Dictionary
var bornes_min := PackedVector3Array()
var bornes_max := PackedVector3Array()
var secteurs: Array
var ressources: Array
var noms := PackedStringArray()
var banques := PackedStringArray()
var escaliers := {}
var tribune:Dictionary = {}
var palettes := {}
var rues:=preload("res://plateau/soleil_de_rue.gd").new()
var chargements := {}
var retenues := {}
var visibles := {}
var contacts := {}
var demande := []
var coquilles := Node3D.new()
var appuis := Node3D.new()
var moulins := {}
var fontaines := {}
var options := {"qualite":2, "horizon":750, "detail":0, "ombres":2, "vent":1., "soir":0.}
var pres := 56.
var quartier := 228.
var horizon := 750.
var dernier_oeil := Vector3.INF
var dernier_pied := Vector3.INF
var phase := 0.
var erreurs := 0
var charges := 0
var retraits := 0
var relais := 0
var entrees_sol := 0
var sorties_sol := 0
var lectures := 0
var restitutions := 0
var actifs := [0,0,0]
var quantite := 0
var volumes := 0
var cout_us := 0
var pic_us := 0

func _signaler(raison: String) -> void:
	erreurs+=1
	push_error("Architecture du premier plateau · "+raison)

func initialiser(paysage: Node3D) -> void:
	monde=paysage
	name="Bati"
	coquilles.name="Façades"
	appuis.name="Obstacles"
	add_child(coquilles)
	add_child(appuis)
	reserve=FileAccess.open(DONNEES,FileAccess.READ)
	var index=JSON.parse_string(FileAccess.get_file_as_string(INDEX))
	if not index is Dictionary or index.get("schema","")!="aincrad.bati/1" or int(index.plateau)!=1:
		_signaler("index du plateau absent ou incompatible")
		return
	if not reserve or reserve.get_length()!=int(index.octets) or reserve.get_buffer(4).get_string_from_ascii()!="BA01":
		_signaler("archive incomplète")
		return
	catalogue=index
	tribune=index.get("tribune",{})
	secteurs=index.secteurs
	ressources=index.ressources
	noms=PackedStringArray(index.noms)
	banques=PackedStringArray(index.banques)
	for cle: String in index.escaliers:
		escaliers[int(cle)]=index.escaliers[cle]
	for secteur: Array in secteurs:
		var b: Array=secteur[1]
		bornes_min.push_back(Vector3(b[0],b[1],b[2]))
		bornes_max.push_back(Vector3(b[3],b[4],b[5]))
	set_process(false)

func palier_theatre(p:Vector3) -> float:
	# La capsule et l'arrivée en plan lisent le même dessin. La voûte
	# latérale reste un passage au niveau de la rue.
	if tribune.is_empty(): return -INF
	var o:Array=tribune.origine
	var q:=Vector2(p.x-o[0],p.z-o[2]).rotated(-float(o[3]))
	if q.length_squared()>22.*22.: return -INF
	var h:=float(o[1])
	var e:Array=tribune.estrade
	var a:Array=tribune.acces
	if absf(q.x)<float(e[0]) and q.y>=float(a[0][0]) and q.y<=float(a[1][0]):
		var avant:=inverse_lerp(float(a[0][0]),float(a[0][1]),q.y)
		var arriere:=inverse_lerp(float(a[1][0]),float(a[1][1]),q.y)
		return h+float(e[3])*clampf(minf(avant,arriere),0.,1.)
	if absf(q.x)<float(e[1]) and q.y>=float(e[2]) and q.y<=float(a[1][1]):
		# L'atelier s'ouvre au revers du mur. Aucun plancher de scène sous l'établi.
		var retour:Array=tribune.get("angle_ouest",[])
		if retour.size()==2 and q.x<float(retour[0]) and q.y>float(retour[1]): return -INF
		return h+float(e[3])
	# Les centres des couronnes glissent selon le rayon. Résoudre
	# (x + k*r)^2 + z^2 = r^2 donne l'angle, puis la corde donne l'appui.
	var decalage:Array=tribune.get("derive",[0.,0.])
	var k:=float(decalage[0])
	var x:=q.x-k*float(decalage[1])
	var module:=(k*x+sqrt(x*x+(1.-k*k)*q.y*q.y))/(1.-k*k)
	var angle:=atan2(x+k*module,-q.y)
	if q.x>8.99 and q.y>-.263*q.x and q.y<.151*q.x:
		# La loge conserve le niveau de la rue à l'aller comme au retour.
		# Les polygonales sont rangées dans le sens positif des XZ.
		for dalle:Array in tribune.get("terrasse",[]):
			if float(dalle[1])>0. and p.y<h+float(dalle[1]): continue
			var coins:Array=dalle[0]
			var precedent:=Vector2(coins[-1][0],coins[-1][1])
			var dessus:=true
			for c:Array in coins:
				var suivant:=Vector2(c[0],c[1])
				if (suivant-precedent).cross(q-precedent)<-.0001:
					dessus=false
					break
				precedent=suivant
			if dessus: return h+float(dalle[2])
	if q.y>0. or module<8.51: return -INF
	for s:Array in tribune.secteurs:
		var debut:=float(s[0])
		var fin:=float(s[1])
		if angle<debut or angle>=fin: continue
		# La collision va d'une corde à la suivante. Mesurer un arc
		# circulaire ici décalerait l'appui au milieu des grands secteurs.
		var milieu:=.5*(debut+fin)
		var r:=(x*sin(milieu)-q.y*cos(milieu))/(cos(.5*(fin-debut))-k*sin(milieu))
		var b:Array=tribune.rampe
		var plafond:=float(b[3])
		if s[5]:
			if r<float(b[0]) or r>float(b[2]): return -INF
			var t:=clampf(inverse_lerp(float(b[0]),float(b[1]),r),0.,1.)
			return h+lerpf(-.012,plafond,t)
		if s.size()>6 and r<float(s[6]): return -INF
		var rang:=1+floori((r-float(s[2]))/float(s[3]))
		var y:=float(s[4])*rang
		if rang>0 and y<=plafond+.0001: return h+y
		return -INF
	return -INF

func regler(o: Dictionary) -> void:
	options=o.duplicate()
	rues.ajuster(o,monde.ambiance.soleil.global_basis.z)
	var q:=Portees.niveau(o)
	horizon=float(o.horizon)
	pres=minf(horizon,Portees.etendre([32.,43.,56.,86.,118.][q],o))
	quartier=minf(horizon,maxf(pres,[121.,168.,228.,344.,494.][q]))
	for i: int in visibles:
		var v: Dictionary=visibles[i]
		for objet in v.noeud.get_children():
			if objet is GeometryInstance3D:
				_ombre(objet,v.niveau)
	for eau: Node3D in fontaines:
		eau.regler(o,monde.ambiance.soleil.global_basis.z)
	dernier_oeil=Vector3.INF
	set_process(not moulins.is_empty() and o.vent>0.)

func _bloc(plage: Array) -> PackedByteArray:
	var debut:=int(plage[0])
	var n:=int(plage[1])
	reserve.seek(debut)
	var tampon:=reserve.get_buffer(n)
	if tampon.size()!=n:
		_signaler("lecture incomplète au décalage %d"%debut)
	return tampon

func _appuis(i: int) -> void:
	var plage: Array=secteurs[i][2][3]
	var n:=int(plage[2])
	var v:=_bloc(plage).to_float32_array()
	if n*7!=v.size():
		_signaler("appuis illisibles dans le secteur %d"%i)
		return
	var ancre:=Node3D.new()
	ancre.name="Secteur_%d"%i
	var corps:=StaticBody3D.new()
	corps.collision_layer=2
	corps.collision_mask=0
	ancre.add_child(corps)
	for j in n:
		var k:=7*j
		var espace:=CollisionShape3D.new()
		if v[k+5]==0.:
			var fut:=CylinderShape3D.new()
			fut.radius=.5*v[k+3]
			fut.height=v[k+4]
			espace.shape=fut
		else:
			var boite:=BoxShape3D.new()
			boite.size=Vector3(v[k+3],v[k+4],v[k+5])
			espace.shape=boite
		espace.transform=Transform3D(Basis(Vector3.UP,-v[k+6]),Vector3(v[k],v[k+1],v[k+2]))
		corps.add_child(espace)
	if escaliers.has(i):
		# Les gradins sont solides. Les plans des marches et du
		# perron du pont stabilisent le point de vue à la descente.
		if int(escaliers[i][2])>0:
			var tr:=_bloc(escaliers[i]).to_vector3_array()
			var forme:=ConcavePolygonShape3D.new()
			forme.backface_collision=true
			forme.set_faces(tr)
			var marches_pierre:=CollisionShape3D.new()
			marches_pierre.shape=forme
			corps.add_child(marches_pierre)
		for j in escaliers[i][3].size():
			var pente:Array=escaliers[i][3][j]
			var girons:=CollisionShape3D.new()
			var points:=PackedVector3Array()
			if i==int(tribune.get("secteur",-1)) and j>=int(tribune.premiere_pente) and j<int(tribune.premiere_pente)+5:
				# Soustraire l'origine du théâtre avant la conversion en Vector3.
				# Environ trois kilomètres séparent ces rampes de l'origine du monde.
				var locale:=PackedVector3Array()
				var o:Array=tribune.origine
				girons.position=Vector3(o[0],o[1],o[2])
				for pt in pente:
					locale.push_back(Vector3(pt[0]-o[0],pt[1]-o[1],pt[2]-o[2]))
				# Deux triangles par plan de marche, même inclinaison sur toute
				# la largeur du trapèze. Le bord supérieur forme un repos à plat.
				for bord in range(0,10,2):
					var suivant:=(bord+2)%10
					for q in [bord,bord+1,suivant+1,bord,suivant+1,suivant]:
						points.push_back(locale[q])
				for cote in 2:
					for bord in [2,4,6]:
						for q in [0,bord,bord+2]:
							points.push_back(locale[q+cote])
				var surface:=ConcavePolygonShape3D.new()
				surface.backface_collision=true
				surface.set_faces(points)
				girons.shape=surface
			else:
				for pt in pente:
					points.push_back(Vector3(pt[0],pt[1],pt[2]))
				var rampe:=ConvexPolygonShape3D.new()
				rampe.points=points
				girons.shape=rampe
			corps.add_child(girons)
	appuis.add_child(ancre)
	contacts[i]=ancre
	volumes+=n
	entrees_sol+=1

func _sol(pied: Vector3) -> void:
	dernier_pied=pied
	# Le secteur d'un monument géant peut être éloigné de sa propre porte.
	# Mesurer sur le volume total du lot, sans supposer de rayon maximal.
	for i in secteurs.size():
		var d:=pied.distance_squared_to(pied.clamp(bornes_min[i],bornes_max[i]))
		if d<=CONTACT*CONTACT:
			if not contacts.has(i): _appuis(i)
		elif d>(CONTACT+24.)*(CONTACT+24.) and contacts.has(i):
			_rendre_appui(i)

func _rendre_appui(i:int) -> void:
	var ancre: Node3D=contacts[i]
	appuis.remove_child(ancre)
	ancre.queue_free()
	contacts.erase(i)
	volumes-=int(secteurs[i][2][3][2])
	sorties_sol+=1

func suspendre() -> void:
	set_process(false)
	retenues.clear()
	demande.clear()
	Ensembles.terminer_lectures(chargements)
	for i:int in visibles.keys(): _retirer(i)
	for i:int in contacts.keys(): _rendre_appui(i)
	restitutions+=palettes.size()
	palettes.clear()
	rues.vider()
	dernier_oeil=Vector3.INF
	dernier_pied=Vector3.INF

func _preparer(cle: String) -> void:
	if palettes.has(cle) or chargements.has(cle): return
	var chemin:="res://art/bati-%s.glb"%cle
	var statut:=ResourceLoader.load_threaded_request(chemin,"PackedScene")
	if statut!=OK:
		_signaler("ouverture de la banque "+cle)
		return
	chargements[cle]=chemin

func _exit_tree() -> void:
	Ensembles.terminer_lectures(chargements)

func _reception(force: bool) -> void:
	for cle: String in chargements.keys():
		var chemin: String=chargements[cle]
		if not force and ResourceLoader.load_threaded_get_status(chemin)==ResourceLoader.THREAD_LOAD_IN_PROGRESS:
			continue
		var scene:=ResourceLoader.load_threaded_get(chemin) as PackedScene
		chargements.erase(cle)
		if not scene:
			_signaler("banque indisponible "+cle)
			return
		if not retenues.has(cle): continue
		var lot:=scene.instantiate()
		var palette:={}
		for piece in lot.find_children("*","MeshInstance3D",true,false):
			palette[str(piece.name)]=piece.mesh
		lot.free()
		for j in noms.size():
			if banques[j]==cle and not palette.has(noms[j]):
				_signaler("maillage absent "+noms[j])
				return
		palettes[cle]=palette
		lectures+=1

func _ombre(objet: GeometryInstance3D,niveau: int) -> void:
	var actif:=int(options.ombres)>0 and niveau<2
	objet.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_ON if actif else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	# Le groupe proche utilise son maillage de création, y compris si le joueur
	# étend le plein détail au-delà du rayon de proximité habituel.
	# Les travées d'arc et les coupoles ont déjà leur silhouette dédiée.
	# Une seconde réduction automatique peut y creuser un trou à distance.
	var monument: bool=(palettes.has("monuments") and palettes.monuments.has(str(objet.name))) \
		or (palettes.has("palais") and palettes.palais.has(str(objet.name))) \
		or (palettes.has("verrieres") and palettes.verrieres.has(str(objet.name))) \
		or (palettes.has("enceinte") and palettes.enceinte.has(str(objet.name)))
	objet.lod_bias=128. if niveau==0 or monument else 1.

static func axe_voiles(pose:Transform3D,modele:String) -> Transform3D:
	# La toiture du fournil adossé au moulin central monte à 5,978 m.
	# Limiter le rayon des toiles et des vergues, tout en gardant le même moyeu.
	var base:=pose.translated_local(AXE)
	if modele.begins_with("Eolienne0_"):
		base=base.scaled_local(Vector3(.936,.936,1.))
	return base

func dephasage(x: float) -> float:
	return fposmod(x*.1769,PI*.5)

func _meunerie(noeud: Node3D,pose: Transform3D,niveau: int,modele:String) -> void:
	var rotor:=MeshInstance3D.new()
	rotor.mesh=palettes.vallee["Ailes_%d"%niveau]
	rotor.material_override=monde.enduit
	_ombre(rotor,niveau)
	var decal:=dephasage(pose.origin.x)
	var base:=axe_voiles(pose,modele)
	rotor.transform=base.rotated_local(Vector3.BACK,phase+decal)
	moulins[rotor]=[base,decal]
	noeud.add_child(rotor)

func _process(delta: float) -> void:
	phase=fposmod(phase+delta*VITESSE_AILES*float(options.vent),TAU)
	for rotor: MeshInstance3D in moulins:
		var p: Array=moulins[rotor]
		rotor.transform=p[0].rotated_local(Vector3.BACK,phase+p[1])

func _bassin(noeud: Node3D,pose: Transform3D,haute: bool) -> void:
	# Les maillages restent disponibles quand le secteur d'Horunka a rendu
	# ses enfants. Chaque vasque de Tolbana garde ses propres gouttes.
	var eau: Node3D
	var soleil: Vector3=monde.ambiance.soleil.global_basis.z
	if haute:
		eau=preload("res://plateau/fontaine_haute.gd").new()
		eau.initialiser({"eau":[0.,0.],"sol":0.},monde.ambiance.bruit)
		eau.regler(options,soleil)
	else:
		eau=monde.ambiance.eau.replique(options,soleil)
	eau.transform=pose.scaled_local(Vector3.ONE*1.56)
	noeud.add_child(eau)
	fontaines[eau]=true

func _retirer(i: int) -> void:
	var groupe: Dictionary=visibles[i]
	var noeud: Node3D=groupe.noeud
	if groupe.mobile:
		for piece in noeud.get_children():
			moulins.erase(piece)
			fontaines.erase(piece)
	coquilles.remove_child(noeud)
	noeud.queue_free()
	actifs[groupe.niveau]-=1
	quantite-=int(groupe.total)
	visibles.erase(i)
	retraits+=1

func _monter(i: int,niveau: int) -> bool:
	for cle in ressources[int(secteurs[i][3])]:
		if not palettes.has(cle): return false
	var plage: Array=secteurs[i][2][niveau]
	var tampon:=_bloc(plage)
	if erreurs: return false
	var noeud:=Node3D.new()
	noeud.name="Secteur_%d"%i
	var position:=0
	var total:=0
	var mobile:=false
	for _k in int(plage[2]):
		var j:=tampon.decode_u32(position)
		var n:=tampon.decode_u32(position+4)
		position+=8
		if j>=noms.size() or n<1 or position+64*n>tampon.size():
			_signaler("trame d'instances illisible dans le secteur %d"%i)
			noeud.free()
			return false
		var nom:=noms[j]
		var lot:=MultiMesh.new()
		lot.transform_format=MultiMesh.TRANSFORM_3D
		lot.use_colors=true
		lot.mesh=palettes[banques[j]][nom]
		lot.instance_count=n
		var lignes:=tampon.slice(position,position+64*n).to_float32_array()
		lot.buffer=lignes
		position+=64*n
		total+=n
		var objet:=MultiMeshInstance3D.new()
		objet.name=nom
		objet.multimesh=lot
		objet.material_override=rues.obtenir(banques[j],monde,options)
		_ombre(objet,niveau)
		noeud.add_child(objet)
		if nom.begins_with("Eolienne"):
			for k in n:
				_meunerie(noeud,Atelier.pose(lignes,k*16),niveau,nom)
			mobile=true
		if nom.begins_with("Fontaine") and niveau==0:
			for k in n:
				_bassin(noeud,Atelier.pose(lignes,k*16),nom.begins_with("FontaineTilleul"))
			mobile=true
	# L'ancien groupe et son remplaçant ne cohabitent jamais à l'écran.
	if visibles.has(i):
		_retirer(i)
		relais+=1
	coquilles.add_child(noeud)
	visibles[i]={"noeud":noeud, "niveau":niveau, "mobile":mobile, "total":total}
	actifs[niveau]+=1
	quantite+=total
	charges+=1
	return true

func _cibler(oeil: Vector3,force: bool) -> void:
	dernier_oeil=oeil
	demande.clear()
	retenues.clear()
	var limite:=horizon+AVANCE
	for i in secteurs.size():
		var delta:=oeil-oeil.clamp(bornes_min[i],bornes_max[i])
		var rayon2:=delta.x*delta.x+delta.z*delta.z
		var actif:=visibles.has(i)
		if rayon2>limite*limite:
			if actif: _retirer(i)
			continue
		for cle in ressources[int(secteurs[i][3])]:
			retenues[cle]=true
		var fin:=horizon+FONDU+PAS_VUE+(16. if actif and not force else 0.)
		if rayon2>fin*fin:
			if actif: _retirer(i)
			continue
		# La silhouette partage le disque du sol, le détail dépend
		# toujours de la distance réelle au regard, altitude incluse.
		var d:=delta.length()
		var ancien:=int(visibles[i].niveau) if actif else -1
		var r0:=pres+PAS_VUE+(9. if ancien==0 and not force else 0.)
		# La marge de maintien ne s'applique pas à la première apparition.
		var r1:=quartier+PAS_VUE+(22. if actif and ancien<=1 and not force else 0.)
		var voulu:=0 if d<=r0 else 1 if d<=r1 else 2
		if ancien!=voulu: demande.append(Vector3(d,i,voulu))
	for cle: String in retenues: _preparer(cle)
	for cle: String in palettes.keys():
		if not retenues.has(cle):
			palettes.erase(cle)
			rues.rendre(cle)
			restitutions+=1
	# Trier au déplacement, une seule fois, pour dépiler le plus proche.
	demande.sort_custom(func(a: Vector3,b: Vector3): return a.x>b.x)

func suivre(oeil: Vector3,pied: Vector3,force: bool=false) -> void:
	if erreurs: return
	var t:=Time.get_ticks_usec()
	if force or pied.distance_squared_to(dernier_pied)>PAS_PIED*PAS_PIED: _sol(pied)
	if force or oeil.distance_squared_to(dernier_oeil)>PAS_VUE*PAS_VUE:
		_cibler(oeil,force)
	if not chargements.is_empty(): _reception(force)
	var attente:=[]
	while not demande.is_empty() and not erreurs:
		var entree: Vector3=demande.pop_back()
		if not _monter(int(entree.y),int(entree.z)):
			attente.append(entree)
		if not force and Time.get_ticks_usec()-t>=BUDGET_US: break
	while not attente.is_empty(): demande.append(attente.pop_back())
	set_process(not moulins.is_empty() and options.vent>0.)
	cout_us=Time.get_ticks_usec()-t
	if not force: pic_us=maxi(pic_us,cout_us)

func bilan() -> Dictionary:
	var jets:=0
	for bassin: Node3D in fontaines:
		if bassin.get_child_count()==3 and bassin.gouttes!=null: jets+=8
	return {"plateau":1, "secteurs":secteurs.size(), "actifs":visibles.size(), "poses":quantite,
		"proches":actifs[0], "quartier":actifs[1], "lointains":actifs[2],
		"lectures":lectures, "restitutions":restitutions, "banques":palettes.size(),
		"en_attente":demande.size(), "en_lecture":chargements.size(),
		"entrees":charges, "sorties":retraits, "relais":relais,
		"appuis":contacts.size(), "volumes":volumes, "entrees_sol":entrees_sol,
		"sorties_sol":sorties_sol, "moulins":moulins.size(), "jets":jets,
		"cout_us":cout_us, "pic_us":pic_us, "erreurs":erreurs}
