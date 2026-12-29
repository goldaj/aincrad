extends RefCounted
## Ressources du deuxième plateau. Une seule vallée est active à la fois.
const Portees=preload("res://rendu/portees.gd")
const Sol=preload("res://plateau/urbus.gdshader")
const FALAISE=201
const PLACE=202
const HERBES=203
const CARREFOUR=204
const SAVANE=205
const VALLON=206
const PONT=207
const CREUX=208
const FOSSILES=209
const BOUCLES=210
const MAROME=211
const FILON=212
const FOURCHE=213
const REMONTEE=214
const MESA=215
const DEFILE=216
const TRAVERSE=217
const LISIERE=218
const PORTE_BOIS=219
const TARAN=220
const ROSACE=221
const PARVIS=222
const ROSEAUX=223
const PONTON=224
const CASCADE=225
const SPIRE=226
const SOURCES=227
const SAILLIE=228
const LEVRE=229
const VERGER=230
const SPIRALE=231
const REFUGE=232
const CLOCHER=233
const CORNICHE=234
const PIGEONNIER=235
const CARRIERE=236
const AIGUILLES=237
const CITERNE=238
const PUITS=239
const AQUEDUC=240
const SELLE=241
const OCRES=242
const ARC=243
const REBORD=244
const CHUTES=245
const COL=246
const RAMPE=247
const GROTTE=248
const POINTS={FALAISE:"Porte de la falaise",PLACE:"Arche d’Urbus",HERBES:"Hautes herbes",CARREFOUR:"Carrefour des pâtures",SAVANE:"Savane de l’ouest",VALLON:"Vallon des deux roches",PONT:"Pont naturel",CREUX:"Creux aux arbustes",FOSSILES:"Piste des fossiles",BOUCLES:"Porte est",MAROME:"Place de Marome",FILON:"Filon de Marome",FOURCHE:"Fourche des prairies",REMONTEE:"Haut du ravin",MESA:"Mesa d’observation",DEFILE:"Entrée du défilé",TRAVERSE:"Coude de pierre",LISIERE:"Éclaircie des cornes",PORTE_BOIS:"Porte du bois",TARAN:"Place de Taran",ROSACE:"Rosace de la forêt",PARVIS:"Parvis de la tour",ROSEAUX:"Grands roseaux",PONTON:"Ponton nord",CASCADE:"Filets d’argent",SPIRE:"Spire orientale",SOURCES:"Sentier des sources",SAILLIE:"Grand balcon",LEVRE:"Lèvre de l’est",VERGER:"Verger du levant",SPIRALE:"Banc de fossiles",REFUGE:"Sente du refuge",CLOCHER:"Toit des clochettes",CORNICHE:"Corniche claire",PIGEONNIER:"Pigeonnier",CARRIERE:"Carrière de grès",AIGUILLES:"Aiguilles de grès",CITERNE:"Citerne des sables",PUITS:"Puits de pierre",AQUEDUC:"Aqueduc de l’oued",SELLE:"Selle des tables",OCRES:"Trois ocres",ARC:"Arche du couchant",REBORD:"Vers le bord",CHUTES:"Chutes sèches",COL:"Col des clochettes",RAMPE:"Rampe du midi",GROTTE:"Grotte du courant"}
const PISTES={HERBES:"herbes",CARREFOUR:"croix",SAVANE:"vallon",VALLON:"desert",PONT:"pont",CREUX:"liaison",FOSSILES:"falun",BOUCLES:"dorsale",MAROME:"bazar",FILON:"mine",FOURCHE:"bassin",REMONTEE:"couloir",MESA:"mesa",DEFILE:"defile",TRAVERSE:"traverse",LISIERE:"paves",PORTE_BOIS:"taran",TARAN:"t-est",ROSACE:"bambou",PARVIS:"corne",ROSEAUX:"roseaux",PONTON:"brume",CASCADE:"cascade",SPIRE:"flanc",SOURCES:"sources",SAILLIE:"saillie",LEVRE:"levre",VERGER:"rouge",SPIRALE:"fossiles",REFUGE:"refuge",CLOCHER:"clocher",CORNICHE:"corniche",PIGEONNIER:"pigeonnier",CARRIERE:"carriere",AIGUILLES:"aiguilles",CITERNE:"citerne",PUITS:"puits",AQUEDUC:"aqueduc",SELLE:"selle",OCRES:"vasques",ARC:"arc",REBORD:"rebord",CHUTES:"falaises",COL:"clochettes",RAMPE:"rampe",GROTTE:"grotte"}
var tour:MeshInstance3D
var contour:=PackedVector2Array()
var departs:Dictionary
var prairie:=ShaderMaterial.new()
var mare:=ShaderMaterial.new()
var gours:Dictionary[String,ShaderMaterial]={}
var roseaux:ShaderMaterial
var gres:=ShaderMaterial.new()
var feuilles:=ShaderMaterial.new()
var plafond:=ShaderMaterial.new()
var lueur:=ShaderMaterial.new()
var fanaux:Array[OmniLight3D]=[]
var filet:=AudioStreamPlayer3D.new()
var ressauts:Array[AudioStreamPlayer3D]=[]
var cloches:Array[AudioStreamPlayer3D]=[]
var crepuscule:=false
var sonnee:=false
var attente:=-1
var reponse:=-1
var soleil:DirectionalLight3D
const PAS:=4.
const TAILLE:=128
var curseur:=0
var echeance:Array[Array]=[]
var couvert:Array[Array]=[]
var vue:=Vector3.INF
var portee:=0.
var detail:=0.
var herbes:=0.
var lianes:=0.
enum Portee { HORIZON, HERBE, ARBRE, LIANE }

# La maille de 32 m décide toujours de chaque passage de l'herbe au
# chaume distant. Seules les pailles déjà sélectionnées sont regroupées.
class Champ:
	var dessin:MultiMeshInstance3D
	var modele:Mesh
	var parcelles:Array[Array]=[]
	func poses_actives() -> Array:
		var poses:Array=[]
		for parcelle:Array in parcelles:
			if parcelle[2]: poses.append_array(parcelle[1])
		return poses

var champs:Array[Champ]=[]

func construire(p:Node) -> void:
	prairie.shader=Sol
	roseaux=p.surface.duplicate()
	# Partager le bruit des nuages. Le mode choisit surface, chute ou écume.
	for nom:String in ["GoursEau","FiletsArgent","EcumeArgent","CourantMesa"]:
		var nappe:=ShaderMaterial.new()
		nappe.shader=preload("res://plateau/craie_002.gdshader")
		nappe.set_shader_parameter("bruit",p.monde.ambiance.bruit)
		nappe.set_shader_parameter("mode_eau",gours.size())
		gours[nom]=nappe
	mare.shader=preload("res://plateau/mare_002.gdshader")
	mare.set_shader_parameter("bruit",p.monde.ambiance.bruit)
	gres.shader=preload("res://plateau/gres_urbus.gdshader")
	gres.set_shader_parameter("bruit",p.monde.ambiance.bruit)
	departs=p.plan.departs
	for a:Array in p.plan.contour: contour.append(Vector2(a[0],a[1]))
	for i in 3:
		var s:Array=p.plan.rayons[i]
		prairie.set_shader_parameter(["croix","ravin","marome"][i],Vector4(s[0],s[1],s[2],s[3]))
	var abords:Dictionary=p.plan.abords
	prairie.set_shader_parameter("source",Vector2(abords.abreuvoir[0],abords.abreuvoir[1]))
	# Reprendre le son de bassin de la promenade, en source ponctuelle.
	# La vallée et les galeries gardent leurs propres ambiances.
	filet.stream=p.jeu.son.fontaine.stream
	filet.position=Vector3(abords.abreuvoir[0],p.plan.pistes.croix[-1][2]+.67,abords.abreuvoir[1])
	filet.max_distance=13.
	filet.unit_size=1.6
	filet.volume_db=-9.
	filet.panning_strength=.72
	p.salle.add_child(filet)
	# Le ruissellement des dalles est plus bas et plus diffus en amont.
	# Distinguer sa direction de celle de l'écume au pied des chutes.
	for i in 2:
		var chute:=AudioStreamPlayer3D.new()
		chute.stream=filet.stream
		chute.position=Vector3(3886.,5.09,6109.) if not i else Vector3(3885.,9.2,6094.4)
		chute.max_distance=38. if not i else 54.
		chute.unit_size=5.1 if not i else 8.6
		chute.volume_db=-6.4 if not i else -7.9
		chute.max_db=-5.4
		chute.panning_strength=.72
		chute.pitch_scale=1.09 if not i else .76
		p.salle.add_child(chute)
		ressauts.append(chute)
	# L009 évoque des cloches lentes au crépuscule. La source est placée
	# dans la bouche de chaque cloche dessinée sur la façade occidentale.
	for t:Array in p.plan.cloches:
		var son:=AudioStreamPlayer3D.new()
		son.stream=p.jeu.son.cloche.stream
		son.position=Vector3(t[0],t[1],t[2])
		son.unit_size=28.
		son.max_distance=143.
		son.volume_db=-8.1 if cloches.is_empty() else -9.4
		son.max_db=-5.7
		son.panning_strength=.72
		p.salle.add_child(son)
		cloches.append(son)
	var l:Dictionary=p.plan.largeurs
	prairie.set_shader_parameter("largeurs",Vector4(l.croix,l.ravin,l.marome,l.herbes))
	prairie.set_shader_parameter("ouest",Vector2(l.vallon,l.desert))
	var lignes:=FileAccess.get_file_as_bytes("res://monde/chemins_urbus.bin")
	# Index de tuiles en RG8, puis champ R8 avec un texel de recouvrement.
	if lignes.size()<32 or lignes.slice(0,4).get_string_from_ascii()!="CV02":
		push_error("Champ des chemins du 002 absent ou invalide")
		return
	var taille:=Vector2i(lignes.decode_u32(12),lignes.decode_u32(16))
	var cote:=lignes.decode_u32(20)
	var page:=Vector2i(lignes.decode_u32(24),lignes.decode_u32(28))*(cote+2)
	var grille:=Vector2i(ceili(float(taille.x)/cote),ceili(float(taille.y)/cote))
	var debut:=32+2*grille.x*grille.y
	var adresses:=Image.create_from_data(grille.x,grille.y,false,Image.FORMAT_RG8,lignes.slice(32,debut))
	var carte:=Image.create_from_data(page.x,page.y,false,Image.FORMAT_R8,
		lignes.slice(debut).decompress(page.x*page.y,FileAccess.COMPRESSION_DEFLATE))
	prairie.set_shader_parameter("adresses",ImageTexture.create_from_image(adresses))
	prairie.set_shader_parameter("pas_tuile",float(cote))
	prairie.set_shader_parameter("chemins",ImageTexture.create_from_image(carte))
	prairie.set_shader_parameter("emprise",Vector4(lignes.decode_s32(4),lignes.decode_s32(8),taille.x*.5,taille.y*.5))
	prairie.set_shader_parameter("midi",Vector3(l.pont,l.creux,l.liaison))
	feuilles.shader=preload("res://plateau/feuillage_urbus.gdshader")
	feuilles.set_shader_parameter("bruit",p.monde.ambiance.bruit)
	prairie.set_shader_parameter("bruit",p.monde.ambiance.bruit)
	for cle:String in p.MAT.PLANS.values():
		prairie.set_shader_parameter(cle,p.monde.terre.get_shader_parameter(cle))
		gres.set_shader_parameter(cle,p.monde.terre.get_shader_parameter(cle))
		feuilles.set_shader_parameter(cle,p.monde.terre.get_shader_parameter(cle))
	var voute:=MeshInstance3D.new()
	var nappe:=PlaneMesh.new()
	nappe.size=Vector2.ONE*10006.
	nappe.subdivide_depth=255
	nappe.subdivide_width=255
	voute.mesh=nappe
	voute.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	voute.position=Vector3.UP*100.-p.salle.position
	voute.extra_cull_margin=16.
	plafond.shader=preload("res://plateau/plafond.gdshader")
	plafond.set_shader_parameter("bruit",p.monde.ambiance.bruit)
	plafond.set_shader_parameter("centre_plateau",Vector2.ZERO)
	plafond.set_shader_parameter("rayon_plafond",4920.)
	plafond.set_shader_parameter("axe_tour",Vector2(p.salle.position.x+2320.,p.salle.position.z+8220.))
	voute.material_override=plafond
	p.salle.add_child(voute)
	var repere:=MeshInstance3D.new()
	var voile:=QuadMesh.new()
	voile.size=Vector2(23.,92.)
	repere.position=Vector3.UP*46.
	repere.mesh=voile
	repere.extra_cull_margin=14.
	repere.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	lueur.shader=preload("res://plateau/lueur_urbus.gdshader")
	repere.material_override=lueur
	p.salle.add_child(repere)
	soleil=DirectionalLight3D.new()
	p.salle.add_child(soleil)
	p.joueur.camera.environment=p.monde.ambiance.environnement.duplicate()
	p.joueur.mobile.environment=p.joueur.camera.environment
	# Regrouper les silhouettes par zone. La banque de proximité n'est
	# utilisée que pour les bouquets effectivement visibles du promeneur.
	if p.get_viewport().use_occlusion_culling:
		for t:Array in p.plan.masques:
			var volume:=BoxOccluder3D.new()
			volume.size=Vector3(t[4],t[5],t[6])
			var mur:=OccluderInstance3D.new()
			mur.occluder=volume
			mur.position=Vector3(t[0],t[1],t[2])
			mur.rotation.y=-t[3]
			p.salle.add_child(mur)
	for t:Array in p.plan.lampes_bois+p.plan.mare.lampes:
		var lampe:OmniLight3D=p._foyer("ffc781",6.5,0.)
		lampe.position=Vector3(t[0],t[1],t[2])
		fanaux.append(lampe)
	var b:Dictionary=p.banques.quartiers
	for nom:String in p.plan.motifs:
		var lots:={}
		var chaumes:={}
		var arbre:=nom.begins_with("Bosquet")
		var liane:=nom.begins_with("Retombee")
		var chaume:=nom.begins_with("Chaume")
		var pres:=nom.begins_with("Herbes") or nom.begins_with("Gres") or chaume
		var pas:=32. if chaume else (52. if liane or pres else 72.)
		# Une façade par maison peut occulter la rue suivante. Un lot
		# trop large emmène aussi les toits cachés derrière le visiteur.
		if nom.begins_with("Maison") or nom.begins_with("Marche"): pas=24.
		var feuillage:=arbre or nom.begins_with("Herbes") or liane or chaume
		for t:Array in p.plan.motifs[nom]:
			if nom=="Fanal":
				var lanterne:OmniLight3D=p._foyer("ffa459",6.646,0.)
				lanterne.position=Vector3(t[0],t[1]+2.943*t[5],t[2])
				if t[2]>7700.: lanterne.omni_range=13.7
				fanaux.append(lanterne)
			# Petits lots sur les versants, où les paquets de lianes se
			# superposent dans trois étages de roche. L'indice 0 reste
			# réservé à la grille courante de la vallée. Les portées et
			# le nombre de plants de chaque espèce ne changent pas.
			var pas_local:=pas
			var strate:=0
			if (arbre or liane or pres) and t[0]>765. and t[2]<-309.:
				pas_local=16. if liane else (20. if arbre else 26.)
				strate=1+floori(maxf(0.,t[1])/27.) if liane else 1
			elif (arbre or pres) and ((t[0]<-138. and absf(t[2]-56.)<212.) or (t[2]>159. and absf(t[0])<246.)):
				pas_local=36. if arbre else 32.
				strate=1
			var cellule:=Vector3i(floori(t[0]/pas_local),strate,floori(t[2]/pas_local))
			if not lots.has(cellule): lots[cellule]=[]
			var axes:=Basis(Vector3.UP,-t[3])*Basis.from_scale(Vector3(t[4],t[5],t[6]))
			lots[cellule].append(Transform3D(axes,Vector3(t[0],t[1],t[2])))
		var enduit:bool=nom.begins_with("Maison") or nom.begins_with("Echoppe") or nom.begins_with("Marche")
		for c:Vector3i in lots:
			var mat:Material=p.monde.enduit if enduit else (feuilles if feuillage else p.surface)
			var dynamique:=arbre or liane or pres
			var plein:=_placer(p.salle,lots[c],b[nom],mat,dynamique)
			var modele:Mesh
			var loin:MultiMeshInstance3D
			var parcelle:Array=[]
			var limites:=plein.custom_aabb
			var type:=Portee.HORIZON
			if arbre or liane:
				var distant:=nom.replace("Bosquet","Cime") if arbre else nom.replace("Retombee","Liane")
				modele=b[distant]
				loin=_placer(p.salle,lots[c],modele,feuilles,true)
				type=Portee.ARBRE if arbre else Portee.LIANE
			elif pres:
				type=Portee.HERBE
				if chaume:
					modele=b[nom.replace("Chaume","Paille")]
					var zone:=Vector2i(floori(c.x/3.),floori(c.z/3.))
					var boite:=_limites(lots[c],modele)
					limites=limites.merge(boite)
					if not chaumes.has(zone):
						chaumes[zone]=champs.size()
						var neuf:=Champ.new()
						neuf.dessin=_placer(p.salle,lots[c],modele,feuilles,true)
						neuf.dessin.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
						neuf.dessin.visible=false
						neuf.modele=modele
						champs.append(neuf)
					var champ:=champs[chaumes[zone]]
					champ.dessin.custom_aabb=champ.dessin.custom_aabb.merge(boite)
					parcelle=[chaumes[zone],lots[c],false]
					champ.parcelles.append(parcelle)
			plein.visible=false
			if loin:
				loin.visible=false
				limites=limites.merge(loin.custom_aabb)
			couvert.append([limites.position,limites.end,plein,loin,type,[lots[c],b[nom],modele] if dynamique else [],chaume,parcelle])

func poser_volee(corps:StaticBody3D,plan_incline:Mesh) -> void:
	# La rive haute et la rive basse de chaque volée sont parallèles à Z.
	# La boîte pleine se trouve entièrement sous le rectangle de Blender.
	# Sa face haute assure un appui continu sur toute la pente.
	var cadre:=plan_incline.get_aabb()
	var coin:=plan_incline.get_faces()[0]-cadre.get_center()
	var pente:=Vector3(cadre.size.x,signf(coin.x*coin.y)*cadre.size.y,0.)
	var u:=pente.normalized()
	var n:=Vector3.BACK.cross(u)
	var support:=BoxShape3D.new()
	support.size=Vector3(pente.length(),.14,cadre.size.z)
	var volume:=CollisionShape3D.new()
	volume.shape=support
	volume.transform=Transform3D(Basis(u,n,Vector3.BACK),cadre.get_center()-n*.07)
	corps.add_child(volume)

func _exemplaires(poses:Array,mesh:Mesh) -> MultiMesh:
	var mm:=MultiMesh.new()
	mm.transform_format=MultiMesh.TRANSFORM_3D
	mm.mesh=mesh
	mm.instance_count=poses.size()
	for i in poses.size(): mm.set_instance_transform(i,poses[i])
	return mm

func _limites(poses:Array,mesh:Mesh) -> AABB:
	var gabarit:=mesh.get_aabb()
	var limites:AABB=poses[0]*gabarit
	for pose:Transform3D in poses: limites=limites.merge(pose*gabarit)
	return limites.grow(.20)

func _placer(parent:Node3D,poses:Array,mesh:Mesh,mat:Material,differe:=false) -> MultiMeshInstance3D:
	var m:=MultiMeshInstance3D.new()
	if not differe: m.multimesh=_exemplaires(poses,mesh)
	m.custom_aabb=_limites(poses,mesh)
	m.material_override=mat
	m.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
	parent.add_child(m)
	return m

func regler(p:Node,opt:Dictionary) -> void:
	var src:DirectionalLight3D=p.monde.ambiance.soleil
	soleil.global_basis=src.global_basis
	soleil.light_color=src.light_color
	soleil.light_energy=src.light_energy
	soleil.shadow_enabled=src.shadow_enabled
	soleil.directional_shadow_max_distance=src.directional_shadow_max_distance
	soleil.shadow_bias=src.shadow_bias
	soleil.shadow_normal_bias=src.shadow_normal_bias
	prairie.set_shader_parameter("qualite",Portees.niveau(opt))
	gres.set_shader_parameter("qualite",Portees.niveau(opt))
	for nappe:ShaderMaterial in gours.values():
		nappe.set_shader_parameter("soir",opt.soir)
		nappe.set_shader_parameter("vent",opt.vent)
	mare.set_shader_parameter("soir",opt.soir)
	mare.set_shader_parameter("vent",opt.vent)
	roseaux.set_shader_parameter("vent_roseaux",opt.vent)
	roseaux.set_shader_parameter("qualite",Portees.niveau(opt))
	roseaux.set_shader_parameter("soir",opt.soir)
	feuilles.set_shader_parameter("qualite",Portees.niveau(opt))
	feuilles.set_shader_parameter("vent",opt.vent)
	feuilles.set_shader_parameter("soir",opt.soir)
	prairie.set_shader_parameter("soir_taran",opt.soir)
	crepuscule=opt.soir>.42
	if not crepuscule:
		attente=-1
		reponse=-1
		sonnee=false
		for son in cloches: son.stop()
	portee=opt.horizon
	plafond.set_shader_parameter("limite",portee)
	lueur.set_shader_parameter("portee",portee)
	lueur.set_shader_parameter("soir",opt.soir)
	for lanterne in fanaux:
		lanterne.light_energy=(2.1 if lanterne.position.x>1400. and lanterne.position.z>7700. else (4.34 if lanterne.position.z>7700. else 2.381))*opt.soir
		lanterne.distance_fade_enabled=true
		lanterne.distance_fade_begin=42.
		lanterne.distance_fade_length=16.
		lanterne.visible=opt.soir>.015
	plafond.set_shader_parameter("plein_detail",Portees.portee_shader(Portees.detail(opt)))
	plafond.set_shader_parameter("soleil",soleil.global_basis.z)
	plafond.set_shader_parameter("soir",opt.soir)
	detail=Portees.etendre(69.+17.*Portees.niveau(opt),opt)
	herbes=Portees.etendre(49.+13.*Portees.niveau(opt),opt)
	lianes=Portees.etendre(46.+12.*Portees.niveau(opt),opt)
	var ciel:Environment=p.joueur.camera.environment
	var source:Environment=p.monde.ambiance.environnement
	ciel.ambient_light_color=source.ambient_light_color
	ciel.ambient_light_energy=source.ambient_light_energy
	ciel.fog_depth_end=source.fog_depth_end
	ciel.fog_light_color=source.fog_light_color
	ciel.fog_light_energy=source.fog_light_energy
	climat=ciel
	brume_couleur=source.fog_light_color
	brume_profondeur=source.fog_depth_curve
	vue=Vector3.INF
	suivre(p.joueur.position-p.salle.position)

func _clochers(q:Vector3,maintenant:int) -> void:
	# La caméra peut rester immobile pendant la réponse du deuxième clocher.
	# Déclencher une fois par soir, même si on retourne à l'auberge.
	if not crepuscule or (sonnee and reponse<0): return
	if q.distance_squared_to(cloches[0].position)>132.*132.:
		attente=-1
		reponse=-1
		return
	if reponse>=0:
		if maintenant>=reponse:
			cloches[1].play()
			reponse=-1
		return
	if attente<0:
		attente=maintenant+1650
	elif maintenant>=attente:
		cloches[0].play()
		sonnee=true
		reponse=maintenant+3100

var climat:Environment
var brume_couleur:Color
var brume_profondeur:float

func _brume(q:Vector3) -> void:
	# La vallée garde la portée définie par le joueur. Le couvert
	# s’éclaircit de part et d’autre de la fenêtre vers la tour.
	if not climat: return
	var bord:=Vector2(q.x-460.,q.z-7170.).length()
	var humide:=smoothstep(5550.,6730.,q.z)*(1.-smoothstep(7180.,7450.,q.z))
	var sous_bois:=humide*smoothstep(18.,105.,bord)*(1.-smoothstep(13.,52.,q.y))
	climat.fog_depth_curve=lerpf(brume_profondeur,.41,sous_bois)
	climat.fog_light_color=brume_couleur.lerp(Color("8eb89a"),humide*(.24+.52*sous_bois))

func suivre(q:Vector3) -> void:
	_brume(q)
	_clochers(q,Time.get_ticks_msec())
	if q.distance_squared_to(vue)<16.: return
	if tour:
		var boite:=tour.get_aabb()
		tour.visible=q.distance_squared_to(q.clamp(boite.position,boite.end))<=portee*portee
	var recalcul:=not vue.is_finite()
	for chute in ressauts:
		var actif:=q.distance_squared_to(chute.position)<pow(chute.max_distance+2.,2.)
		if actif!=chute.playing:
			if actif: chute.play()
			else: chute.stop()
	var source_proche:=q.distance_squared_to(filet.position)<18.*18.
	if source_proche!=filet.playing:
		if source_proche: filet.play()
		else: filet.stop()
	# Quand le regard change de secteur, ne réexaminer un lot que si on
	# a pu parcourir la distance qui le sépare du prochain changement.
	# Un grand saut vide le calendrier, mais conserve les 7 m de retrait.
	var cases:=TAILLE if recalcul else mini(TAILLE,ceili(q.distance_to(vue)/PAS))
	vue=q
	var seuils:=[portee,herbes,detail,lianes]
	var a_revoir:Array
	if cases==TAILLE:
		echeance.clear()
		for i in TAILLE: echeance.append([])
		a_revoir=couvert
	else:
		for i in cases:
			curseur=(curseur+1)%TAILLE
			a_revoir.append_array(echeance[curseur])
			echeance[curseur].clear()
	var modifies:={}
	for t:Array in a_revoir:
		var d:=q.distance_to(q.clamp(t[0],t[1]))
		var proche:MultiMeshInstance3D=t[2]
		var loin:MultiMeshInstance3D=t[3]
		var seuil:float=seuils[t[4]]
		var actif:=d<=portee and d<=seuil+(7. if proche.visible and not recalcul else 0.)
		var parcelle:Array=t[5]
		if actif!=proche.visible:
			if not parcelle.is_empty():
				proche.multimesh=_exemplaires(parcelle[0],parcelle[1]) if actif else null
			proche.visible=actif
		if loin:
			var distant:=d<=portee and not actif
			if distant!=loin.visible:
				loin.multimesh=_exemplaires(parcelle[0],parcelle[2]) if distant else null
				loin.visible=distant
		elif t[6]:
			var paille:Array=t[7]
			var visible:=d<=portee and not actif
			if visible!=paille[2]:
				paille[2]=visible
				modifies[paille[0]]=true
		# La distance à la boîte varie au plus de la longueur parcourue.
		# Arrondir le trajet vers le haut et la marge vers le bas anticipe
		# les contrôles sans jamais retarder une bascule de silhouette.
		var marge:=minf(absf(d-portee),absf(d-seuil-(7. if actif else 0.)))
		var delai:=clampi(floori((marge-.001)/PAS),1,TAILLE)
		echeance[(curseur+delai)%TAILLE].append(t)
	for id:int in modifies:
		var champ:=champs[id]
		var poses:=champ.poses_actives()
		champ.dessin.multimesh=_exemplaires(poses,champ.modele) if not poses.is_empty() else null
		champ.dessin.visible=not poses.is_empty()

func position(id:int) -> Vector3:
	if PISTES.has(id):
		var a:Array=departs[PISTES[id]]
		return Vector3(a[0],a[1],a[2])
	return Vector3(0.,3.055,14.) if id==PLACE else Vector3(915.31,32.061,-403.)

func direction(id:int) -> float:
	if PISTES.has(id):
		var a:Array=departs[PISTES[id]]
		return atan2(-a[3],-a[4])
	return 0. if id==PLACE else PI

func au_bord(q:Vector3) -> bool:
	var point:=Vector2(q.x,q.z)
	# Disque régulier. L'angle désigne directement la corde voisine.
	var rayon:=point-Vector2(1000.,3950.)
	var r2:=rayon.length_squared()
	if r2<4929.*4929. or r2>4950.*4950.: return false
	var i:=floori(fposmod(rayon.angle(),TAU)*contour.size()/TAU)%contour.size()
	for k in range(i-1,i+2):
		var pied:=Geometry2D.get_closest_point_to_segment(point,contour[k%contour.size()],contour[(k+1)%contour.size()])
		if point.distance_squared_to(pied)<100.: return true
	return false
