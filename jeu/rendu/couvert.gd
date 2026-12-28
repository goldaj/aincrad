extends Node3D

const Portees = preload("res://rendu/portees.gd")
## Ce nœud ne gère que les plantations de l'aire active du plateau.
## Le relief de marche et les collisions du visiteur restent indépendants
## de la position de la caméra en vol libre.

const Atelier=preload("res://rendu/atelier.gd")
const Lecture=preload("res://rendu/secteurs.gd")
const ESSENCES=["Chene","Hetre","Pommier","Erable","Charme","Taillis"]
const HERBAGES=["Herbe","BotaFleurDesChampsLoin","Ble","Culture"]
enum {ECORCE,BOIS,LOIN,ROCHES,TALUS,HERBES,EPIS,POTAGER}
const MAILLES=[40,40,80,32,32,32,32,8]
const MARGES=[32.,64.,88.,32.,32.,32.,40.,38.]
const SORTIES=[42.,56.,96.,38.,32.,32.,48.,48.]
const PAS=[10.,16.,31.,10.,10.,10.,12.,8.]
const TAILLE_LOT=24
const LECTURE_MAX=393216
const ANTICIPATION=94.

class Carre:
	var groupes: Array[MultiMeshInstance3D]=[]
	var arbres: Array=[]
	var instances:=0
	var octets:=0

var monde: Node3D
var chemin: String
var adresses: Dictionary={}
var actifs: Dictionary={}
var demandes: Dictionary={}
var prets: Array=[]
var retraits: Array[Vector3i]=[]
var en_cours: Dictionary={}
var tache: int=-1
var paquet: Lecture
var depart:=Vector3.INF
var mouvement:=Vector3.ZERO
var origines: Array[Vector3]=[]
var niveaux: Array[float]=[]
var portees: Array[float]=[]
var options: Dictionary
var plein_detail:=.0
var etage: int
var cout_us:=0
var pic_us:=0
var dernier_io_us:=0
var pic_io_us:=0
var depassements:=0
var lots:=0
var instances:=0
var octets:=0
var maximum_octets:=0
var maximum_lots:=0
var octets_lus:=0
var lectures:=0
var entrees:=0
var sorties:=0
var recus_tard:=0
var erreurs:=0
var budget_us:=1200
var age_us:=0
var attente_max_us:=0
var actif_par_bande:=PackedInt32Array()
var voisins: Array[Dictionary]=[]
var limites: Array[Vector4i]=[]
var retour: Dictionary={}
var prioritaires:=0
var rattrapages:=0
var pic_rattrapage_us:=0
var avance:=.0
var initie:=false
var solides:=PackedFloat32Array()
var souches: Array[StaticBody3D]=[]
var index_sol: Array=[]
var cylindres:=0

func ouvrir(village: Node3D, source: Dictionary) -> bool:
	name="Couvert"
	monde=village
	etage=int(source.etage)
	chemin="res://monde/"+source.fichier
	var flux:=FileAccess.open(chemin,FileAccess.READ)
	if flux==null or flux.get_length()<32: return _erreur("Fichier indisponible")
	if flux.get_buffer(4).get_string_from_ascii()!="HC01" or flux.get_32()!=etage:
		return _erreur("Plateau incompatible")
	if source.mailles.size()!=MAILLES.size(): return _erreur("Bandes manquantes")
	for i in MAILLES.size():
		if MAILLES[i]!=int(source.mailles[i]): return _erreur("Pas de grille incompatible")
	var n:=flux.get_32()
	var obstacles:=flux.get_32()
	var stats: Dictionary=monde.statistiques
	stats["troncs"]=flux.get_32()
	stats["arbres"]=flux.get_32()
	stats["talus"]=flux.get_32()
	stats["touffes"]=flux.get_32()
	stats["replants"]=monde.donnees.replants
	stats["secteurs"]=n
	stats["taille_couvert"]=flux.get_length()
	var adresse:=32+n*24+obstacles*20
	if n!=int(source.secteurs) or adresse>flux.get_length(): return _erreur("Table invalide")
	for i in MAILLES.size():
		voisins.append({})
		limites.append(Vector4i(2147483647,2147483647,-2147483647,-2147483647))
	var index:=flux.get_buffer(n*24).to_int32_array()
	if index.size()!=n*6: return _erreur("Table incomplète")
	for i in range(0,index.size(),6):
		var cle:=Vector3i(index[i+1],index[i],index[i+2])
		var bloc:=Vector3i(index[i+3],index[i+4],index[i+5])
		if cle.y<0 or cle.y>=MAILLES.size() or adresses.has(cle): return _erreur("Clé de secteur invalide")
		if bloc.x!=adresse or bloc.y<1 or bloc.z<bloc.y or bloc.z>LECTURE_MAX: return _erreur("Bloc invalide")
		var r:=limites[cle.y]
		limites[cle.y]=Vector4i(mini(cle.x,r.x),mini(cle.z,r.y),maxi(cle.x,r.z),maxi(cle.z,r.w))
		adresses[cle]=bloc
		adresse+=bloc.y
	if adresse!=flux.get_length(): return _erreur("Longueur inattendue")
	# Conserver les cotes des obstacles, libérer leurs corps hors du village.
	solides=flux.get_buffer(obstacles*20).to_float32_array()
	flux.close()
	if solides.size()!=obstacles*5: return _erreur("Collisions incomplètes")
	var mailles: Dictionary={}
	for i in range(0,solides.size(),5):
		var cle:=Vector2i(floori(solides[i]/40.),floori(solides[i+2]/40.))
		if not mailles.has(cle): mailles[cle]=PackedInt32Array()
		mailles[cle].append(i)
	for cle in mailles: index_sol.append([cle,mailles[cle]])
	installer_solides(0)
	actif_par_bande.resize(MAILLES.size())
	origines.resize(MAILLES.size())
	origines.fill(Vector3.INF)
	return true

func installer_solides(fin_us: int) -> bool:
	while souches.size()<index_sol.size():
		var lot: Array=index_sol[souches.size()]
		var cle: Vector2i=lot[0]
		var corps: StaticBody3D=monde._obstacle("Bosquet_%d_%d"%[cle.x,cle.y])
		for i: int in lot[1]:
			var p:=Vector3(solides[i],solides[i+1],solides[i+2])
			monde._cylindre(corps,p,solides[i+3],solides[i+4])
		monde.add_child(corps)
		souches.append(corps)
		cylindres+=lot[1].size()
		if fin_us and Time.get_ticks_usec()>=fin_us: return false
	return true

func retirer_solides(fin_us: int) -> bool:
	while not souches.is_empty():
		var corps: StaticBody3D=souches.pop_back()
		corps.free()
		cylindres-=index_sol[souches.size()][1].size()
		if fin_us and Time.get_ticks_usec()>=fin_us: return false
	return true

func plan(centre: Vector2, etendue: Vector2) -> PackedVector3Array:
	# La carte peut être ouverte en vol, loin de ces arbres. Relire uniquement
	# les silhouettes inscrites dans le rectangle du plan, sans créer de nœud.
	var arbres:=PackedVector3Array()
	var demande:=Lecture.new()
	demande.chemin=chemin
	var pas: float=MAILLES[LOIN]
	for x in range(floori((centre.x-etendue.x)/pas),floori((centre.x+etendue.x)/pas)+1):
		for z in range(floori((centre.y-etendue.y)/pas),floori((centre.y+etendue.y)/pas)+1):
			var cle:=Vector3i(x,LOIN,z)
			if adresses.has(cle): demande.adresses[cle]=adresses[cle]
	demande.lire()
	if not demande.erreur.is_empty():
		_erreur(demande.erreur)
		return arbres
	for bloc in demande.resultat:
		for lot in bloc[1]:
			var table: PackedFloat32Array=lot[1]
			for i in range(0,table.size(),12):
				var x:=table[i+3]
				var z:=table[i+11]
				if absf(x-centre.x)<etendue.x and absf(z-centre.y)<etendue.y:
					arbres.append(Vector3(x,z,Vector2(table[i],table[i+8]).length()))
	return arbres

func _erreur(texte:String) -> bool:
	erreurs+=1
	push_error("Chargement de la végétation · "+texte)
	return false

func regler(o: Dictionary) -> void:
	var q:=int(o.vegetation)
	var horizon:=float(o.horizon)
	var changement:bool=options.is_empty() or options.vegetation!=q or options.horizon!=horizon or options.ombres!=o.ombres or plein_detail!=Portees.detail(o)
	if not changement: return
	options=o.duplicate()
	plein_detail=Portees.detail(o)
	var fin:=horizon+71.
	var pres:float=[48.,54.,67.,97.,165.][q]
	var milieu:float=[135.,161.,218.,309.,476.][q]
	var bord:=horizon+29.
	if plein_detail>0.:
		# Continuer à mesurer depuis le centre commun des niveaux d’un bosquet.
		# La marge couvre les pieds et couronnes en bord de maille.
		pres+=plein_detail+31.
		milieu+=plein_detail+31.
	niveaux=[minf(pres,fin),minf(milieu,fin),fin]
	portees=[
		niveaux[0],
		niveaux[1] if fin>pres else 0.,
		fin if fin>milieu else 0.,
		minf([75.,93.,118.,152.,219.][q]+plein_detail,bord),
		minf([47.,59.,66.,87.,116.][q]+plein_detail,bord),
		minf([44.,57.,74.,95.,133.][q]+plein_detail,horizon+23.),
		minf(178.+plein_detail,horizon+23.),minf(178.+plein_detail,horizon+23.)]
	for cle: Vector3i in actifs:
		_regler_carre(cle,actifs[cle])
	for cle: Vector3i in actifs:
		if cle.y!=ECORCE and cle.y<=LOIN: _lier(cle)
	origines.fill(Vector3.INF)
	if not initie:
		var accueil:=Vector3(-14.34,4.474,15.389)
		if plein_detail>0. or horizon>1800.:
			# Les grandes portées ne doivent pas bloquer l’accueil. Préparer
			# immédiatement le point de départ, puis reprendre la file normale.
			depart=accueil
			cible=accueil
			_assurer_pied(accueil,32.)
		else:
			initialiser(accueil)
		initie=true

func _regler_carre(cle: Vector3i,carre: Carre) -> void:
	var q:=int(options.vegetation)
	var ombres:=int(options.ombres)
	var bande:=cle.y
	for m in carre.groupes:
		var espece:int=m.get_meta("espece")
		var d:float=portees[bande]
		var ombre:=false
		var debut:=0.
		var biais:=1.
		if bande<=LOIN:
			ombre=(bande==ECORCE and ombres>0) or (bande==BOIS and ombres>=3)
			# Les enfants ont une marge pour le décalage entre leurs centres
			# et celui du parent. Une silhouette distante couvre quatre cases.
			if bande<LOIN and portees[bande+1]>0.: d+=45.
		elif bande<=TALUS:
			var fougere:=espece>=7 and espece<=10
			if bande==TALUS and not fougere: d=minf(d,[39.,45.,53.,66.,91.][q]+plein_detail)
			biais=[.37,.54,.79,1.12,1.76][q]
			ombre=ombres>=2 and (bande==ROCHES or (ombres>=3 and fougere) or ombres>=4)
		else:
			var champ:=espece>=2
			var couverture: float=[.18,.36,.63,.85,1.0][q]
			if champ: couverture=.776 if q==0 else .914 if q==1 else 1.
			m.multimesh.visible_instance_count=ceili(m.multimesh.instance_count*couverture)
			if espece>=3:
				var details: float=[8.,12.,16.,31.,54.][q]+plein_detail
				if espece==3: debut=details
				else: d=details
			ombre=(champ and ombres>=3) or (espece==4 and ombres>=2)
		m.visible=portees[bande]>0. and debut<d
		m.visibility_range_begin=debut
		m.visibility_range_end=Portees.fin_visible(maxf(1.,d))
		m.lod_bias=biais
		m.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_ON if ombre else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF

func _groupe(cle: Vector3i, carre: Carre, modele: String, tampon: PackedFloat32Array, espece: int) -> MultiMeshInstance3D:
	var mm:=MultiMesh.new()
	mm.transform_format=MultiMesh.TRANSFORM_3D
	mm.mesh=monde.modeles[modele]
	mm.instance_count=floori(tampon.size()/12.)
	mm.buffer=tampon
	var noeud:=MultiMeshInstance3D.new()
	noeud.multimesh=mm
	noeud.set_meta("espece",espece)
	noeud.name="%s_%d_%d"%[modele,cle.x,cle.z]
	noeud.extra_cull_margin=.79 if cle.y<=LOIN else .31
	noeud.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
	carre.groupes.append(noeud)
	carre.instances+=mm.instance_count
	carre.octets+=tampon.size()*4
	add_child(noeud)
	return noeud

func _poser(cle: Vector3i, contenu: Array) -> void:
	var carre:=Carre.new()
	var massifs: Array=[]
	var bande:=cle.y
	for info in contenu:
		var type: int=info[0]
		var table: PackedFloat32Array=info[1]
		if bande==ECORCE:
			var nom: String=ESSENCES[type]
			_groupe(cle,carre,nom,table,type)
			for i in range(0,table.size(),12):
				carre.arbres.append(monde.frondaison.planter(nom,Atelier.pose(table,i)))
		elif bande<=LOIN:
			_groupe(cle,carre,"Bois" if bande==BOIS else "Loin",table,0)
		elif bande<=TALUS:
			if type==0 or (type>=7 and type<=41):
				var famille:=0 if type==0 else 2 if type<=10 else 3 if type<=16 else 4 if type<=22 else 5 if type<=30 else 6
				massifs.append([famille,table])
			var inclinaison: Basis=monde.herbier.inclinaisons[type]
			if not inclinaison.is_equal_approx(Basis.IDENTITY):
				# Les tableaux compacts se partagent par référence.
				if type>=7: table=table.duplicate()
				# L'inclinaison initiale appartient au seul modèle glTF.
				# Les massifs de proximité gardent leur propre verticale.
				for i in range(0,table.size(),12):
					var base:=Atelier.pose(table,i).basis*inclinaison
					for axe in 3:
						table[i+axe]=base[axe].x
						table[i+4+axe]=base[axe].y
						table[i+8+axe]=base[axe].z
			_groupe(cle,carre,monde.herbier.noms[type],table,type)
		else:
			var champ:=_groupe(cle,carre,HERBAGES[type],table,type)
			if type==1: massifs.append([1,table])
			if type==3:
				var rosette:=_groupe(cle,carre,"Rosette",table,4)
				var bornes:=champ.multimesh.get_aabb().merge(rosette.multimesh.get_aabb())
				champ.custom_aabb=bornes
				rosette.custom_aabb=bornes
	if not massifs.is_empty():
		monde.frondaison.semer(cle,massifs)
	actifs[cle]=carre
	voisins[bande][cle]=true
	_regler_carre(cle,carre)
	if bande<=LOIN:
		if bande>ECORCE: _lier(cle)
		if bande<LOIN: _lier(_parent(cle))
	_invalider(cle)
	entrees+=1
	actif_par_bande[bande]+=1
	lots+=carre.groupes.size()
	instances+=carre.instances
	octets+=carre.octets
	maximum_octets=maxi(maximum_octets,octets)
	maximum_lots=maxi(maximum_lots,lots)

func _parent(cle: Vector3i) -> Vector3i:
	if cle.y==ECORCE: return Vector3i(cle.x,BOIS,cle.z)
	return Vector3i(floori(cle.x*.5),LOIN,floori(cle.z*.5))

func _lier(cle: Vector3i) -> void:
	var charge:bool=actifs.has(cle)
	var parent: MultiMeshInstance3D=actifs[cle].groupes[0] if charge else null
	var diviseur:=2 if cle.y==LOIN else 1
	var complet:=true
	for i in diviseur:
		for j in diviseur:
			var enfant:=Vector3i(cle.x*diviseur+i,cle.y-1,cle.z*diviseur+j)
			if not actifs.has(enfant):
				if adresses.has(enfant): complet=false
				continue
			for m in actifs[enfant].groupes:
				m.visibility_parent=m.get_path_to(parent) if charge and parent.visible else NodePath()
	# Ne jamais masquer la silhouette avant l'arrivée des rameaux plus proches.
	if charge:
		parent.visibility_range_begin=niveaux[cle.y-1] if complet and parent.visible else .0

func _invalider(cle: Vector3i) -> void:
	if cle.y in [BOIS,LOIN,EPIS,POTAGER]: return
	var pas: float=MAILLES[cle.y]
	var distance:=Vector2((cle.x+.5)*pas-depart.x,(cle.z+.5)*pas-depart.z)
	if distance.length_squared()<90.*90.: monde.frondaison.lieu=Vector3.INF

func _effacer(cle: Vector3i) -> void:
	var carre: Carre=actifs[cle]
	actifs.erase(cle)
	voisins[cle.y].erase(cle)
	if cle.y==ECORCE: monde.frondaison.arracher(carre.arbres)
	if cle.y<=LOIN:
		if cle.y>ECORCE: _lier(cle)
		if cle.y<LOIN: _lier(_parent(cle))
	if cle.y in [HERBES,TALUS,ROCHES]: monde.frondaison.retirer(cle)
	for m in carre.groupes:
		remove_child(m)
		m.queue_free()
	_invalider(cle)
	sorties+=1
	actif_par_bande[cle.y]-=1
	lots-=carre.groupes.size()
	instances-=carre.instances
	octets-=carre.octets

var ordre: Array[Vector3i]=[]
var a_retirer:Dictionary={}
var cycle:=0
var recadrer:=false
var cible:=Vector3.ZERO
var rappels:=0

func garder(pied:Vector3=Vector3.INF) -> void:
	# La balade à la première personne s'arrête pendant le vol. Conserver un
	# petit cercle déjà prêt autour du marcheur pour le retour par F.
	retour.clear()
	if pied.is_finite():
		for cle:Vector3i in actifs:
			var pas:float=MAILLES[cle.y]
			var d:=Vector2((cle.x+.5)*pas-pied.x,(cle.z+.5)*pas-pied.z)
			if d.length_squared()<pow(36.+pas*.7072,2.): retour[cle]=true
	else:
		origines.fill(Vector3.INF)

func _present(cle: Vector3i, marge: bool) -> bool:
	var b:=cle.y
	if portees[b]<=.0: return false
	if marge and retour.has(cle): return true
	var pas: float=MAILLES[b]
	var r: float=portees[b]+MARGES[b]+avance+(SORTIES[b] if marge else 0.)
	var dx:float=(cle.x+.5)*pas-cible.x
	var dz:float=(cle.z+.5)*pas-cible.z
	# La cime et le relief peuvent dépasser notablement le pied de l'arbre.
	var dy:=maxf(.0,absf(cible.y)-211.)
	return dx*dx+dy*dy+dz*dz<=r*r

func _bande(b: int) -> void:
	origines[b]=cible
	for cle: Vector3i in voisins[b]:
		if a_retirer.has(cle): continue
		if not _present(cle,true):
			a_retirer[cle]=true
			retraits.append(cle)
	if portees[b]<=.0: return
	var pas: float=MAILLES[b]
	var r: float=portees[b]+MARGES[b]+avance
	var dy:=maxf(.0,absf(cible.y)-211.)
	var r2:=r*r-dy*dy
	if r2<=0: return
	var rayon:=sqrt(r2)
	var debut:=Time.get_ticks_usec()
	var domaine:=limites[b]
	for x in range(maxi(domaine.x,floori((cible.x-rayon)/pas)),mini(domaine.z,floori((cible.x+rayon)/pas))+1):
		var dx:float=(x+.5)*pas-cible.x
		var reste:=r2-dx*dx
		if reste<=0: continue
		var bord:=sqrt(reste)
		for z in range(maxi(domaine.y,ceili((cible.z-bord)/pas-.5)),mini(domaine.w,floori((cible.z+bord)/pas-.5))+1):
			var cle:=Vector3i(x,b,z)
			if not adresses.has(cle) or actifs.has(cle) or en_cours.has(cle) or demandes.has(cle): continue
			demandes[cle]=debut
			recadrer=true

func _priorites() -> void:
	ordre.clear()
	var files: Array=[]
	files.resize(112)
	var caduques: Array=[]
	for cle: Vector3i in demandes:
		if not _present(cle,false) or actifs.has(cle):
			caduques.append(cle)
			continue
		var pas: float=MAILLES[cle.y]
		var ecart:=Vector2((cle.x+.5)*pas-cible.x,(cle.z+.5)*pas-cible.z)
		# La priorité se mesure jusqu'au bord utile de la maille.
		var rang:=clampi(floori((ecart.length()-.625*pas)*.05),0,files.size()-1)
		if files[rang]==null: files[rang]=[]
		files[rang].append(cle)
	for cle in caduques: demandes.erase(cle)
	for i in range(files.size()-1,-1,-1):
		if files[i]!=null: ordre.append_array(files[i])
	recadrer=false

func _choisir() -> Lecture:
	var demande:=Lecture.new()
	demande.chemin=chemin
	var total:=0
	while not ordre.is_empty() and demande.adresses.size()<TAILLE_LOT:
		var cle: Vector3i=ordre.pop_back()
		var adresse: Vector3i=adresses[cle]
		if not demande.adresses.is_empty() and total+adresse.z>LECTURE_MAX:
			ordre.append(cle)
			break
		total+=adresse.z
		demande.adresses[cle]=adresse
		en_cours[cle]=demandes[cle]
		demandes.erase(cle)
	return demande

func _reponse(demande: Lecture) -> void:
	dernier_io_us=demande.delai_us
	pic_io_us=maxi(pic_io_us,dernier_io_us)
	lectures+=1
	octets_lus+=demande.octets
	if not demande.erreur.is_empty():
		for cle in demande.adresses: en_cours.erase(cle)
		_erreur(demande.erreur)
		return
	prets.append_array(demande.resultat)

func _recevoir() -> void:
	if tache<0: return
	var code:=WorkerThreadPool.wait_for_task_completion(tache)
	tache=-1
	if code!=OK: _erreur(error_string(code))
	else: _reponse(paquet)
	paquet=null

func _installer(i:=0) -> void:
	var bloc: Array=prets.pop_at(i)
	var cle: Vector3i=bloc[0]
	var attente: int=Time.get_ticks_usec()-int(en_cours[cle])
	en_cours.erase(cle)
	if actifs.has(cle) or not _present(cle,true):
		recus_tard+=1
		return
	_poser(cle,bloc[1])
	age_us=attente
	attente_max_us=maxi(attente,attente_max_us)

func _liberer() -> void:
	var cle: Vector3i=retraits.pop_back()
	a_retirer.erase(cle)
	if actifs.has(cle) and not _present(cle,true):
		_effacer(cle)

func initialiser(oeil: Vector3) -> void:
	# Démarrage avant la première image, ou mise en place d'un banc de mesure.
	# Pendant la partie, y compris au retour d'un vol, seule suivre() est appelée.
	oeil=Portees.regard_des_secteurs(oeil,monde.plateau.CENTRE,options.horizon)
	depart=oeil
	cible=oeil
	mouvement=Vector3.ZERO
	avance=0.
	_recevoir()
	while not prets.is_empty(): _installer()
	for b in MAILLES.size(): _bande(b)
	while not retraits.is_empty(): _liberer()
	_priorites()
	while not ordre.is_empty():
		var demande:=_choisir()
		demande.lire()
		_reponse(demande)
		while not prets.is_empty(): _installer()
	monde.frondaison.lieu=Vector3.INF

func _assurer_pied(p: Vector3, rayon: float) -> void:
	# À l'arrivée après un saut, ou en franchissant une limite si le lecteur
	# a pris du retard. Les données déjà décompressées passent en premier.
	var proche: Lecture
	var debut:=Time.get_ticks_usec()
	for b in MAILLES.size():
		if portees[b]<=.0: continue
		var taille:float=MAILLES[b]
		for x in range(floori((p.x-rayon)/taille),floori((p.x+rayon)/taille)+1):
			for z in range(floori((p.z-rayon)/taille),floori((p.z+rayon)/taille)+1):
				var cle:=Vector3i(x,b,z)
				if not adresses.has(cle) or actifs.has(cle) or not _present(cle,false): continue
				if en_cours.has(cle):
					for i in prets.size():
						if prets[i][0]==cle:
							_installer(i)
							break
					if actifs.has(cle): continue
				if proche==null:
					proche=Lecture.new()
					proche.chemin=chemin
				proche.adresses[cle]=adresses[cle]
				if demandes.erase(cle): recadrer=true
	if proche==null: return
	proche.lire()
	if not proche.erreur.is_empty():
		_erreur(proche.erreur)
		return
	lectures+=1
	octets_lus+=proche.octets
	pic_io_us=maxi(pic_io_us,proche.delai_us)
	for bloc in proche.resultat:
		_poser(bloc[0],bloc[1])
		prioritaires+=1
	if rayon==0.:
		rattrapages+=proche.adresses.size()
		pic_rattrapage_us=maxi(pic_rattrapage_us,Time.get_ticks_usec()-debut)

func suivre(oeil: Vector3,dt: float) -> void:
	if not initie: return
	oeil=Portees.regard_des_secteurs(oeil,monde.plateau.CENTRE,options.horizon)
	var t0:=Time.get_ticks_usec()
	var pas:=oeil.distance_to(depart)
	var saut:=pas>68.
	if saut:
		mouvement=Vector3.ZERO
		rappels+=1
		recadrer=true
	else:
		var vecteur:Vector3=((oeil-depart)*(.232/maxf(dt,.001))).limit_length(ANTICIPATION)
		mouvement=mouvement.lerp(vecteur,minf(1.,dt*10.))
	# Toutes les mailles sont des multiples de 8 m. Aucune vérification
	# supplémentaire quand on reste dans le même carré élémentaire.
	var franchit:=floori(oeil.x/8.)!=floori(depart.x/8.) or floori(oeil.z/8.)!=floori(depart.z/8.)
	depart=oeil
	cible=oeil+mouvement*.5
	avance=mouvement.length()*.5
	if tache>=0 and WorkerThreadPool.is_task_completed(tache): _recevoir()
	if saut:
		_assurer_pied(oeil,3.)
		origines.fill(Vector3.INF)
	elif franchit and absf(oeil.y)<211.:
		_assurer_pied(oeil,0.)
	# Quand le vol accélère, les petites mailles doivent être revisitées
	# avant que le bord de leur zone de garde ne passe derrière la caméra.
	var reste:=4 if pas>12. else 2 if pas>4. else 1
	var debut:=cycle
	for i in MAILLES.size():
		var b: int=(debut+i)%MAILLES.size()
		if origines[b].distance_squared_to(cible)<PAS[b]*PAS[b]: continue
		_bande(b)
		cycle=(b+1)%MAILLES.size()
		reste-=1
		if reste<=0:break
	if tache<0 and prets.size()<TAILLE_LOT:
		if recadrer: _priorites()
		if not ordre.is_empty():
			paquet=_choisir()
			tache=WorkerThreadPool.add_task(paquet.lire,false,"Plantations du plateau %d"%etage)
	# Pendant un vol, les restitutions ont toujours leur part du budget. On
	# revalide chaque bloc pour supporter les demi-tours et les retours rapides.
	var accord:=budget_us
	if pas>4. and not saut: accord+=mini(1200,roundi(pas*89.))
	# Les blocs devenus caducs sont écartés avant de toucher à la scène.
	if not prets.is_empty(): _installer()
	if not retraits.is_empty(): _liberer()
	while (not prets.is_empty() or not retraits.is_empty()) and Time.get_ticks_usec()-t0<accord:
		if not prets.is_empty(): _installer()
		if not retraits.is_empty(): _liberer()
	cout_us=Time.get_ticks_usec()-t0
	pic_us=maxi(pic_us,cout_us)
	if cout_us>accord: depassements+=1

func attente() -> int:
	return demandes.size()+en_cours.size()+retraits.size()

func bilan() -> Dictionary:
	return {
		"hameau":monde.hameau.bilan(),
		"etage":etage,"disponibles":adresses.size(),"actifs":actifs.size(),"par_bande":Array(actif_par_bande),
		"portees":Portees.bilan(options),"limites_m":portees.duplicate(),
		"lots":lots,"instances":instances,"tampons_octets":octets,"maximum_octets":maximum_octets,
		"maximum_lots":maximum_lots,"lectures":lectures,"octets_lus":octets_lus,"entrees":entrees,
		"sorties":sorties,"attente":attente(),"perimes":recus_tard,"erreurs":erreurs,"sauts":rappels,"retour":retour.size(),"prioritaires":prioritaires,
		"rattrapages":rattrapages,"pic_rattrapage_us":pic_rattrapage_us,
		"delai_us":age_us,"delai_max_us":attente_max_us,"lecture_us":dernier_io_us,"lecture_max_us":pic_io_us,
		"cout_us":cout_us,"pic_us":pic_us,"budget_us":budget_us,"depassements":depassements}

func _exit_tree() -> void:
	if tache>=0: _recevoir()
