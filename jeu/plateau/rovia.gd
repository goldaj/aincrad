extends "res://plateau/secteurs_hauts.gd"
## Au quatrième plateau les appuis du canal et le fond du lit sont distincts.
## Un même point de carte sert au voyage, au contrôle de pose et à la halte.
const SEUIL=501
const PARVIS=530
static var DERNIER:int=SEUIL+preload("res://interface/carte_rovia.gd").nombre()-1
const RAYON=4850.
const PORTE=Vector3(-1080.,3.54,-4140.97)
const PIED_TOUR=Vector3(-158.60448,8.,4404.14051)
const EAU=1.
const PEPINIERE=preload("res://plateau/pepinieres.gd")
var pepiniere:=PEPINIERE.new()
var herbiers:=preload("res://plateau/herbiers.gd").new()
var joueur:CharacterBody3D
var eau_plane:=PlaneMesh.new()
var portes:=ShaderMaterial.new()
var chutes:=ShaderMaterial.new()
var ecume:=ShaderMaterial.new()
var roche:=ShaderMaterial.new()
var veine:=ShaderMaterial.new()
var galerie:=preload("res://plateau/galerie_rovia.gd").new()
var nappes:Dictionary={}
var transfert:=ShaderMaterial.new()
var rameaux:=ShaderMaterial.new()
var flacons:=ShaderMaterial.new()
var vapeur:=ShaderMaterial.new()
var decor:Dictionary
var volumes:Dictionary={}
var quartiers:=preload("res://plateau/quartiers.gd").new()
var parent:Node
var nautique:MeshInstance3D
var derive:=.0
var pris:=false
var derniere_vue:=Vector3.INF
var derniere_course:=0
var inspections:Array[Dictionary]=[]
var direction_coque:=.0
var vitesse:=.0
var roues:Dictionary={}
var carrelets:Dictionary={}
var optique:=ShaderMaterial.new()
var foyer:Vector3
var lentilles:Array[MeshInstance3D]=[]
var habitations:=0

static func destination(id:int) -> bool:
	return id>=SEUIL and id<=DERNIER

static func position(d:Dictionary,id:int) -> Vector3:
	var t:Array=d.poses[id-SEUIL]
	return Vector3(t[0],t[1]+.065,t[2])

static func direction(d:Dictionary,id:int) -> float:
	var t:Array=d.poses[id-SEUIL]
	return atan2(t[0]-t[3],t[2]-t[4])

func proche(p:Vector3) -> int:
	var q:=p-PORTE
	if absf(q.y)<.48 and absf(q.x)<2.06 and q.z>=-.03 and q.z<4.2: return SEUIL
	if absf(p.y-8.)<.56 and absf(p.x-PIED_TOUR.x)<3.2 and absf(p.z-PIED_TOUR.z)<3.82: return PARVIS
	return -1

func _viviers(q:Vector3) -> bool:
	return Vector2(q.x-3510.,q.z+1120.).length_squared()<66.*66.

func _logis(q:Vector3) -> bool:
	if q.y>1.31 and q.y<10. and _viviers(q):
		if absf(q.x-3510.)<8.226 and absf(q.z+1120.)<5.806: return true
		for i in [526,532,535]:
			var maison:Array=plan.batiments[i]
			var net:=Vector2(q.x-maison[1],q.z-maison[2]).rotated(-maison[5]).abs()
			if net.x<5. and net.y<4.: return true
		return false
	if q.y>10. and q.y<31.866 and absf(absf(q.x-2610.)-57.032)<10.538 and q.z>2652.2 and q.z<2724.22: return true
	if q.y>18.35 and q.y<53.53 and absf(q.x-2610.)<17.93 and absf(q.z-2655.078)<31.112: return true
	if q.y>19.83 and q.y<24.13 and absf(q.x+850.)<40. and absf(q.z-4160.)<40.:
		return _maison(q,[486,490,483])
	if q.y>23.92 or q.y<20.35 or absf(q.x+3390.)>36. or absf(q.z+1820.)>48.: return false
	return _maison(q,[412,415,419])


func _maison(q:Vector3,portes:Array) -> bool:
	for i in portes:
		var bat:Array=plan.batiments[i]
		var ecart:=Vector2(q.x-bat[1],q.z-bat[2]).rotated(-bat[5]).abs()
		if ecart.x<bat[3]*.5 and ecart.y<bat[4]*.5: return true
	return false

func abrite(q:Vector3) -> bool:
	if _logis(q): return true
	if q.y>1.3 and q.y<5.61 and absf(q.x+2030.)<4.181 and absf(q.z-1566.8)<3.05: return true
	if q.y>1.3 and q.y<5.61 and absf(q.x+2030.)<7.98 and absf(q.z-1610.)<5.913: return true
	if galerie.dedans: return true
	if absf(q.x+1080.)<4.1 and absf(q.z+4140.)<3.51 and q.y<7.6: return true
	if absf(q.x+2900.)<14.5 and absf(q.z-3003.6)<14.47 and q.y<35.99: return true
	if absf(q.x-1014.23)<6.31 and absf(q.z+2853.26)<6.31 and q.y>2.91 and q.y<46.213: return true
	if absf(q.x-1063.13)<3.16 and absf(q.z+2961.)<2.31 and q.y<8.23: return true
	if absf(q.x-963.)<13. and absf(q.z+2691.036)<16.85 and q.y<7.11: return true
	if absf(q.x-975.54)<7.576 and absf(q.z+2731.63)<5.36 and q.y<7.83: return true
	return false

func lieu(q:Vector3) -> String:
	var p:=Vector2(q.x,q.z)
	if q.distance_to(PORTE)<6.: return "Porte à la barque"
	var nom:="Conduit souterrain" if galerie.dedans else ""
	var distance:=83.
	for i in plan.stations.size():
		if (i+SEUIL in plan.sous_roche)!=galerie.dedans: continue
		var a:Array=plan.stations[i]
		var ecart:=minf(p.distance_to(Vector2(a[1],a[2])),q.distance_to(position(plan,SEUIL+i)))
		if ecart<distance:
			distance=ecart
			nom=a[0]
	if nom=="" and absf(p.x-1040.)<331. and absf(p.y+2920.)<344.: return "Canaux de Rovia"
	return nom

func sol(q:Vector3) -> String:
	if absf(q.y-EAU)<.08: return "eau"
	if _viviers(q): return "bois"
	if q.y>=33.5 and Vector2(q.x-3790.,q.z-790.).length_squared()<31.*31.: return "pierre"
	if q.y>19.83 and q.y<20.13 and absf(q.x+850.)<99. and absf(q.z-4160.)<99.:
		if _logis(q): return "bois"
		if q.y>19.875: return "pierre"
	if galerie.dedans or _logis(q): return "pierre"
	if q.y>20.513 and q.y<20.712 and absf(q.x+3390.)<153. and absf(q.z+1820.)<153.: return "pierre"
	if absf(q.x+2900.)<16. and absf(q.z-3003.6)<15. and q.y>29.37 and q.y<30.: return "bois"
	if absf(q.x+2900.)<5.6 and q.z>2803. and q.z<3019.: return "pierre"
	if absf(q.x+2900.)<20. and absf(q.z-3003.6)<15.: return "pierre"
	if q.y>1.16 and absf(q.x-2610.)<118. and absf(q.z-2690.)<159.: return "pierre"
	if absf(q.x-963.)<8.421 and absf(q.z+2720.4)<1.487 and q.y>2.986: return "bois"
	if absf(q.x-963.)<12.66 and absf(q.z+2691.036)<16.85 and q.y<1.78:
		# Seul le fond du sas remonte en planches entre les deux quais.
		if absf(q.x-963.)<2.304 and q.z<=-2685.: return "bois"
		return "pierre"
	if q.y<1.78 or q.distance_to(PORTE)<4.2: return "bois"
	if absf(q.x-1040.)<340. and absf(q.z+2920.)<351.: return "pierre"
	return "pierre" if q.distance_to(PIED_TOUR)<108. else "terre"

func preparer(d:Dictionary) -> bool:
	if d.get("format","")!="aincrad.rovia/1": return false
	if d.poses.size()!=DERNIER-SEUIL+1 or d.stations.size()!=d.poses.size():
		push_error("004 · Carte %d, lieux %d, positions %d"%[DERNIER-SEUIL+1,d.stations.size(),d.poses.size()])
		return false
	plan=d
	# Les nombres du plan JSON arrivent comme réels, la sélection des
	# départs du jeu emploie les identifiants entiers de la carte.
	plan.sous_roche=plan.sous_roche.map(func(id): return int(id))
	flux=FileAccess.open("res://monde/rovia.bin",FileAccess.READ)
	if not flux or flux.get_buffer(4).get_string_from_ascii()!="RV4N": return false
	if flux.get_32()!=int(plan.taille) or flux.get_32()!=int(plan.cote) or flux.get_32()!=int(RAYON): return false
	terre.shader=preload("res://plateau/rives_rovia.gdshader")
	eau.shader=preload("res://plateau/canaux.gdshader")

	chutes.shader=preload("res://plateau/cascades.gdshader")
	ecume.shader=chutes.shader
	ecume.set_shader_parameter("bassin",true)
	flacons.shader=preload("res://plateau/flacons.gdshader")
	rameaux.shader=preload("res://plateau/rameaux.gdshader")
	rameaux.set_shader_parameter("feuillage",preload("res://art/feuillage.png"))
	rameaux.set_shader_parameter("ramures",preload("res://art/ramures.png"))
	veine.shader=preload("res://plateau/nacre.gdshader")
	roche.shader=preload("res://plateau/karst.gdshader")
	vapeur.shader=preload("res://plateau/embruns.gdshader")
	foyer=Vector3(plan.vis_fanal[0],plan.vis_fanal[3]+3.229,plan.vis_fanal[1])
	optique.shader=preload("res://plateau/optique_fanal.gdshader")
	optique.set_shader_parameter("foyer",foyer)
	transfert.shader=preload("res://plateau/transfert.gdshader")
	eau.render_priority=-10
	ecume.render_priority=1
	vapeur.render_priority=2
	return true

func construire(p:Node) -> void:
	parent=p
	portes=p.monde.enduit.duplicate(false)
	portes.set_shader_parameter("ancrage_sur_001",false)
	salle=p.salle
	couche=p.COUCHE
	joueur=p.joueur
	capture=DisplayServer.get_name()!="headless"
	eau_plane.size=Vector2.ONE*float(plan.taille)
	plafond.shader=preload("res://plateau/plafond.gdshader")
	for mat:ShaderMaterial in [terre,eau,portes,plafond,chutes,ecume,roche,vapeur,rameaux,transfert,flacons]:
		mat.set_shader_parameter("bruit",p.monde.ambiance.bruit)
	veine.set_shader_parameter("bruit",p.monde.ambiance.bruit)
	for nom:String in p.MAT.PLANS.values():
		for mat:ShaderMaterial in [terre,portes,roche,veine]:
			mat.set_shader_parameter(nom,p.monde.terre.get_shader_parameter(nom))
	pepiniere.charger(p.monde.plateau.flore,plan)
	for vegetal:ShaderMaterial in pepiniere.matieres.values():
		vegetal.set_shader_parameter("au_bord_des_lacs",true)
	if capture:
		preload("res://interface/carte_rovia.gd").indexer(plan)
		herbiers.preparer(plan)
	var grille:=PlaneMesh.new()
	grille.size=Vector2.ONE*10006.
	grille.subdivide_depth=255
	grille.subdivide_width=255
	var dalle:=_volume(salle,grille,plafond)
	dalle.position=Vector3.UP*100.
	dalle.extra_cull_margin=16.
	dalle.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	plafond.set_shader_parameter("centre_plateau",Vector2.ZERO)
	plafond.set_shader_parameter("atmosphere_des_lacs",true)
	portes.set_shader_parameter("patine_des_canaux",true)
	plafond.set_shader_parameter("rayon_plafond",4810.)
	plafond.set_shader_parameter("axe_tour",Vector2(-180.,4510.))
	soleil=DirectionalLight3D.new()
	salle.add_child(soleil)
	climat=p.monde.ambiance.environnement.duplicate()
	joueur.camera.environment=climat
	joueur.mobile.environment=climat
	decor=quartiers.installer(p,p.monde._json("quartiers_rovia"),_matiere)
	if not quartiers.annexer("res://monde/rovia_berges.bin"): push_error("Index des rives indisponible")
	galerie.seuils=decor.pertuis
	plan.lumieres=decor.get("lumieres",[])
	if decor.get("barque",false):
		p._charger("gondoles",true)
		if p.banques.has("gondoles"):
			nautique=_volume(salle,p.banques.gondoles.Barque,portes)
			nautique.hide()
	for a:Array in decor.get("sources",[]):
		var son:=AudioStreamPlayer3D.new()
		son.stream=p.jeu.son.fontaine.stream
		son.position=Vector3(a[0],a[1],a[2])
		son.unit_size=a[3]
		son.volume_db=a[4]
		son.max_distance=son.unit_size*7.
		salle.add_child(son)
		if not p.jeu.test: son.play()

func regler(p:Node,opt:Dictionary) -> void:
	var source:DirectionalLight3D=p.monde.ambiance.soleil
	soleil.global_basis=source.global_basis
	# Au couchant, le soleil du 004 se lit à droite du logis nord depuis
	# le ponton. Respecter le curseur du joueur et isoler le ciel du 001.
	var azimut:=Vector3(-.767,.771,.516).normalized().lerp(Vector3(.671,.204,-.934).normalized(),float(opt.soir)).normalized()
	soleil.look_at(soleil.global_position-azimut)
	var original:Sky=p.monde.ambiance.environnement.sky
	if original and original.sky_material is ShaderMaterial:
		var couche_ciel:Sky=original.duplicate()
		var lumieres:ShaderMaterial=original.sky_material.duplicate()
		lumieres.set_shader_parameter("soleil",soleil.global_basis.z)
		lumieres.set_shader_parameter("soir",opt.soir)
		lumieres.set_shader_parameter("eclaircie",1.)
		couche_ciel.sky_material=lumieres
		climat.sky=couche_ciel
	soleil.light_color=source.light_color.lerp(Color("ffecbc"),.19*(1.-opt.soir))
	soleil.light_energy=source.light_energy*lerpf(1.056,1.094,opt.soir)
	galerie.initialiser(soleil)
	soleil.shadow_enabled=source.shadow_enabled
	soleil.directional_shadow_max_distance=source.directional_shadow_max_distance
	soleil.shadow_bias=source.shadow_bias
	soleil.shadow_normal_bias=source.shadow_normal_bias
	for mat:ShaderMaterial in [terre,eau,portes,plafond,chutes,ecume,roche,vapeur,rameaux,transfert,flacons]:
		mat.set_shader_parameter("soir",opt.soir)
		mat.set_shader_parameter("soleil",soleil.global_basis.z)
		mat.set_shader_parameter("vent",opt.vent)
		mat.set_shader_parameter("qualite",Portees.niveau(opt))
	portes.set_shader_parameter("plein_detail",Portees.portee_shader(Portees.detail(opt)))
	portee=opt.horizon
	terre.set_shader_parameter("limite",portee)
	eau.set_shader_parameter("distance_vue",portee)
	roche.set_shader_parameter("limite",portee)
	rameaux.set_shader_parameter("limite",portee)
	flacons.set_shader_parameter("limite",portee)
	portes.set_shader_parameter("limite",portee)
	detail=Portees.etendre(74.+19.*Portees.niveau(opt),opt)
	if capture:
		pepiniere.regler(opt,soleil.global_basis.z)
		herbiers.regler(opt,soleil.global_basis.z)
		quartiers.regler(opt)
	plafond.set_shader_parameter("limite",portee)
	plafond.set_shader_parameter("plein_detail",Portees.portee_shader(Portees.detail(opt)))
	var ciel:Environment=p.monde.ambiance.environnement
	climat.ambient_light_color=ciel.ambient_light_color.lerp(Color("c5e1fc"),.234)
	climat.ambient_light_energy=ciel.ambient_light_energy*.947
	climat.fog_light_energy=ciel.fog_light_energy*.893
	climat.adjustment_enabled=true
	climat.adjustment_saturation=1.148
	climat.adjustment_contrast=1.051
	climat.adjustment_brightness=1.023
	brume=ciel.fog_light_color
	profondeur=ciel.fog_depth_end
	courbe=ciel.fog_depth_curve*1.12
	heure=opt.soir
	vue=Vector3.INF

func _lire(cle:int) -> Dictionary:
	var fiche:Array=plan.secteurs.get(str(cle),[])
	if fiche.is_empty(): return {}
	flux.seek(int(fiche[0]))
	var bloc:=flux.get_buffer(int(fiche[1])).decompress(int(fiche[2]),FileAccess.COMPRESSION_DEFLATE)
	var n:=int(fiche[3])
	var fin:=20*n+int(fiche[4])*4
	var fin_normales:=bloc.size()-12*n
	if bloc.size()!=int(fiche[2]) or fin_normales<fin:
		push_error("Secteur de Rovia illisible · "+str(cle))
		return {}
	var objet:=Node3D.new()
	objet.name="Rives_%d"%cle
	salle.add_child(objet)
	var a:=[]
	a.resize(Mesh.ARRAY_MAX)
	a[Mesh.ARRAY_VERTEX]=bloc.slice(0,12*n).to_vector3_array()
	a[Mesh.ARRAY_TEX_UV]=bloc.slice(12*n,20*n).to_vector2_array()
	a[Mesh.ARRAY_INDEX]=bloc.slice(20*n,fin).to_int32_array()
	if capture: a[Mesh.ARRAY_NORMAL]=bloc.slice(fin_normales).to_vector3_array()
	var sol:=ArrayMesh.new()
	sol.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,a)
	if capture: _volume(objet,sol,terre)
	var centre:=Vector3(cle%int(plan.cote),0.,floori(cle/float(plan.cote)))
	centre=(centre-Vector3(1.,0.,1.)*((float(plan.cote)-1.)*.5))*float(plan.taille)
	centre.y=EAU
	if fiche[5] and capture:
		var nappe:=_volume(objet,eau_plane,eau)
		nappe.position=centre
		nappe.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	var poses:={}
	var adresses:Array=fiche[6]
	for k in range(0,adresses.size(),3):
		var type:=int(adresses[k+1])
		var suite:=fin+64*int(adresses[k+2])
		var t:PackedFloat32Array=poses.get(type,PackedFloat32Array())
		t.append_array(bloc.slice(fin,suite).to_float32_array())
		poses[type]=t
		fin=suite
	assert(fin==fin_normales)
	var d:={"noeud":objet,"corps":null,"sol":sol,"nappe":fiche[5],"centre":centre,"poses":poses,"troncs":{},"lots":{}}
	if capture:
		d.sommets=a[Mesh.ARRAY_VERTEX]
		d.distances=a[Mesh.ARRAY_TEX_UV]
		d.indices=a[Mesh.ARRAY_INDEX]
	actifs[cle]=d
	lectures+=1
	return d

func _contacts(d:Dictionary,a:Vector3,b:Vector3) -> void:
	if not d.corps:
		var corps:=StaticBody3D.new()
		corps.collision_layer=couche
		corps.collision_mask=0
		var relief:=CollisionShape3D.new()
		relief.shape=d.sol.create_trimesh_shape()
		corps.add_child(relief)
		if d.nappe:
			var surface:=CollisionShape3D.new()
			surface.shape=eau_plane.create_trimesh_shape()
			surface.position=d.centre
			corps.add_child(surface)
		d.noeud.add_child(corps)
		d.corps=corps
		nb_appuis+=1
	pepiniere.obstacles(d,a,b)

func _bois(d:Dictionary,_finesse:int) -> void:
	var v:=Vector2(vue.x-d.centre.x,vue.z-d.centre.z).abs()-Vector2.ONE*float(plan.taille)*.5
	var distance:=v.max(Vector2.ZERO).length()
	pepiniere.disposer(d,vue,distance)
	if distance<pepiniere.limite+30.: inspections.append(d)

func _matiere(nom:String) -> ShaderMaterial:
	if nom.begins_with("VeineMinerale") or nom.begins_with("Cristaux"): return veine
	if nom.begins_with("CanalVoute"): return eau
	if nom in ["EauxDesBains","EauxDesMiroirs","EauxOratoire","EauxVerriers","EauxDuBief","EauxLavandiere","EauxDesSources","EauxDuCroissant"] or nom.begins_with("EauxVannes"): return eau
	if nom.begins_with("Flacons"): return flacons
	if nom=="EclatPortail": return transfert
	if nom=="VerresDuFeu": return optique
	if nom.begins_with("Canop"): return rameaux
	if nom.begins_with("Falaise"): return roche
	if nom.begins_with("Brumisation"): return vapeur
	if nom.begins_with("Cascade"): return chutes
	if nom.begins_with("Ecume"): return ecume
	return portes

func _quartiers(oeil:Vector3,pied:Vector3) -> void:
	var attente:=[]
	for cle:String in decor.lots:
		var b:Array=decor.lots[cle]
		var rect:=Rect2(b[0],b[1],b[2]-b[0],b[3]-b[1])
		var distance:=INF
		for point in [Vector2(oeil.x,oeil.z),Vector2(pied.x,pied.z)]:
			distance=minf(distance,point.distance_to(point.clamp(rect.position,rect.end)))
		var limite:=portee if capture else 45.
		if not galerie.utile(cle) or distance>limite+28.:
			if volumes.has(cle):
				var objet:Node3D=volumes[cle]
				salle.remove_child(objet)
				objet.queue_free()
				volumes.erase(cle)
				roues.erase(cle)
				carrelets.erase(cle)
				if cle=="vis_fanal": lentilles.clear()
				nappes.erase(cle)
				parent.banques.erase(cle)
		elif not volumes.has(cle):
			parent._preparer(cle)
			attente.append(cle)
	for cle:String in attente:
		parent._charger(cle,true)
		if not parent.banques.has(cle): continue
		var batiments:=Node3D.new()
		batiments.name=cle
		salle.add_child(batiments)
		volumes[cle]=batiments
		var fixe:=StaticBody3D.new()
		fixe.collision_layer=couche
		fixe.collision_mask=0
		batiments.add_child(fixe)
		for nom:String in parent.banques[cle]:
			var mesh:Mesh=parent.banques[cle][nom]
			if nom.begins_with("Appuis"):
				var forme:=CollisionShape3D.new()
				var f:=mesh.create_trimesh_shape()
				f.backface_collision=true
				forme.shape=f
				fixe.add_child(forme)
				continue
			if not capture: continue
			var mat:=_matiere(nom)
			var m:=_volume(batiments,mesh,mat)
			if nom in ["CageDuFeu","VerresDuFeu"]: lentilles.append(m)
			if cle.begins_with("balance_"):
				if not carrelets.has(cle): carrelets[cle]=Carrelet.new(cle.right(2).to_int())
				var filet:Carrelet=carrelets[cle]
				filet.assembler(nom,m)
			if nom.begins_with("CanalVoute"): nappes[cle]=m
			if mat in [ecume,chutes,transfert,eau,flacons]: m.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		if capture and decor.roues.has(cle):
			var roue:Array=decor.roues[cle]
			parent._charger(roue[0],true)
			if not parent.banques.has(roue[0]): continue
			var pivot:=Node3D.new()
			batiments.add_child(pivot)
			pivot.position=Vector3(roue[2],roue[3],roue[4])
			pivot.rotation.y=-roue[5]
			var moyeu:=_volume(pivot,parent.banques[roue[0]][roue[1]],portes)
			roues[cle]=[moyeu,float(roue[6])]
	# Dans les deux bouches, le reflet remplace celui du plateau en
	# même temps que ses collisions. Aucun plan transparent en double.
	for plan_eau:MeshInstance3D in nappes.values(): plan_eau.visible=galerie.dedans
	for groupe:Node3D in volumes.values():
		for m in groupe.get_children():
			if m is GeometryInstance3D:
				m.visibility_range_end=Portees.fin_visible(portee+m.get_aabb().size.length()*.5)

class Carrelet:
	## Les mailles et les cerceaux forment une seule pièce. La perche est
	## immobile, la longueur que le tambour avale est celle du câble vertical.
	var nappe:MeshInstance3D
	var corde:MeshInstance3D
	var tambour:MeshInstance3D
	var axe:Vector3
	var poulie:float
	var longueur:float
	var pivot:Vector3
	var decalage:float
	var butee:float=-1.
	const COURSE=2.946
	const RAYON=.329

	func _init(i:int) -> void:
		var azimut:=PI*.5+PI*i/6.
		axe=Vector3(cos(azimut),0.,sin(azimut))
		decalage=i*1.951

	func assembler(nom:String,m:MeshInstance3D) -> void:
		if nom.begins_with("NappeCarrelet"):
			nappe=m
		elif nom.begins_with("CordeTreuil"):
			corde=m
			poulie=m.get_aabb().end.y
			longueur=m.get_aabb().size.y
		elif nom.begins_with("Tambour"):
			tambour=m
			pivot=m.get_aabb().get_center()

	func lever(t:float) -> void:
		# Petite pause aux deux butées de la course, avec accélération douce.
		var phase:=butee if butee>=0. else smoothstep(-.838,.838,sin(t*.369+decalage))
		var h:=phase*COURSE
		nappe.position.y=h
		corde.scale.y=1.-h/longueur
		corde.position.y=poulie*(1.-corde.scale.y)
		var orientation:=Basis(axe,h/RAYON)
		tambour.transform=Transform3D(orientation,pivot-orientation*pivot)


func _naviguer(pied:Vector3,force:bool) -> void:
	var t:=Time.get_ticks_msec()
	if not lentilles.is_empty():
		var rotation:=Basis(Vector3.UP,fposmod(.000136*t,TAU))
		var axe:=Transform3D(rotation,foyer-rotation*foyer)
		for panneau:MeshInstance3D in lentilles: panneau.transform=axe
	for filet:Carrelet in carrelets.values(): filet.lever(t*.001)
	for paire:Array in roues.values():
		var roue:MeshInstance3D=paire[0]
		roue.rotation.z=fposmod(t*.001*float(paire[1]),TAU)
	var dt:=minf(.084,(t-derniere_course)*.001)
	derniere_course=t
	var en_eau:=pied.y<=EAU+.078 and pied.y>=EAU-.09
	if en_eau and not pris:
		direction_coque=joueur.cap
		if not force and not joueur.libre and parent.fondu<=0.:
			parent.jeu.interface.hud.avis("En barque    ·    Dirige la proue et rejoins une cale pour descendre",3.9)
	pris=en_eau
	if not nautique: return
	nautique.visible=pris
	if not pris:
		eau.set_shader_parameter("sillage",Vector4.ZERO)
		return
	var elan:=Vector2(joueur.velocity.x,joueur.velocity.z)
	vitesse=lerpf(vitesse,elan.length(),1.-exp(-dt*5.))
	var cap:float=joueur.cap
	direction_coque=cap if force or joueur.libre else lerp_angle(direction_coque,cap,1.-exp(-dt*11.))
	nautique.position=Vector3(pied.x,EAU+.014*sin(t*.00195),pied.z)
	nautique.rotation=Vector3(.0078*sin(.00232*t),direction_coque,.013*sin(.00203*t))
	eau.set_shader_parameter("sillage",Vector4(pied.x,pied.z,direction_coque,vitesse))

func suivre(oeil:Vector3,pied:Vector3,force:=false) -> void:
	_naviguer(pied,force)
	var lac:=1.-smoothstep(382.,736.,Vector2(oeil.x-2610.,oeil.z-2690.).length())
	var entree:=1.-smoothstep(168.,533.,Vector2(oeil.x+1080.,oeil.z+4140.).length())
	var brume_lac:=smoothstep(1521.,2098.,oeil.x)*(1.-smoothstep(2191.,2440.,oeil.x))*(1.-smoothstep(207.,438.,absf(oeil.z-2440.)))
	climat.fog_light_color=brume.lerp(Color("90d5e0"),entree*.52).lerp(Color("bec8df").lerp(Color("e5a89e"),heure),lac*.31).lerp(Color("f0edf3"),.67*brume_lac)
	climat.fog_depth_curve=lerpf(courbe,.63,maxf(entree*.66,brume_lac*.91))
	climat.fog_depth_end=minf(profondeur,lerpf(profondeur,278.,maxf(entree*.92,brume_lac*.73)))
	if brume_lac>0.: climat.fog_depth_end=minf(climat.fog_depth_end,lerpf(590.,92.,brume_lac))
	var bascule:=galerie.trancher(oeil,pied,joueur.libre,derniere_vue)
	plan.sous_voute=galerie.dedans
	galerie.lumiere(self)
	var charger:=bascule or force or vue.distance_squared_to(oeil)>=100. or marche.distance_squared_to(pied)>=100.
	if charger:
		inspections.clear()
		_quartiers(oeil,pied)
		if galerie.dedans:
			if not actifs.is_empty():
				for d:Dictionary in actifs.values():
					_retirer_appuis(d)
					salle.remove_child(d.noeud)
					d.noeud.queue_free()
				actifs.clear()
				quartiers.replier()
				if capture: herbiers.suspendre()
			vue=oeil
			marche=pied
		else:
			quartiers.suivre(oeil,pied)
			_secteurs(oeil,pied,force or bascule)
		derniere_vue=oeil
	elif capture and oeil.distance_squared_to(derniere_vue)>.96:
		for d in inspections: pepiniere.suivre(d,oeil)
		derniere_vue=oeil
	if capture and not galerie.dedans: herbiers.suivre(actifs,oeil,pied,force or bascule)
