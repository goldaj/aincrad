extends RefCounted
## La surface du plateau 003. Les positions sont celles du plan, en mètres.
## Le seul fichier de secteurs ouvert appartient au plateau visité.
const Portees=preload("res://rendu/portees.gd")
const SEUIL=401
const PARVIS=435
const DERNIER=441
const PORTE=Vector3(1320.,14.,4154.)
const PIED_TOUR=Vector3(-1090.,14.,-4029.)
const RAYON=4920.
const PAS=240.
const TAILLE=25
const ESPECES=["Charme","Sapin","Erable","Bloc","Fougere"]
const LECTURE=TAILLE*TAILLE*12
var plan:Dictionary
var salle:Node3D
var flux:FileAccess
var soleil:DirectionalLight3D
var terre:=ShaderMaterial.new()
var eau:=ShaderMaterial.new()
var chutes:Array[ShaderMaterial]=[]
var feuillage:=ShaderMaterial.new()
var plafond:=ShaderMaterial.new()
var clairiere:=ShaderMaterial.new()
var brins:Array[MultiMesh]=[]
var climat:Environment
var indices:=PackedInt32Array()
var actifs:Dictionary={}
var prototypes:Dictionary={}
var couche:=0
var portee:=0.
var detail:=0.
var capture:=false
var vue:=Vector3.INF
var marche:=Vector3.INF
var brume:Color
var profondeur:=0.
var courbe:=1.
var heure:=0.
var lectures:=0
var nb_appuis:=0
var habitations:=0
var ailes:MeshInstance3D
var brise:=1.
var rotation:=0.
var horloge:=0

static func destination(id:int) -> bool:
	return id>=SEUIL and id<=DERNIER

static func position(d:Dictionary,id:int) -> Vector3:
	var t:Array=d.poses[id-SEUIL]
	return Vector3(t[0],t[1]+.065,t[2])

static func direction(d:Dictionary,id:int) -> float:
	var t:Array=d.poses[id-SEUIL]
	return atan2(t[0]-t[3],t[2]-t[4])

func proche(p:Vector3) -> int:
	var delt:=p-PORTE
	if absf(delt.y)<.64 and absf(delt.x)<3.15 and delt.z>=-4.1 and delt.z<=.54:
		return SEUIL
	if absf(p.y-14.)<.56 and absf(p.x-PIED_TOUR.x)<3. and absf(p.z-PIED_TOUR.z)<3.2:
		return PARVIS
	return -1

static func quartier_haut(q:Vector3) -> String:
	if q.y<18.8 or q.y>37.32: return ""
	var ici:=Vector2(q.x,q.z)
	if ici.distance_to(Vector2(821.,1866.))<15.:
		if q.y>31.: return "Palier du levant"
		if q.y<22.5: return "Galerie de l’atelier"
		return "Colimaçon du levant"
	if ici.distance_to(Vector2(739.,1866.))<15.:
		return "Palier du couchant" if q.y>31. else "Colimaçon du couchant"
	if q.y<28.9: return ""
	if ici.distance_to(Vector2(780.,1796.))<15.: return "Loggia du nord"
	for x:float in [821.,739.]:
		var projection:=Geometry2D.get_closest_point_to_segment(ici,Vector2(780.,1796.),Vector2(x,1866.))
		if projection.distance_to(ici)<2.7:
			return "Passerelle du levant" if x>780. else "Passerelle du couchant"
	return ""

func abrite(q:Vector3) -> bool:
	var a:=Vector2(q.x,q.z)
	if absf(q.x-629.)<6.9 and absf(q.z+2106.)<6.3 and q.y<16.45: return true
	if a.distance_to(Vector2(3006.,-1470.))<27. and q.y<13.9: return true
	if q.x< -1331. and q.x> -1357. and absf(q.z-2935.)<6. and q.y<23.: return true
	if q.y<37.4 and (a.distance_to(Vector2(821.,1866.))<13.7 or a.distance_to(Vector2(739.,1866.))<13.7 or a.distance_to(Vector2(780.,1796.))<13.7): return true
	return q.y<20. and (a.distance_to(Vector2(2107.,2908.))<3.86 or a.distance_to(Vector2(2114.,2920.))<4.37 or a.distance_to(Vector2(2099.,2903.))<2.87)

func lieu(q:Vector3) -> String:
	if q.distance_to(PORTE)<21.: return "Porte aux racines"
	var point:=Vector2(q.x,q.z)
	if point.distance_to(Vector2(3006.,-1470.))<27. and q.y<13.9:
		return "Dédale bas   ·   Sous-sol 1" if q.y>7. else ("Le réfectoire" if q.x<3015. and q.z< -1462.8 else "Dédale bas   ·   Sous-sol 2")
	if point.distance_to(Vector2(2099.,2903.))<3.: return "Tente des repas"
	if point.distance_to(Vector2(2114.,2920.))<4.5: return "Pavillon du fond"
	var tronc:=quartier_haut(q)
	if not tronc.is_empty(): return tronc
	if point.distance_to(Vector2(3998.,-626.))<18. and q.y>44.9: return "Belvédère du sureau"
	if absf(q.x-629.)<6.9 and absf(q.z+2106.)<6.3 and q.y<16.45: return "Hangar aux barques"
	var nom:=""
	var distance:=55.
	for i in plan.stations.size():
		var a:Array=plan.stations[i]
		var ecart:=minf(point.distance_to(Vector2(a[1],a[2])),q.distance_to(position(plan,SEUIL+i)))
		if ecart<distance:
			distance=ecart
			nom=a[0]
	return nom

func preparer(d:Dictionary) -> bool:
	if d.get("format","")!="aincrad.zumfut/1" or d.poses.size()!=DERNIER-SEUIL+1: return false
	plan=d
	flux=FileAccess.open("res://monde/zumfut.bin",FileAccess.READ)
	if not flux or flux.get_buffer(4).get_string_from_ascii()!="ZF03": return false
	if flux.get_32()!=24 or flux.get_32()!=10 or flux.get_32()!=4920: return false
	for j in TAILLE-1:
		for i in TAILLE-1:
			var k:=j*TAILLE+i
			indices.append_array(PackedInt32Array([k,k+1,k+TAILLE,k+1,k+TAILLE+1,k+TAILLE]))
	terre.shader=preload("res://plateau/sol_zumfut.gdshader")
	return preload("res://plateau/pavage.gd").appliquer(terre,"res://monde/chemins_zumfut.bin")

func construire(p:Node) -> void:
	salle=p.salle
	couche=p.COUCHE
	prototypes=p.banques.get("sylve",{})
	capture=DisplayServer.get_name()!="headless"
	eau.shader=preload("res://plateau/riviere_003.gdshader")
	for mode in [1,2]:
		var nappe:=ShaderMaterial.new()
		nappe.shader=preload("res://plateau/craie_002.gdshader")
		nappe.set_shader_parameter("bruit",p.monde.ambiance.bruit)
		nappe.set_shader_parameter("mode_eau",mode)
		chutes.append(nappe)
	feuillage.shader=preload("res://plateau/feuillage_urbus.gdshader")
	plafond.shader=preload("res://plateau/plafond.gdshader")
	for mat:ShaderMaterial in [terre,eau,feuillage,plafond]:
		mat.set_shader_parameter("bruit",p.monde.ambiance.bruit)
	for nom:String in p.MAT.PLANS.values():
		for mat:ShaderMaterial in [terre,feuillage]: mat.set_shader_parameter(nom,p.monde.terre.get_shader_parameter(nom))
	if capture: _herbier(p)
	var grille:=PlaneMesh.new()
	grille.size=Vector2.ONE*10006.
	grille.subdivide_depth=255
	grille.subdivide_width=255
	var dalle:=_volume(salle,grille,plafond)
	dalle.position=Vector3.UP*100.
	dalle.extra_cull_margin=16.
	dalle.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	plafond.set_shader_parameter("centre_plateau",Vector2.ZERO)
	plafond.set_shader_parameter("rayon_plafond",4880.)
	plafond.set_shader_parameter("axe_tour",Vector2(-1080.,-4140.))
	soleil=DirectionalLight3D.new()
	salle.add_child(soleil)
	climat=p.monde.ambiance.environnement.duplicate()
	p.joueur.camera.environment=climat
	p.joueur.mobile.environment=climat
	# Dans le bois creusé, les lanternes des galeries éclairent les cernes.
	plan.lumieres=[
		[780.,18.,1796.,"ffca7c",15.,2.15,.0], [739.,18.,1866.,"ffc584",15.,2.17,.0],
		[-1420.,22.1,-3020.,"6fe5ff",12.,1.418,.0], [-2580.,22.4,1160.,"ffd390",9.,.789,.0],
		[780.,17.,1840.,"7affdb",10.,1.462,.0], [1320.,18.,4151.,"ffdd95",6.5,.57,.0],
		[2106.3,17.4,2909.1,"ff9144",6.,2.74,2.1], [2099.,18.,2903.,"ffcb81",4.9,1.678,.0],
		[2113.,18.7,2920.,"ffbf6a",6.3,1.46,.0], [2096.,17.1,2926.3,"ffa359",8.,1.94,1.2],
		[-881.37,18.43,1710.,"ff9754",8.,1.96,2.3], [2568.64,13.3,-2560.,"ff8d4a",8.,2.1,2.5],
		[-380.,15.88,572.78,"ffad53",7.,1.784,1.5],
		[-1093.31,16.3,-4030.7,"70f6ea",7.5,2.1,.0],[-1086.69,16.3,-4030.7,"70f6ea",7.5,2.1,.0],
		[3205.,27.,1896.,"5ac8ff",17.1,2.1,1.37],[-4020.,12.5,1754.,"ffca69",14.,1.561,.0],
		[-1333.,19.63,2938.,"91dcb0",6.4,1.364,.0],[-1342.,19.385,2936.7,"70e7c2",6.7,1.02,.0],
		[-1351.,19.64,2933.7,"93deff",8.6,1.581,.0],
		[3006.,15.12,-1480.,"ffb457",7.39,1.69,.0],[3014.,12.41,-1480.,"ffd887",7.3,1.976,.0],
		[3018.,10.1,-1472.,"ffd797",6.38,1.4,.0],[3018.,7.31,-1461.,"ffc270",7.,1.04,.0],
		[3005.,7.04,-1460.,"ffbc69",7.,1.18,.0],[2996.,7.17,-1460.,"ffb478",7.,1.26,.0],
		[3006.,7.39,-1466.,"ffcd71",8.1,2.291,.0],[2998.,7.63,-1472.,"ffda8b",10.39,1.8,.0],
		[809.,15.,1858.,"ffdc99",8.,1.06,.0], [826.,23.4,1857.,"ffe194",7.,1.734,.0],
	]
	for x:float in [821.,739.]:
		for j in 6:
			for i in 4:
				var a:=TAU*i/4.+j*.52
				plan.lumieres.append([x+6.*cos(a),15.22+j*4.2,1866.+6.*sin(a),"ffd587" if x>780. else "ffc08a",9.36,1.91,.0])
	plan.lumieres.append([780.,35.65,1799.,"83edc3",12.3,2.7,.0])
	for cote in [-1,1]:
		plan.lumieres.append([780.+cote*8.,35.91,1801.,"ffd490",10.9,1.89,.0])
	_toits(p)
	# Réutiliser les sons locaux du bassin pour la chute et les sources.
	for q in [Vector3(-3080.,2.,545.),Vector3(-2031.,30.,-175.),Vector3(-1954.,17.,3701.)]:
		var son:=AudioStreamPlayer3D.new()
		son.stream=p.jeu.son.fontaine.stream
		son.position=q
		son.unit_size=28. if q.z>500. and q.z<600. else 3.
		son.volume_db=-5.
		son.max_distance=son.unit_size*7.
		salle.add_child(son)
		if not p.jeu.test: son.play()

func _toits(p:Node) -> void:
	# La copie liée de Blender et l'instance du jeu partent de la même ligne.
	# Séparer les deux villes et limiter la boîte des groupes à un quartier.
	var quartiers:={}
	for k in plan.batiments.size():
		var a:Array=plan.batiments[k]
		if a[0]!="toit": continue
		var nord:bool=a[2]<0.
		var cle:=("Bourg" if nord else "Lac")+str((k*7+3)%(12 if nord else 8))
		var modele:Mesh=p.banques["lauzes" if nord else "chaumes"][cle]
		var position:=Vector3(a[1],17.7 if nord else 19.5,a[2])
		var axe:=Basis(Vector3.UP,-a[5])*Basis.from_scale(Vector3(a[3]/14.,1.,a[4]/11.))
		var quartier:=Vector2i(floori(a[1]/120.),floori(a[2]/120.))
		if not quartiers.has(quartier): quartiers[quartier]={}
		if not quartiers[quartier].has(modele): quartiers[quartier][modele]=[]
		quartiers[quartier][modele].append(Transform3D(axe,position))
		habitations+=1
	for lots:Dictionary in quartiers.values():
		for modele:Mesh in lots:
			var poses:Array=lots[modele]
			var m:=MultiMesh.new()
			m.transform_format=MultiMesh.TRANSFORM_3D
			m.mesh=modele
			m.instance_count=poses.size()
			for i in poses.size(): m.set_instance_transform(i,poses[i])
			var partie:=MultiMeshInstance3D.new()
			partie.multimesh=m
			partie.material_override=p.surface
			partie.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
			salle.add_child(partie)

func regler(p:Node,opt:Dictionary) -> void:
	var source:DirectionalLight3D=p.monde.ambiance.soleil
	soleil.global_basis=source.global_basis
	soleil.light_color=source.light_color.lerp(Color("ffe3a2"),.25*(1.-opt.soir))
	soleil.light_energy=source.light_energy
	soleil.shadow_enabled=source.shadow_enabled
	soleil.directional_shadow_max_distance=source.directional_shadow_max_distance
	soleil.shadow_bias=source.shadow_bias
	soleil.shadow_normal_bias=source.shadow_normal_bias
	for mat:ShaderMaterial in [terre,eau,feuillage,plafond]:
		mat.set_shader_parameter("soir",opt.soir)
	for mat:ShaderMaterial in chutes:
		mat.set_shader_parameter("soir",opt.soir)
		mat.set_shader_parameter("vent",opt.vent)
	for mat:ShaderMaterial in [feuillage,eau]: mat.set_shader_parameter("vent",opt.vent)
	for mat:ShaderMaterial in [terre,feuillage]: mat.set_shader_parameter("qualite",Portees.niveau(opt))
	portee=opt.horizon
	# Pas de rocher, de bateau ou de parapet au-delà des secteurs affichés.
	# La portée de Godot part du centre de la boîte de chaque groupe.
	for enfant in salle.get_children():
		if enfant is GeometryInstance3D and enfant.material_override!=plafond:
			var marge:float=enfant.get_aabb().size.length()*.5
			enfant.visibility_range_end=Portees.fin_visible(portee+marge)
	brise=opt.vent
	detail=Portees.etendre(61.+16.*Portees.niveau(opt),opt)
	if capture:
		clairiere.set_shader_parameter("vent",opt.vent)
		clairiere.set_shader_parameter("soir",opt.soir)
		clairiere.set_shader_parameter("limite",detail)
		for d:Dictionary in actifs.values():
			if d.finesse==2: d.finesse=-1
	plafond.set_shader_parameter("limite",portee)
	plafond.set_shader_parameter("plein_detail",Portees.portee_shader(Portees.detail(opt)))
	plafond.set_shader_parameter("soleil",soleil.global_basis.z)
	var ciel:Environment=p.monde.ambiance.environnement
	climat.ambient_light_color=ciel.ambient_light_color
	climat.ambient_light_energy=ciel.ambient_light_energy
	climat.fog_light_energy=ciel.fog_light_energy
	brume=ciel.fog_light_color
	profondeur=ciel.fog_depth_end
	courbe=ciel.fog_depth_curve
	heure=opt.soir
	vue=Vector3.INF

func _volume(parent:Node3D,modele:Mesh,mat:Material) -> MeshInstance3D:
	var m:=MeshInstance3D.new()
	m.mesh=modele
	m.material_override=mat
	m.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
	parent.add_child(m)
	return m

func _trame(bloc:PackedByteArray,debut:int) -> PackedVector3Array:
	var t:=PackedVector3Array()
	t.resize(TAILLE*TAILLE)
	for i in t.size():
		var k:=debut+i*12
		t[i]=Vector3(bloc.decode_float(k),bloc.decode_float(k+4),bloc.decode_float(k+8))
	return t

func _indices(sommets:PackedVector3Array) -> PackedInt32Array:
	# La trémie orientale remplace quatre cellules de 10 m. Le sol, la
	# collision et le rayon du retour au sol passent par la même ouverture.
	var trappe:=Rect2(3000.,-1490.,20.,20.)
	if not trappe.intersects(Rect2(sommets[0].x,sommets[0].z,PAS,PAS)): return indices
	var selection:=PackedInt32Array()
	for i in range(0,indices.size(),6):
		var q:=sommets[indices[i]]
		if not trappe.has_point(Vector2(q.x,q.z)): selection.append_array(indices.slice(i,i+6))
	return selection

func _lire(cle:int) -> Dictionary:
	var fiche:Array=plan.secteurs.get(str(cle),[])
	if fiche.is_empty(): return {}
	flux.seek(int(fiche[0]))
	var bloc:=flux.get_buffer(int(fiche[1])).decompress(int(fiche[2]),FileAccess.COMPRESSION_DEFLATE)
	if bloc.size()!=int(fiche[2]) or bloc.size()<2*LECTURE:
		push_error("Secteur du 003 illisible · "+str(cle))
		return {}
	var n:=Node3D.new()
	n.name="Bois_%d"%cle
	salle.add_child(n)
	var a:=[]
	a.resize(Mesh.ARRAY_MAX)
	a[Mesh.ARRAY_VERTEX]=_trame(bloc,0)
	a[Mesh.ARRAY_NORMAL]=_trame(bloc,LECTURE)
	a[Mesh.ARRAY_INDEX]=_indices(a[Mesh.ARRAY_VERTEX])
	var sol:=ArrayMesh.new()
	sol.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,a)
	var visible:=_volume(n,sol,terre)
	visible.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	if fiche[3] and capture:
		var lac:=PlaneMesh.new()
		lac.size=Vector2.ONE*PAS
		var nappe:=_volume(n,lac,eau)
		nappe.position=Vector3((cle%41-20)*PAS,1.68,(floori(cle/41.)-20)*PAS)
		nappe.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	var poses:=[]
	var pos:=2*LECTURE
	for i in ESPECES.size():
		var taille:=int(fiche[4+i])*48
		poses.append(bloc.slice(pos,pos+taille).to_float32_array())
		pos+=taille
	lectures+=1
	var d:={"noeud":n,"sol":sol,"poses":poses,"corps":null,"finesse":-1,"bois":null,"troncs":{}}
	actifs[cle]=d
	return d

func _herbier(p:Node) -> void:
	var brut:=FileAccess.get_file_as_bytes("res://monde/herbes_zumfut.bin").decompress(985*985*3,FileAccess.COMPRESSION_DEFLATE)
	if brut.size()!=985*985*3:
		push_error("Sous-bois du 003 absent")
		return
	var hauteur:=Image.create_from_data(985,985,false,Image.FORMAT_RGB8,brut)
	clairiere.shader=preload("res://plateau/taillis_003.gdshader")
	clairiere.set_shader_parameter("relief",ImageTexture.create_from_image(hauteur))
	clairiere.set_shader_parameter("bruit",p.monde.ambiance.bruit)
	for nom in ["chemins","adresses","pas_tuile","emprise"]:
		clairiere.set_shader_parameter(nom,terre.get_shader_parameter(nom))
	var r:=RandomNumberGenerator.new()
	r.seed=81836
	for nom in ["Laiche","Taillis"]:
		var m:=MultiMesh.new()
		m.transform_format=MultiMesh.TRANSFORM_3D
		m.mesh=prototypes[nom]
		m.instance_count=862 if nom=="Laiche" else 156
		for i in m.instance_count:
			var facteur:=r.randf_range(.52,1.53)
			var axes:=Basis(Vector3.UP,r.randf_range(0.,TAU))*Basis.from_scale(Vector3(facteur,facteur*r.randf_range(.53,1.16),facteur))
			var pied:=Vector3(r.randf_range(-20.,20.),0.,r.randf_range(-20.,20.))
			m.set_instance_transform(i,Transform3D(axes,pied))
		m.custom_aabb=AABB(Vector3(-23.,-2.,-23.),Vector3(46.,68.,46.))
		brins.append(m)

func _clairiere(d:Dictionary) -> void:
	# La position et le relief sont calculés dans la matière. Deux petits
	# groupes de brins sont communs à toutes les parcelles de quarante mètres.
	var bas:Vector3=d.sol.get_aabb().position
	for i in 6:
		for j in 6:
			for m in brins:
				var portion:=MultiMeshInstance3D.new()
				portion.multimesh=m
				portion.material_override=clairiere
				portion.position=Vector3(bas.x+20.+40.*i,0.,bas.z+20.+40.*j)
				portion.rotation.y=float((i+2*j)%4)*PI*.5
				portion.visibility_range_end=Portees.fin_visible(detail+55.)
				portion.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
				portion.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
				d.bois.add_child(portion)

func _bois(d:Dictionary,finesse:int) -> void:
	if not capture or d.finesse==finesse: return
	if d.bois:
		d.noeud.remove_child(d.bois)
		d.bois.queue_free()
	d.finesse=finesse
	d.bois=Node3D.new()
	d.noeud.add_child(d.bois)
	if finesse==2: _clairiere(d)
	for i in ESPECES.size():
		var positions:PackedFloat32Array=d.poses[i]
		if positions.is_empty() or (i>2 and finesse==0): continue
		var nom:String=ESPECES[i]+str(finesse)
		if not prototypes.has(nom): continue
		var m:=MultiMesh.new()
		m.transform_format=MultiMesh.TRANSFORM_3D
		m.mesh=prototypes[nom]
		m.instance_count=positions.size()/12
		m.buffer=positions
		var lot:=MultiMeshInstance3D.new()
		lot.multimesh=m
		lot.material_override=feuillage
		if finesse==0: lot.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		d.bois.add_child(lot)

func _contacts(d:Dictionary,a:Vector3,b:Vector3) -> void:
	if not d.corps:
		var corps:=StaticBody3D.new()
		corps.collision_layer=couche
		corps.collision_mask=0
		var relief:=CollisionShape3D.new()
		var forme:=ConcavePolygonShape3D.new()
		forme.set_faces(d.sol.get_faces())
		relief.shape=forme
		corps.add_child(relief)
		d.noeud.add_child(corps)
		d.corps=corps
		nb_appuis+=1
	# Les contacts des fûts et des blocs suivent le regard et le pied.
	var gardes:={}
	for i in 4:
		var t:PackedFloat32Array=d.poses[i]
		for k in range(0,t.size(),12):
			var q:=Vector3(t[k+3],t[k+7],t[k+11])
			var da:=Vector2(q.x-a.x,q.z-a.z)
			var db:=Vector2(q.x-b.x,q.z-b.z)
			if minf(da.length_squared(),db.length_squared())>32.*32.: continue
			var cle:=k*4+i
			gardes[cle]=true
			if d.troncs.has(cle): continue
			var f:=CylinderShape3D.new()
			f.radius=Vector2(t[k],t[k+2]).length()*(.79 if i==3 else .61)
			f.height=t[k+5]*(1.62 if i==3 else 15.)+.78
			var obstacle:=CollisionShape3D.new()
			obstacle.shape=f
			obstacle.position=q+Vector3.UP*(f.height*.5-.78)
			d.corps.add_child(obstacle)
			d.troncs[cle]=obstacle
	for cle:int in d.troncs.keys():
		if gardes.has(cle): continue
		d.corps.remove_child(d.troncs[cle])
		d.troncs[cle].queue_free()
		d.troncs.erase(cle)

func _retirer_appuis(d:Dictionary) -> void:
	if not d.corps: return
	d.noeud.remove_child(d.corps)
	d.corps.queue_free()
	d.corps=null
	d.troncs.clear()
	nb_appuis-=1

func _autour(q:Vector3,rayon:float,cibles:Dictionary) -> void:
	var point:=Vector2(q.x,q.z)
	var i0:=maxi(0,floori((q.x-rayon+RAYON)/PAS))
	var i1:=mini(40,floori((q.x+rayon+RAYON)/PAS))
	var j0:=maxi(0,floori((q.z-rayon+RAYON)/PAS))
	var j1:=mini(40,floori((q.z+rayon+RAYON)/PAS))
	for j in range(j0,j1+1):
		for i in range(i0,i1+1):
			var bas:=Vector2(i*PAS-RAYON,j*PAS-RAYON)
			var dist:=point.distance_to(point.clamp(bas,bas+Vector2.ONE*PAS))
			if dist<=rayon:
				var cle:=j*41+i
				cibles[cle]=minf(dist,cibles.get(cle,INF))

func suivre(oeil:Vector3,pied:Vector3,force:=false) -> void:
	if ailes:
		var t:=Time.get_ticks_msec()
		if horloge:
			rotation=fposmod(rotation+.000314*brise*minf(125.,t-horloge),TAU)
			ailes.rotation.z=rotation
		horloge=t
	var brume_sud:=smoothstep(2190.,2810.,oeil.z)*(1.-smoothstep(3580.,4140.,oeil.z))
	var faille:=(1.-smoothstep(.0,4.7,2060.-oeil.x))*(1.-smoothstep(45.,87.,Vector2(oeil.x-2096.,oeil.z-2920.).length()))
	brume_sud*=1.-faille
	climat.fog_light_color=brume.lerp(Color("abcfc0"),.41*brume_sud)
	climat.fog_depth_curve=lerpf(courbe,.72,brume_sud*.82)
	climat.fog_depth_end=minf(profondeur,lerpf(profondeur,235.,brume_sud*.95))
	if not force and vue.distance_squared_to(oeil)<100. and marche.distance_squared_to(pied)<100.: return
	vue=oeil
	marche=pied
	var proches:={}
	_autour(oeil,minf(portee+44.,12000.) if capture else 44.,proches)
	_autour(pied,44.,proches)
	for cle:int in proches:
		var d:Dictionary=actifs[cle] if actifs.has(cle) else _lire(cle)
		if d.is_empty(): continue
		var distance:float=proches[cle]
		if distance<43.: _contacts(d,oeil,pied)
		elif distance>70.: _retirer_appuis(d)
		if capture: _bois(d,2 if distance<detail else (1 if distance<maxf(305.,detail) else 0))
	for cle:int in actifs.keys():
		if proches.has(cle): continue
		var d:Dictionary=actifs[cle]
		_retirer_appuis(d)
		salle.remove_child(d.noeud)
		d.noeud.queue_free()
		actifs.erase(cle)
