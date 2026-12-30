extends RefCounted
## Garder la parallaxe de la cour depuis le bâtiment. Les voisins de la rue sont
## des occurrences graphiques, les solides du plateau restent sous sa responsabilité.

const Arbres=preload("res://plateau/arbres_logis.gd")
const FACADE:=preload("res://plateau/vue_depuis_logis.gdshader")
const EAU:=preload("res://plateau/eau_logis.gdshader")
const CLE:=&"matieres_logis_001"

static func _poser(p:Node3D,maillage:Mesh,mat:ShaderMaterial,pose:Transform3D,nom:String) -> MeshInstance3D:
	var objet:=MeshInstance3D.new()
	objet.mesh=maillage
	objet.material_override=mat
	objet.name=nom
	objet.transform=pose
	objet.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
	objet.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	p.salle.add_child(objet)
	return objet

static func _pose(f:Array) -> Transform3D:
	return Transform3D(Vector3(f[0],f[4],f[8]),Vector3(f[1],f[5],f[9]),Vector3(f[2],f[6],f[10]),Vector3(f[3],f[7],f[11]))

static func _poser_quartier(p:Node3D,mesh:Mesh,mat:ShaderMaterial,nom:String,poses:Array,vers_piece:Transform3D,etendu:bool) -> void:
	# La loge vitrée embrasse plusieurs rues. Un MultiMesh par modèle et cellule
	# garde le tri de visibilité, sans créer un nœud par maison dans le lointain.
	var cellules:Dictionary={}
	for f:Array in poses:
		var geste:=vers_piece*_pose(f)
		if not etendu or poses.size()<4:
			_poser(p,mesh,mat,geste,nom)
			continue
		var c:=Vector2i(floori(geste.origin.x/182.),floori(geste.origin.z/182.))
		if not cellules.has(c): cellules[c]=[]
		cellules[c].append(geste)
	for c:Vector2i in cellules:
		var groupe:Array=cellules[c]
		if groupe.size()==1:
			_poser(p,mesh,mat,groupe[0],nom)
			continue
		var lot:=MultiMesh.new()
		lot.transform_format=MultiMesh.TRANSFORM_3D
		lot.mesh=mesh
		lot.instance_count=groupe.size()
		for i in groupe.size(): lot.set_instance_transform(i,groupe[i])
		var objet:=MultiMeshInstance3D.new()
		objet.multimesh=lot
		objet.material_override=mat
		objet.name=nom+"_%d_%d"%[c.x,c.y]
		objet.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
		objet.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		p.salle.add_child(objet)

static func _vue(p:Node3D,mat:ShaderMaterial,mats:Dictionary) -> void:
	var d:Dictionary=p.plan
	var cour:Dictionary=d.abords
	# Une cour dallée peut dépasser du côté intérieur, même si sa pose est exacte.
	var bord:=Rect2(Vector2.ZERO,Vector2.ZERO)
	for sol:Array in d.pieces:
		if sol.size()>4 and absf(sol[4])>.15:continue
		var taille:=Vector2(sol[2],sol[3])
		bord=bord.merge(Rect2(Vector2(sol[0],sol[1])-taille*.5,taille))
	mat.set_shader_parameter("emprise",Vector4(bord.position.x,bord.position.y,bord.end.x,bord.end.y))
	mat.set_shader_parameter("plancher",float(cour.get("plancher",0.0)))
	var rue:=Vector3(d.seuil[0],cour.sol,d.seuil[1])
	var base:=Basis(Vector3.UP,atan2(d.dehors[0],d.dehors[1]))
	var vers_piece:=Transform3D(base,rue).affine_inverse()
	var ombres:=PackedVector4Array()
	for f:Array in cour.get("ombres",[]):
		ombres.append(Vector4(f[0]-rue.x,f[1]-rue.z,f[2],f[3]))
	if ombres.size()>8:push_error("Trop de portées pour la vue depuis "+p.site)
	mat.set_shader_parameter("portees",mini(ombres.size(),8))
	ombres.resize(8)
	mat.set_shader_parameter("ombres",ombres)
	mat.set_shader_parameter("repere",Vector2(base.x.x,base.x.z))
	if cour.has("arbres"): Arbres.monter(p,mat,rue,vers_piece,cour.arbres,mats)
	for cle:String in cour.lots:
		var attendus:Dictionary=cour.lots[cle]
		var vus:Dictionary={}
		var ressource:PackedScene=load("res://art/"+cle+".glb")
		if ressource==null:
			push_error("Abords absents · "+cle)
			continue
		# Seul le maillage demandé est conservé. Pas de deuxième secteur, ni de corps physique.
		var etat:=ressource.get_state()
		var moulin:bool=cle=="bati-vallee" and p.plan.has("moulin")
		var ailes:Mesh
		for i in etat.get_node_count():
			var nom:=String(etat.get_node_name(i))
			var roue:bool=moulin and nom=="Ailes_0"
			if not roue and not attendus.has(nom): continue
			for k in etat.get_node_property_count(i):
				if etat.get_node_property_name(i,k)!=&"mesh": continue
				var mesh:Mesh=etat.get_node_property_value(i,k)
				if mesh==null: break
				if roue:
					ailes=mesh
					break
				_poser_quartier(p,mesh,mat,nom,attendus[nom],vers_piece,cour.get("panorama",false))
				vus[nom]=true
				break
		if moulin:
			for nom:String in cour.voiles:
				if ailes==null:
					push_error("Ailes absentes dans la vallée")
					continue
				for f:Array in cour.voiles[nom]:
					var voisin:=_poser(p,ailes,mat,Transform3D.IDENTITY,"Ailes"+nom)
					p.salle.get_node("Entrainement").voiles(voisin,vers_piece*_pose(f),f[3],nom)
		for nom:String in attendus:
			if not vus.has(nom):push_error("Vue depuis "+p.site+" · pièce absente "+nom)

static func monter(p:Node3D,uniques:Dictionary) -> void:
	var mats:Dictionary={}
	for nom:String in uniques.keys():
		var eau:=nom.begins_with("EauLogis")
		if not eau and not nom.begins_with("Perspective"): continue
		var cle:="bain" if eau else "vue"
		if not mats.has(cle):
			var mat:=ShaderMaterial.new()
			mat.shader=EAU if eau else FACADE
			mat.set_shader_parameter("bruit",p.surface.get_shader_parameter("bruit"))
			mat.set_shader_parameter("origine_piece",p.salle.position)
			if eau:
				var q:Array=p.plan.eau
				mat.set_shader_parameter("arrivee",Vector2(q[0],q[1]))
			mats[cle]=mat
		_poser(p,uniques[nom],mats[cle],Transform3D.IDENTITY,nom)
		uniques.erase(nom)
	if p.plan.has("abords"):
		if mats.has("vue"): _vue(p,mats.vue,mats)
		else: push_error("Perspective absente · "+p.site)
	if not mats.is_empty():p.salle.set_meta(CLE,mats)

static func contact(mat:ShaderMaterial,empreinte:Dictionary) -> void:
	var w:=int(empreinte.taille[0])
	var h:=int(empreinte.taille[1])
	var sols:Array=empreinte.sols
	var n:=sols.size()
	if w>512 or w<8 or h>512 or h<8 or n<1 or n>8:
		push_error("Dimensions des contacts invalides")
		return
	var touches:=Marshalls.base64_to_raw(empreinte.r8).decompress(w*h*n,FileAccess.COMPRESSION_DEFLATE)
	if touches.size()!=w*h*n:
		push_error("Champ des contacts incomplet")
		return
	var plans:=Vector4(-100.,-100.,-100.,-100.)
	var hauts:=plans
	for i in n:
		if i<4: plans[i]=sols[i]
		else: hauts[i-4]=sols[i]
	var b:Array=empreinte.borne
	var image:=Image.create_from_data(w,h*n,false,Image.FORMAT_R8,touches)
	mat.set_shader_parameter("masque_contact",ImageTexture.create_from_image(image))
	mat.set_shader_parameter("niveaux_contact",plans)
	mat.set_shader_parameter("niveaux_contact_hauts",hauts)
	mat.set_shader_parameter("borne_contact",Vector4(b[0],b[1],b[2],b[3]))
	mat.set_shader_parameter("couches_contact",n)

static func ciel(e:Environment) -> void:
	var atmosphere:=ProceduralSkyMaterial.new()
	atmosphere.sky_top_color=Color("4986ac")
	atmosphere.sky_horizon_color=Color("f2e3bc")
	atmosphere.sky_curve=.334
	atmosphere.ground_horizon_color=Color("ece1ad")
	atmosphere.ground_bottom_color=Color("899157")
	e.sky=Sky.new()
	e.sky.sky_material=atmosphere
	e.background_mode=Environment.BG_SKY

static func regler(p:Node3D,e:Environment,qualite:int,soir:float) -> void:
	if not p.salle or not p.salle.has_meta(CLE):return
	var mats:Dictionary=p.salle.get_meta(CLE)
	for mat:ShaderMaterial in mats.values():
		mat.set_shader_parameter("soir",soir)
		mat.set_shader_parameter("qualite",qualite)
	# Ciel de la rue déjà en mémoire. Le cap du seuil ramène le ciel dans le repère du lieu.
	# La vérification hors monde conserve son ciel procédural, sans charger le jeu.
	if p.monde!=null and p.plan.get("abords",{}).get("panorama",false):
		e.sky=p.monde.ambiance.environnement.sky
		e.sky_rotation=Vector3(0.,-atan2(p.plan.dehors[0],p.plan.dehors[1]),0.)
		return
	if e.sky!=null:
		var ciel_piece:ProceduralSkyMaterial=e.sky.sky_material
		ciel_piece.sky_top_color=Color("568cba").lerp(Color("242545"),soir)
		ciel_piece.sky_horizon_color=Color("f2e5c4").lerp(Color("e1926e"),soir)
		ciel_piece.sky_energy_multiplier=1.48-1.071*soir
		if p.plan.ambiance in ["auberge","boutique"]:
			ciel_piece.sky_curve=.235
			ciel_piece.sky_horizon_color=Color("cbe4ea").lerp(Color("f4a66e"),soir)
			ciel_piece.sky_energy_multiplier=.813-.476*soir
		ciel_piece.ground_horizon_color=ciel_piece.sky_horizon_color
