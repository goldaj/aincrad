extends Node3D

const Portees = preload("res://rendu/portees.gd")
## Repères du dernier rameau de chaque essence, partagés par tous ses arbres.
## Seuls les brins à portée du regard sont dépliés. L'œil gauche et l'œil droit
## voient le même ensemble, indexé par la position de la tête.

const CASE = 16.0
const PIED = 32.
const Atelier = preload("res://rendu/atelier.gd")
const PLEIN = [2.41,3.04,4.69,6.37,8.17]
const BAS = [3.,4.7,6.85,9.,12.7]
const HERBES = ["Fourre","FleurDesChamps","Fougere","Pervenche","Ortie","Gazania","Oxalis"]
const RAYON = [6.8,8.35,10.7,14.4,19.5]
const SEUIL = .478
# Le rayon de chaque maillage de rameau est contrôlé à l’export
# par outils/horunka/ramures.py, sur le modèle proche et le lointain.
const RAYON_BRIN := 1.51
const VENT_FIN := .282
const VENT_LOIN := .433
const PAS_VUE := .176
const ROTATION_VUE := .99995
const CIEL = 1.714
# Tous les rameaux du village passent sous ce plan, ceux des îlots
# au-dessus. Le passage de l’œil en vol ne change jamais leur portée.
const ENTREE_BALCONS := 48.
var materiau:=ShaderMaterial.new()
var dessins: Dictionary={}
var touffes: Dictionary={}
var pres: Array[MultiMeshInstance3D]=[]
var seconde:=ShaderMaterial.new()
var plantes:=ShaderMaterial.new()
var lointain:=ShaderMaterial.new()
var semis:=0
var cellules: Dictionary={}
var lots: Dictionary={}
var groupes: Array[MultiMeshInstance3D]=[]
var quantites: Array[int]=[]
var lieu:=Vector3.INF
var profil:=-1
var nombre:=0
var dernier_cout_us:=0
var hors_champ:=0
var lieu_sol:=Vector3.INF
var derniere_rotation:=Quaternion.IDENTITY
var derniere_taille:=Vector2.ZERO
var dernier_angle:=-1.
var plein_detail:=.0
var houppiers: Dictionary={}
var parterres: Dictionary={}
var arbres_place: Array=[]

class Ramure:
	var lot: int
	var complet: MultiMesh
	var centre: Vector3
	var demie: Vector3
	var reperes: Array[Transform3D]=[]
	var rayons:=PackedFloat32Array()
	var teintes: PackedColorArray
	var accords: PackedColorArray

class Arbre:
	var pied: Transform3D
	var centre: Vector3
	var ecart: float
	var echelle: float
	var majorant: float
	var rameaux: Ramure

# La plus grande somme de ligne de |BᵀB| borne le carré de la
# dilatation dans toute direction. Valable aussi après un cisaillement.
func _majorant(b:Basis) -> float:
	var gram:=b.transposed()*b
	var u:=gram.x.abs()
	var v:=gram.y.abs()
	var w:=gram.z.abs()
	return sqrt(maxf(maxf(u.x+u.y+u.z,v.x+v.y+v.z),w.x+w.y+w.z))

func assembler(modeles: Dictionary, atelier: Node3D, panorama: Node3D) -> void:
	name="Frondaisons"
	materiau.shader=preload("res://rendu/couronne.gdshader")
	plantes.shader=preload("res://rendu/botanique.gdshader")
	lointain.shader=preload("res://rendu/rameau.gdshader")
	seconde.shader=preload("res://rendu/couronne_loin.gdshader")
	for m in [plantes,lointain]:
		m.set_shader_parameter("pleine_terre",true)
		m.set_shader_parameter("bruit",panorama.bruit)
	materiau.set_shader_parameter("bruit",panorama.bruit)
	for cle in HERBES:
		var noeud:=MultiMeshInstance3D.new()
		var mm:=MultiMesh.new()
		mm.transform_format=MultiMesh.TRANSFORM_3D
		mm.mesh=modeles["Bota"+cle]
		mm.instance_count=96
		mm.visible_instance_count=0
		noeud.name="Sol"+cle
		noeud.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
		noeud.extra_cull_margin=.219
		noeud.multimesh=mm
		noeud.material_override=plantes
		noeud.visible=false
		add_child(noeud)
		pres.append(noeud)
	for cle in ["BotaFourreLoin","BotaFleurDesChampsLoin"]:
		for k in modeles[cle].get_surface_count():
			modeles[cle].surface_set_material(k,lointain)
	for essence in atelier.ramures:
		var germe: Array=atelier.ramures[essence]
		var serie: PackedFloat32Array=germe[1]
		var nom: String=germe[0]
		if not lots.has(nom):
			lots[nom]=groupes.size()
			for cle in [nom,nom+"Loin"]:
				var groupe:=MultiMeshInstance3D.new()
				var mm:=MultiMesh.new()
				mm.transform_format=MultiMesh.TRANSFORM_3D
				mm.use_colors=true
				mm.use_custom_data=true
				mm.mesh=modeles[cle]
				mm.instance_count=128
				mm.visible_instance_count=0
				groupe.name=cle
				groupe.multimesh=mm
				groupe.material_override=materiau if cle==nom else seconde
				# Les couronnes légères portent déjà l'ombre sur le sol et les troncs.
				groupe.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
				groupe.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
				groupe.extra_cull_margin=VENT_LOIN
				# L'enveloppe des branches retenues peut s'éloigner lorsque
				# la caméra tourne. Conserver alors le détail des feuilles
				# proches de la silhouette, notamment le hêtre des Brumes.
				groupe.lod_bias=1.125
				groupe.visible=false
				add_child(groupe)
				groupes.append(groupe)
				quantites.append(0)
		var branche=Ramure.new()
		branche.lot=lots[nom]
		# Les grandes portées partagent les mêmes repères entre tous les arbres
		# d’une essence. Un pas du promeneur ne redéplie pas leurs rameaux.
		branche.complet=MultiMesh.new()
		branche.complet.transform_format=MultiMesh.TRANSFORM_3D
		branche.complet.use_colors=true
		branche.complet.use_custom_data=true
		branche.complet.mesh=modeles[nom]
		branche.complet.instance_count=serie.size()/20
		branche.complet.buffer=serie
		# Une borne du rameau en mètres locaux, commune aux deux versions.
		var boite:AABB=modeles[nom].get_aabb().merge(modeles[nom+"Loin"].get_aabb())
		branche.centre=boite.get_center()
		branche.demie=.5*boite.size
		for i in range(0,serie.size(),20):
			var repere:=Atelier.pose(serie,i)
			var rayon:=.0
			for c in 8:
				rayon=maxf(rayon,(repere.basis*boite.get_endpoint(c)).length())
			branche.rayons.append(minf(rayon,RAYON_BRIN*_majorant(repere.basis)))
			branche.reperes.append(repere)
			branche.teintes.append(Color(serie[i+12],serie[i+13],serie[i+14],serie[i+15]))
			branche.accords.append(Color(serie[i+16],serie[i+17],serie[i+18],serie[i+19]))
		dessins[essence]=branche
	planter_place(atelier.place)
	atelier.ramures.clear()
	for pied in panorama.pieds:
		planter(pied[0],pied[1])
	panorama.pieds.clear()

func planter_place(place: Dictionary) -> void:
	for cle in place: arbres_place.append(planter(cle,place[cle]))
	lieu=Vector3.INF

func retirer_place() -> void:
	arracher(arbres_place)
	arbres_place.clear()
	lieu=Vector3.INF

func planter(essence: String, racine: Transform3D) -> Arbre:
	var p:=racine.origin
	var cellule:=Vector2i(floori(p.x/CASE),floori(p.z/CASE))
	if not cellules.has(cellule):
		cellules[cellule]=[]
	var arbre=Arbre.new()
	arbre.centre=p+racine.basis.y*1.713
	arbre.pied=racine
	var taille:=racine.basis.get_scale().abs()
	arbre.echelle=taille[taille.max_axis_index()]
	arbre.majorant=_majorant(racine.basis)
	arbre.ecart=2.156*arbre.echelle
	arbre.rameaux=dessins[essence]
	cellules[cellule].append(arbre)
	if plein_detail>0.: _couronne(arbre)
	return arbre

func arracher(arbres: Array) -> void:
	for arbre: Arbre in arbres:
		if houppiers.has(arbre):
			nombre-=arbre.rameaux.complet.instance_count
			houppiers[arbre].queue_free()
			houppiers.erase(arbre)
		var p:=arbre.pied.origin
		var cle:=Vector2i(floori(p.x/CASE),floori(p.z/CASE))
		var lot: Array=cellules[cle]
		lot.erase(arbre)
		if lot.is_empty(): cellules.erase(cle)

func regler(o: Dictionary,feuilles: ShaderMaterial,balcons: ShaderMaterial) -> void:
	profil=o.vegetation
	var avant:=plein_detail
	plein_detail=Portees.detail(o)
	for m in [materiau,seconde,plantes,lointain]:
		m.set_shader_parameter("plein_detail",Portees.portee_shader(plein_detail))
		m.set_shader_parameter("limite",float(o.horizon))
		m.set_shader_parameter("soir",o.soir)
		m.set_shader_parameter("vent",o.vent)
	plantes.set_shader_parameter("joint",BAS[profil]+Portees.portee_shader(plein_detail))
	lointain.set_shader_parameter("joint",-BAS[profil]-Portees.portee_shader(plein_detail))
	for i in pres.size():
		pres[i].cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_ON if (o.ombres>=3 or (i<3 and o.ombres>=2)) else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	feuilles.set_shader_parameter("portee",RAYON[profil])
	balcons.set_shader_parameter("portee",CIEL*RAYON[profil])
	var rayons:=Vector3(RAYON[profil],CIEL*RAYON[profil],ENTREE_BALCONS)
	for mat in [materiau,seconde]: mat.set_shader_parameter("rayons",rayons)
	lieu=Vector3.INF
	if plein_detail>0.:
		if avant==0.: _deployer()
		else: _portees()
	elif avant>0.:
		_replier()

# Quand le joueur étend le plein détail, confier au moteur la sélection des
# lots. Le nombre de matrices à recalculer à chaque pas serait prohibitif.
# Les plantations quittent la scène avec le carré qui les a fournies.
func _couronne(arbre: Arbre) -> void:
	var tige:=MultiMeshInstance3D.new()
	tige.multimesh=arbre.rameaux.complet
	tige.transform=arbre.pied
	tige.material_override=materiau
	tige.extra_cull_margin=VENT_FIN
	tige.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	tige.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
	tige.visibility_range_end=Portees.fin_visible(plein_detail+CIEL*RAYON[profil]+arbre.ecart+3.)
	add_child(tige)
	houppiers[arbre]=tige
	nombre+=tige.multimesh.instance_count

func _massif(cle: Vector3i, lots_sol: Array) -> void:
	var plantes_du_lot: Array[MultiMeshInstance3D]=[]
	for lot in lots_sol:
		var masse:=MultiMeshInstance3D.new()
		var mm:=MultiMesh.new()
		mm.transform_format=MultiMesh.TRANSFORM_3D
		mm.mesh=pres[lot[0]].multimesh.mesh
		mm.instance_count=lot[1].size()/12
		mm.buffer=lot[1]
		masse.multimesh=mm
		masse.material_override=plantes
		masse.cast_shadow=pres[lot[0]].cast_shadow
		masse.set_meta("famille",lot[0])
		masse.extra_cull_margin=.219
		masse.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
		masse.visibility_range_end=Portees.fin_visible(plein_detail+BAS[profil]+28.)
		semis+=mm.instance_count
		plantes_du_lot.append(masse)
		add_child(masse)
	parterres[cle]=plantes_du_lot

func _portees() -> void:
	for arbre: Arbre in houppiers:
		houppiers[arbre].visibility_range_end=Portees.fin_visible(plein_detail+CIEL*RAYON[profil]+arbre.ecart+3.)
	for lot in parterres.values():
		for masse: MultiMeshInstance3D in lot:
			masse.visibility_range_end=Portees.fin_visible(plein_detail+BAS[profil]+28.)
			masse.cast_shadow=pres[masse.get_meta("famille")].cast_shadow

func _deployer() -> void:
	nombre=0
	semis=0
	hors_champ=0
	for groupe in groupes+pres: groupe.visible=false
	for cellule in cellules.values():
		for arbre in cellule: _couronne(arbre)
	for cle: Vector2i in touffes:
		for bande in touffes[cle]:
			_massif(Vector3i(cle.x,bande,cle.y),touffes[cle][bande])

func _replier() -> void:
	for tige in houppiers.values(): tige.queue_free()
	for lot in parterres.values():
		for masse in lot: masse.queue_free()
	houppiers.clear()
	parterres.clear()
	nombre=0
	semis=0

func _process(_dt:float) -> void:
	var cam:=get_viewport().get_camera_3d()
	if cam and profil>=0:
		ajuster(cam.global_position,null if get_viewport().use_xr else cam)

func _exclu(tr:Transform3D, r:Ramure, plans:Array[Plane], marge:float, borne:float) -> bool:
	# La projection de la boîte orientée évite le pire axe de l'échelle
	# non uniforme sur les côtés de la fenêtre. La pointe des feuilles
	# rentre vers le pied au loin. Les deux doivent sortir du même plan.
	for i in 6:
		if i==1: continue
		var plan:=plans[i]
		var ecart:=plan.distance_to(tr.origin)-marge
		if ecart<=0.: continue
		if ecart>borne: return true
		var direction:=tr.basis.transposed()*plan.normal
		if ecart*ecart>RAYON_BRIN*RAYON_BRIN*direction.length_squared(): return true
		if ecart+r.centre.dot(direction)>r.demie.dot(direction.abs()): return true
	return false

func ajuster(oeil: Vector3, cam: Camera3D=null) -> void:
	# La tête VR conserve son entourage intégral, commun aux deux yeux.
	var rotation_vue:Quaternion=cam.global_basis.get_rotation_quaternion() if cam else Quaternion.IDENTITY
	var angle:float=cam.fov if cam else -1.
	var taille:Vector2=get_viewport().get_visible_rect().size
	var pas:=PAS_VUE if cam else SEUIL
	var translation:=lieu.distance_squared_to(oeil)>=pas*pas
	if not translation and taille==derniere_taille and angle==dernier_angle:
		if not cam or absf(rotation_vue.dot(derniere_rotation))>ROTATION_VUE: return
	var t0:=Time.get_ticks_usec()
	var plans:Array[Plane]=[]
	if cam:
		plans=cam.get_frustum()
		var dedans:=oeil-cam.global_basis.z
		for i in plans.size():
			if plans[i].is_point_over(dedans): plans[i]=-plans[i]
	derniere_rotation=rotation_vue
	derniere_taille=taille
	dernier_angle=angle
	hors_champ=0
	if plein_detail>0.:
		lieu=oeil
		dernier_cout_us=Time.get_ticks_usec()-t0
		return
	var deplacer_sol:=not lieu.is_finite() or lieu_sol.distance_squared_to(oeil)>=SEUIL*SEUIL
	lieu=oeil
	var centre:=Vector2i(floori(oeil.x/CASE),floori(oeil.z/CASE))
	# Le fond du dernier carré dépasse de 31 m la portée au sol.
	# Cela inclut la majoration des balcons et les rameaux excentrés.
	var secteurs:=ceili((RAYON[profil]+31.)/CASE)
	var groupes_visibles: Array=[]
	for i in groupes.size(): groupes_visibles.append([])
	for dx in range(-secteurs,secteurs+1):
		for dz in range(-secteurs,secteurs+1):
			var cle:=centre+Vector2i(dx,dz)
			if not cellules.has(cle): continue
			for arbre: Arbre in cellules[cle]:
				var haut:=arbre.pied.origin.y>ENTREE_BALCONS
				var rayon:float=RAYON[profil]*(CIEL if haut else 1.)
				var bord:=rayon+arbre.ecart+1.
				if oeil.distance_squared_to(arbre.centre)>bord*bord: continue
				var ramure: Ramure=arbre.rameaux
				var proche:float=PLEIN[profil]*(1.37 if haut else 1.)
				var seuil:=maxf(proche,.319*arbre.ecart)
				var fin:=rayon+maxf(.95,.238*arbre.ecart)
				for k in ramure.reperes.size():
					var tr:Transform3D=arbre.pied*ramure.reperes[k]
					var distance2:=tr.origin.distance_squared_to(oeil)
					if distance2>fin*fin:continue
					if not plans.is_empty():
						# Encadrer la translation, le vent à 150 % et la corde
						# de rotation 2√(1−0,99995²) jusqu’au bout du rameau.
						var rayon_brin:=ramure.rayons[k]*arbre.majorant
						# Les deux mouvements de feuille.gdshaderinc plafonnent
						# la prise proportionnelle à la longueur du brin.
						var vent:=minf(VENT_FIN,rayon_brin*.145) if distance2<seuil*seuil else minf(VENT_LOIN,rayon_brin*.222)
						var marge:=vent+PAS_VUE+.003+.0202*(sqrt(distance2)+rayon_brin)
						if _exclu(tr,ramure,plans,marge,rayon_brin):
							hors_champ+=1
							continue
					var groupe:=ramure.lot+(0 if distance2<seuil*seuil else 1)
					groupes_visibles[groupe].append([tr,ramure.teintes[k],ramure.accords[k]])
	nombre=0
	for i in groupes.size():
		var series: Array=groupes_visibles[i]
		var n:=series.size()
		nombre+=n
		quantites[i]=n
		var noeud:=groupes[i]
		noeud.visible=n>0
		if not n:continue
		var mm:=noeud.multimesh
		if mm.instance_count<n: mm.instance_count=ceili(n/128.)*128
		for j in n:
			var s:Array=series[j]
			mm.set_instance_transform(j,s[0])
			mm.set_instance_color(j,s[1])
			mm.set_instance_custom_data(j,s[2])
		mm.visible_instance_count=n
	if deplacer_sol:
		lieu_sol=oeil
		_actualiser_sol(oeil)
	dernier_cout_us=Time.get_ticks_usec()-t0

# Dictionnaire commun aux talus et aux semis. Seuls les quelques plants
# à portée du marcheur sont convertis en Transform3D sur le processeur.
func semer(cle: Vector3i, lots: Array) -> void:
	var case_sol:=Vector2i(cle.x,cle.z)
	if not touffes.has(case_sol): touffes[case_sol]={}
	touffes[case_sol][cle.y]=lots
	if plein_detail>0.: _massif(cle,lots)

func retirer(cle: Vector3i) -> void:
	if parterres.has(cle):
		for masse in parterres[cle]:
			semis-=masse.multimesh.instance_count
			masse.queue_free()
		parterres.erase(cle)
	var case_sol:=Vector2i(cle.x,cle.z)
	if touffes.has(case_sol):
		touffes[case_sol].erase(cle.y)
		if touffes[case_sol].is_empty(): touffes.erase(case_sol)

func _actualiser_sol(oeil: Vector3) -> void:
	var seuil:float=BAS[profil]+.94
	var presences: Array=[[],[],[],[],[],[],[]]
	semis=0
	for x in range(floori((oeil.x-seuil)/PIED),floori((oeil.x+seuil)/PIED)+1):
		for z in range(floori((oeil.z-seuil)/PIED),floori((oeil.z+seuil)/PIED)+1):
			var cle:=Vector2i(x,z)
			if not touffes.has(cle): continue
			for lots in touffes[cle].values():
				for lot in lots:
					var table: PackedFloat32Array=lot[1]
					var graines: Array=presences[lot[0]]
					for j in range(0,table.size(),12):
						var origine:=Vector3(table[j+3],table[j+7],table[j+11])
						if oeil.distance_squared_to(origine)<=seuil*seuil:
							graines.append(Atelier.pose(table,j))
							semis+=1
	for k in pres.size():
		var n:int=presences[k].size()
		var groupe:=pres[k]
		groupe.visible=n>0
		if not n:continue
		var mm:=groupe.multimesh
		if mm.instance_count<n: mm.instance_count=ceili(n/96.)*96
		for i in n: mm.set_instance_transform(i,presences[k][i])
		mm.visible_instance_count=n
