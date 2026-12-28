extends "res://plateau/ensembles.gd"
## Une seule galerie active. Les coordonnées en plan restent celles du plateau.
## Le masque exclusif dissocie la dalle supérieure et le sol du passage.
const COUCHE := 32
const SEUILS := {
	17:["Grotte",0,"Grotte d’Horunka", "Bouche sud",Vector2(-441,-1360),Vector2.DOWN],
	33:["Grotte",1,"Grotte d’Horunka", "Belvédère",Vector2(-283,-1701),Vector2.UP],
	49:["Medai",0,"Ruines de Medai", "Porte en ruine",Vector2(5126,-1810),Vector2(-.628793,.777573)],
	50:["Medai",1,"Ruines de Medai", "Portique supérieur",Vector2(4964,-2009),Vector2(.522687,-.852525)],
	42:["Tour",0,"Tour du labyrinthe", "Entrée du niveau 1",Vector2(2751,-4351),Vector2.DOWN]
}
const MAT = preload("res://rendu/matieres.gd")
const SURFACE = preload("res://plateau/passages.gdshader")
var joueur:CharacterBody3D
var jeu:Node3D
var site := ""
var plan:Dictionary={}
var salle:Node3D
var surface:ShaderMaterial
var jour:ShaderMaterial
var rais:ShaderMaterial
var lampe_allumee:=true
var lanterne:OmniLight3D
var lumieres:Dictionary={}
var proche:=Vector3.INF

var bascule:=-1
var fondu:=.0
var entree:=-1

func installer(app:Node3D) -> void:
	jeu=app
	joueur=jeu.joueur
	monde=jeu.village
	dossier="res://art/passages/"
	name="Passages"

func actif() -> bool:
	return not site.is_empty()

func titre() -> String:
	return SEUILS[entree][2] if actif() else ""

func position_seuil(id:int, interieur:bool) -> Vector3:
	var d:Array=SEUILS[id]
	if not interieur:
		var q:Vector2=d[4]
		var point:=Vector3(q.x,0.,q.y)
		point.y=monde.altitude(point,true)
		return point
	var i:=0 if d[1]==0 else -1
	var uv:Array=plan.axe[i]
	return salle.position+Vector3(uv[0],plan.cotes[i],uv[1])

func trouver() -> int:
	if joueur.libre or joueur.mode_vr: return -1
	var p:Vector3=joueur.position
	var xz:=Vector2(p.x,p.z)
	for id:int in SEUILS:
		var a:Array=SEUILS[id]
		if actif():
			if a[0]!=site: continue
			var porte:=position_seuil(id,true)
			if p.distance_squared_to(porte)<15.21: return id
		else:
			var ecart:Vector2=xz-a[4]
			if ecart.length_squared()>144.: continue
			var avant:Vector2=a[5]
			var recul:=avant.dot(ecart)
			var largeur:=5.97 if id==42 else (3.53 if id in [49,50] else 2.92)
			if recul< -10.59 or recul>5.85 or absf(avant.cross(ecart))>largeur: continue
			if absf(p.y-position_seuil(id,false).y)<3.05: return id
	return -1

func _indication(id:int) -> String:
	if id<0:
		if site=="Tour":
			var q:Vector3=joueur.position-salle.position
			if not joueur.libre and q.y>4.49 and q.z<plan.volees[0][2]:
				return "Palier supérieur    ·    Fin de la visite    ·    M   Plan de retour"
		return ""
	if actif():
		var delta:Vector3=position_seuil(id,true)-joueur.position
		if delta.length_squared()>.61 and delta.dot(-joueur.camera.global_basis.z)<.05: return ""
	var cle:="E / B" if joueur.manette>=0 else "E"
	return cle+"    "+(("Sortir    ·    "+SEUILS[id][3]) if actif() else ("Entrer    ·    "+SEUILS[id][2]))

func demander() -> void:
	if fondu<=0. and bascule<0 and joueur.is_on_floor():
		bascule=trouver()
		if bascule>=0: joueur.velocity=Vector3.ZERO

func transition(dt:float) -> bool:
	var hud:Control=jeu.interface.hud
	if bascule>=0:
		fondu=minf(1.,fondu+dt*5.2)
		if fondu>=1.:
			var id:=bascule
			bascule=-1
			if actif():
				sortir(id)
			else:
				entrer(id)
	elif fondu>0.:
		fondu=maxf(0.,fondu-dt*2.9)
	hud.voile=fondu
	hud.passage=_indication(trouver())
	if fondu>0. or hud.voile>0.: hud.queue_redraw()
	return bascule>=0 or fondu>.89

func lieu(p:Vector3) -> String:
	if not actif(): return ""
	var ici:=Vector2(p.x-salle.position.x,p.z-salle.position.z)
	var mini:=9.4
	var nom:=""
	for t:Array in plan.stations:
		var d:=ici.distance_to(Vector2(t[1],t[2]))
		if d<mini:
			mini=d
			nom=t[0]
	if site=="Tour" and p.y-salle.position.y>4.4 and nom=="Montée vers 2": return "Palier supérieur"
	return nom

func _matiere(issue:bool) -> ShaderMaterial:
	var mat:=ShaderMaterial.new()
	mat.shader=SURFACE
	mat.set_shader_parameter("bruit",monde.ambiance.bruit)
	mat.set_shader_parameter("lieu",["Grotte","Medai","Tour"].find(site))
	mat.set_shader_parameter("ouverture",issue)
	for parametre:String in MAT.PLANS.values():
		mat.set_shader_parameter(parametre,monde.terre.get_shader_parameter(parametre))
	return mat

func _ambiance() -> Environment:
	var e:=Environment.new()
	e.background_mode=Environment.BG_COLOR
	e.background_color=Color("0c151d")
	e.ambient_light_source=Environment.AMBIENT_SOURCE_COLOR
	e.ambient_light_color=Color("91a5bd") if site=="Grotte" else Color("98afc4")
	e.ambient_light_energy=.177 if site=="Grotte" else (.245 if site=="Medai" else .19)
	e.reflected_light_source=Environment.REFLECTION_SOURCE_DISABLED
	e.tonemap_mode=Environment.TONE_MAPPER_ACES
	e.tonemap_exposure=.965
	e.tonemap_white=4.
	e.fog_enabled=true
	e.fog_density=.017 if site=="Grotte" else .0123
	e.fog_light_color=Color("719096") if site=="Medai" else Color("58748e")
	e.fog_light_energy=.327
	e.fog_sky_affect=0.
	e.glow_enabled=true
	e.glow_intensity=.395
	e.glow_bloom=.033
	e.glow_blend_mode=Environment.GLOW_BLEND_MODE_ADDITIVE
	return e

func regler() -> void:
	if not actif(): return
	var opt:Dictionary=jeu.profil.donnees
	for mat:ShaderMaterial in [surface,jour]:
		mat.set_shader_parameter("soir",opt.soir)
		mat.set_shader_parameter("qualite",Portees.niveau(opt))
	rais.set_shader_parameter("soir",opt.soir)
	var e:Environment=joueur.camera.environment
	e.ssao_enabled=Portees.niveau(opt)>=2
	e.ssao_radius=1.042
	e.ssao_intensity=2.46
	e.glow_enabled=Portees.niveau(opt)>=1
	lanterne.shadow_enabled=opt.ombres>0
	lanterne.shadow_bias=.046
	lanterne.shadow_normal_bias=.53
	proche=Vector3.INF

func _coque(banque:Dictionary) -> void:
	var corps_fixe:=StaticBody3D.new()
	corps_fixe.collision_layer=COUCHE
	corps_fixe.collision_mask=0
	salle.add_child(corps_fixe)
	for nom:String in banque:
		var mesh:Mesh=banque[nom]
		if nom.begins_with("Appuis") or nom.begins_with("Relief"):
			var forme:=CollisionShape3D.new()
			var f:=mesh.create_trimesh_shape()
			f.backface_collision=true
			forme.shape=f
			corps_fixe.add_child(forme)
		if nom.begins_with("Appuis"): continue
		var m:=MeshInstance3D.new()
		m.mesh=mesh
		m.material_override=jour if nom.begins_with("Issues") else surface
		if nom.begins_with("Voiles"):
			m.material_override=rais
			m.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		m.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
		salle.add_child(m)

func _motifs() -> void:
	# La boite de visibilité d'un lot ne couvre qu'une galerie voisine.
	for nom:String in plan.motifs:
		var lots:={}
		for t:Array in plan.motifs[nom]:
			var cellule:=Vector2i(floori(t[0]/37.),floori(t[2]/37.))
			if not lots.has(cellule): lots[cellule]=[]
			var axes:=Basis(Vector3.UP,-t[3])*Basis.from_scale(Vector3(t[4],t[5],t[6]))
			lots[cellule].append(Transform3D(axes,Vector3(t[0],t[1],t[2])))
		for poses:Array in lots.values():
			var mm:=MultiMesh.new()
			mm.transform_format=MultiMesh.TRANSFORM_3D
			mm.mesh=banques.motifs[nom]
			mm.instance_count=poses.size()
			for i in poses.size(): mm.set_instance_transform(i,poses[i])
			var m:=MultiMeshInstance3D.new()
			m.multimesh=mm
			m.material_override=surface
			m.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
			salle.add_child(m)

func _foyer(couleur:String,portee:float,energie:float) -> OmniLight3D:
	var l:=OmniLight3D.new()
	l.light_color=Color(couleur)
	l.omni_range=portee
	l.omni_attenuation=1.24
	l.light_energy=energie
	l.light_specular=.45
	salle.add_child(l)
	return l

func suivre(oeil:Vector3,_pied:=Vector3.ZERO,force:=false) -> void:
	if not actif(): return
	var q:=oeil-salle.position
	lanterne.position=q+Vector3.DOWN*.16
	if force or q.distance_squared_to(proche)>4.:
		proche=q
		var rayon:=57. if site=="Tour" else 72.
		for i in plan.lumieres.size():
			var t:Array=plan.lumieres[i]
			var a:=Vector3(t[0],t[1],t[2])
			var d:=a.distance_to(q)
			if d<rayon+float(t[4]):
				if not lumieres.has(i):
					var l:=_foyer(t[3],t[4],t[5])
					l.position=a
					lumieres[i]=l
				lumieres[i].light_energy=t[5]*(1.-smoothstep(rayon-19.,rayon,d))
			elif lumieres.has(i):
				lumieres[i].queue_free()
				lumieres.erase(i)
	var temps:=Time.get_ticks_msec()*.001
	for i:int in lumieres:
		var t:Array=plan.lumieres[i]
		var l:OmniLight3D=lumieres[i]
		if t[6]>0. and l.position.distance_squared_to(q)<625.:
			var f:float=temps*t[6]+i*3.781
			l.light_energy=t[5]*(1.+.054*sin(f*2.1)+.038*sin(f*3.77))


func entrer(id:int) -> void:
	var a:Array=SEUILS[id]
	var nom:String=a[0]
	var cle:=nom.to_lower()
	var d:Dictionary=monde._json("passages")
	_charger(cle,true)
	_charger("motifs",true)
	if not banques.has_all([cle,"motifs"]) or d.get("format","")!="aincrad.passages/1":
		jeu.interface.hud.avis("Passage indisponible    ·    Vérifie les fichiers de la promenade")
		banques.clear()
		return
	entree=id
	site=nom
	plan=d.lieux[site]
	salle=Node3D.new()
	salle.name=site
	salle.position=Vector3(plan.centre[0],position_seuil(id,false).y if site=="Tour" else 0.,plan.centre[2])
	add_child(salle)
	surface=_matiere(false)
	jour=_matiere(true)
	rais=ShaderMaterial.new()
	rais.shader=preload("res://plateau/rais.gdshader")
	rais.set_shader_parameter("bruit",monde.ambiance.bruit)
	_coque(banques[cle])
	_motifs()
	lanterne=_foyer("ffe3bd",6.58,1.45 if site=="Grotte" else .947)
	lanterne.visible=lampe_allumee
	joueur.camera.environment=_ambiance()
	joueur.mobile.environment=joueur.camera.environment
	regler()
	monde.hide()
	monde.set_process(false)
	joueur.collision_mask=COUCHE
	var q:=position_seuil(id,true)
	var vue:=Vector3.FORWARD if a[1]==0 else Vector3.BACK
	if id==17: vue=Vector3(-.2,0.,-.98)
	var angle:=-.204 if id in [33,49,50] else -.063
	joueur.placer(q+vue*.96+Vector3.UP*.082,atan2(-vue.x,-vue.z),angle,true)
	suivre(joueur.camera.global_position)
	jeu.interface.hud.guide=null
	jeu.son.passage(site,plan)
	jeu.interface.hud.lieu(plan.nom)
	jeu.interface.hud.avis("Tab   Mini-carte    ·    M   Plan    ·    L   Lanterne    ·    E   Sortir au seuil",4.6)
	jeu.journal.ecrire("entree_passage",{"site":site,"repere":id})

func sortir(id:int) -> void:
	var d:Array=SEUILS[id]
	var ext:Vector2=d[5]
	var q:=position_seuil(id,false)+Vector3(ext.x,0.,ext.y)*3.17
	var f:=fondu
	liberer()
	joueur.placer(q,atan2(-ext.x,-ext.y),-.057)
	fondu=f
	jeu.interface.hud.lieu(d[3])
	jeu.interface.hud.avis("Retour à la lumière    ·    M   Carte du plateau")
	jeu.journal.ecrire("sortie_passage",{"repere":id})

func liberer() -> void:
	bascule=-1
	fondu=.0
	jeu.interface.hud.voile=.0
	jeu.interface.hud.passage=""
	if not actif(): return
	joueur.collision_mask=1|2|4
	joueur.camera.environment=null
	joueur.mobile.environment=null
	salle.hide()
	salle.queue_free()
	salle=null
	lumieres.clear()
	surface=null
	jour=null
	rais=null
	lanterne=null
	plan={}
	banques.clear()
	site=""
	entree=-1
	jeu.son.passage("")
	monde.set_process(true)
	monde.show()

func deplacement(a:Vector3, ecart:Vector3) -> Vector3:
	if ecart.is_zero_approx(): return a
	# Ne pas traverser par mégarde la voûte ou une galerie voisine en vol libre.
	var dir:=ecart.normalized()
	var rayon:=PhysicsRayQueryParameters3D.create(a,a+ecart+dir*.24,COUCHE)
	var choc:=get_world_3d().direct_space_state.intersect_ray(rayon)
	if choc.is_empty(): return a+ecart
	return a+dir*maxf(0.,a.distance_to(choc.position)-.24)

func appui(q:Vector3) -> Vector3:
	var rayon:=PhysicsRayQueryParameters3D.create(q,q-Vector3.UP*30.,COUCHE)
	var choc:=get_world_3d().direct_space_state.intersect_ray(rayon)
	if choc.is_empty() or choc.normal.y<.75: return Vector3.INF
	return choc.position+Vector3.UP*.061

func basculer_lanterne() -> void:
	if not actif(): return
	lampe_allumee=not lampe_allumee
	lanterne.visible=lampe_allumee
	jeu.interface.hud.avis("Lanterne allumée" if lampe_allumee else "Lanterne éteinte",1.3)

func sol(q:Vector3) -> String:
	return "terre" if site=="Grotte" and q.z> -1382. else "pierre"
