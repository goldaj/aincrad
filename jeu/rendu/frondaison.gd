extends Node3D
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
const CIEL = 1.714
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

class Ramure:
	var lot: int
	var reperes: Array[Transform3D]=[]
	var rayons:=PackedFloat32Array()
	var teintes: PackedColorArray
	var accords: PackedColorArray

class Arbre:
	var pied: Transform3D
	var centre: Vector3
	var ecart: float
	var echelle: float
	var rameaux: Ramure

func assembler(modeles: Dictionary, atelier: Node3D, panorama: Node3D) -> void:
	name="Frondaisons"
	materiau.shader=preload("res://rendu/botanique.gdshader")
	materiau.set_shader_parameter("couronne",true)
	plantes.shader=materiau.shader
	lointain.shader=preload("res://rendu/rameau.gdshader")
	seconde.shader=lointain.shader
	seconde.set_shader_parameter("couronne",true)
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
				groupe.extra_cull_margin=.241
				groupe.visible=false
				add_child(groupe)
				groupes.append(groupe)
				quantites.append(0)
		var branche=Ramure.new()
		branche.lot=lots[nom]
		# Une borne du rameau en mètres locaux, commune aux deux versions.
		var boite:AABB=modeles[nom].get_aabb().merge(modeles[nom+"Loin"].get_aabb())
		for i in range(0,serie.size(),20):
			var repere:=Atelier.pose(serie,i)
			var rayon:=.0
			for c in 8:
				rayon=maxf(rayon,(repere.basis*boite.get_endpoint(c)).length())
			branche.rayons.append(rayon)
			branche.reperes.append(repere)
			branche.teintes.append(Color(serie[i+12],serie[i+13],serie[i+14],serie[i+15]))
			branche.accords.append(Color(serie[i+16],serie[i+17],serie[i+18],serie[i+19]))
		dessins[essence]=branche
	for cle in atelier.place:
		planter(cle,atelier.place[cle])
	atelier.ramures.clear()
	for pied in panorama.pieds:
		planter("Chene" if pied[0]==modeles["Chene"] else "Hetre",pied[1])
	panorama.pieds.clear()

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
	arbre.ecart=2.156*arbre.echelle
	arbre.rameaux=dessins[essence]
	cellules[cellule].append(arbre)
	return arbre

func arracher(arbres: Array) -> void:
	for arbre: Arbre in arbres:
		var p:=arbre.pied.origin
		var cle:=Vector2i(floori(p.x/CASE),floori(p.z/CASE))
		var lot: Array=cellules[cle]
		lot.erase(arbre)
		if lot.is_empty(): cellules.erase(cle)

func regler(o: Dictionary,feuilles: ShaderMaterial,balcons: ShaderMaterial) -> void:
	profil=o.vegetation
	for m in [materiau,seconde,plantes,lointain]:
		m.set_shader_parameter("limite",float(o.horizon))
		m.set_shader_parameter("soir",o.soir)
		m.set_shader_parameter("vent",o.vent)
	plantes.set_shader_parameter("joint",BAS[profil])
	lointain.set_shader_parameter("joint",-BAS[profil])
	for i in pres.size():
		pres[i].cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_ON if (o.ombres>=3 or (i<3 and o.ombres>=2)) else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	feuilles.set_shader_parameter("portee",RAYON[profil])
	balcons.set_shader_parameter("portee",CIEL*RAYON[profil])
	lieu=Vector3.INF

func _process(_dt:float) -> void:
	var cam:=get_viewport().get_camera_3d()
	if cam and profil>=0:
		ajuster(cam.global_position,null if get_viewport().use_xr else cam)

func ajuster(oeil: Vector3, cam: Camera3D=null) -> void:
	# La tête VR conserve son entourage intégral, commun aux deux yeux.
	var rotation_vue:Quaternion=cam.global_basis.get_rotation_quaternion() if cam else Quaternion.IDENTITY
	var angle:float=cam.fov if cam else -1.
	var taille:Vector2=get_viewport().get_visible_rect().size
	var translation:=lieu.distance_squared_to(oeil)>=SEUIL*SEUIL
	if not translation and taille==derniere_taille and angle==dernier_angle:
		if not cam or absf(rotation_vue.dot(derniere_rotation))>.99875: return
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
	var haut:=oeil.y>130.
	if not lieu.is_finite() or (lieu.y>130.)!=haut:
		for mat in [materiau,seconde]:
			mat.set_shader_parameter("portee",RAYON[profil]*(CIEL if haut else 1.))
	var deplacer_sol:=not lieu.is_finite() or lieu_sol.distance_squared_to(oeil)>=SEUIL*SEUIL
	lieu=oeil
	var centre:=Vector2i(floori(oeil.x/CASE),floori(oeil.z/CASE))
	var proche:float=PLEIN[profil]*(1.37 if haut else 1.)
	var rayon:float=RAYON[profil]*(CIEL if haut else 1.)
	var secteurs:=ceili((rayon+31.)/CASE)
	var groupes_visibles: Array=[]
	for i in groupes.size(): groupes_visibles.append([])
	for dx in range(-secteurs,secteurs+1):
		for dz in range(-secteurs,secteurs+1):
			var cle:=centre+Vector2i(dx,dz)
			if not cellules.has(cle): continue
			for arbre: Arbre in cellules[cle]:
				var bord:=rayon+arbre.ecart+1.
				if oeil.distance_squared_to(arbre.centre)>bord*bord: continue
				var ramure: Ramure=arbre.rameaux
				var seuil:=maxf(proche,.319*arbre.ecart)
				var fin:=rayon+maxf(.95,.238*arbre.ecart)
				for k in ramure.reperes.size():
					var tr:Transform3D=arbre.pied*ramure.reperes[k]
					var distance2:=tr.origin.distance_squared_to(oeil)
					if distance2>fin*fin:continue
					if not plans.is_empty():
						# Une translation entre contrôles, le vent et les 5,73°
						# de rotation possibles autour de la position de référence.
						var rayon_vue:=ramure.rayons[k]*arbre.echelle+SEUIL+.358+.112*sqrt(distance2)
						if (plans[0].distance_to(tr.origin)>rayon_vue or
							plans[2].distance_to(tr.origin)>rayon_vue or plans[4].distance_to(tr.origin)>rayon_vue or
							plans[3].distance_to(tr.origin)>rayon_vue or plans[5].distance_to(tr.origin)>rayon_vue):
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

func retirer(cle: Vector3i) -> void:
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
