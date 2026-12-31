extends RefCounted
## Chaque accès est pris sur sa rue du 001. Le plan ne charge aucune banque 3D.
## Une seule salle est instanciée pendant que le plateau est en veille.

const DOSSIER := "res://art/interieurs_001/"
const Matieres:=preload("res://rendu/matieres.gd")
const Fenetres:=preload("res://plateau/fenetres_001.gd")
const MATIERE := preload("res://plateau/interieurs_001.gdshader")
const Adresses := preload("res://plateau/adresses_interieurs_001.gd")
var adresses:=Adresses.new()
var complements:Dictionary={}
var derniere_cle:=""
var dernier_plan:Dictionary={}

const LIEUX := ["fer","douve","vitrail","ferme","boutique","auberge","moulin","grange","ecurie"]
var lieux:Dictionary = {}
var numeros:Dictionary = {}
var portes:Array[Vector2] = []
var cles:Array[String] = []
# L’adresse sur la carte reste unique même pour les bâtiments traversants.
var acces:Dictionary={}
var passages_par_lieu:Dictionary={}

# Objectif libre en espace étroit. Aucune pose imposée et aucun réglage persistant.
var focale_libre:=false

# La rue et les mécanismes du moulin partagent un angle, y compris au retour.
# Les baies donnant sur les moulins partagent aussi ce relais, sans machine intérieure.
class Entrainement extends Node:
	var bati:Node3D
	var surface:ShaderMaterial
	var decalage:=.0
	var phase:=.0
	var derniere_phase:float=INF
	var voisins:Array[Array]=[]
	func voiles(rotor:MeshInstance3D,pose:Transform3D,x:float,modele:String) -> void:
		var retard:float=bati.dephasage(x) if bati!=null else fposmod(x*.1769,PI*.5)
		var base:=preload("res://plateau/bati.gd").axe_voiles(pose,modele)
		voisins.append([rotor,base,retard])
		rotor.transform=base.rotated_local(Vector3.BACK,phase+retard)
	func _process(delta:float) -> void:
		if bati!=null:
			# Quand le secteur voisin est suspendu, conserver le même axe
			# et la même vitesse sans avoir à charger ses autres maillages.
			if not bati.is_processing() and not bati.is_queued_for_deletion():
				bati.phase=fposmod(bati.phase+delta*bati.VITESSE_AILES*float(bati.options.vent),TAU)
			phase=bati.phase
		else:
			phase=fposmod(phase+delta*preload("res://plateau/bati.gd").VITESSE_AILES,TAU)
		if derniere_phase==phase: return
		derniere_phase=phase
		for voisin:Array in voisins:
			voisin[0].transform=voisin[1].rotated_local(Vector3.BACK,phase+voisin[2])
		surface.set_shader_parameter("phase_ailes",phase+decalage)

func zoom(p:Node3D,e:InputEvent) -> bool:
	if not numeros.has(p.entree) or not p.joueur.libre: return false
	if not (e is InputEventMouseButton and e.alt_pressed and e.pressed): return false
	if not e.button_index in [MOUSE_BUTTON_WHEEL_UP,MOUSE_BUTTON_WHEEL_DOWN]: return false
	var sens:float=-1. if e.button_index==MOUSE_BUTTON_WHEEL_UP else 1.
	var c:Camera3D=p.joueur.mobile
	c.fov=clampf(c.fov+sens*(.1 if e.shift_pressed else 1.),20.,110.)
	focale_libre=true
	p.jeu.interface.hud.avis("Champ vertical    ·    %.1f°    ·    F   Reprendre la marche"%c.fov,1.35)
	return true

func restituer(j:CharacterBody3D) -> void:
	if not focale_libre: return
	j.mobile.fov=j.camera.fov
	focale_libre=false

func installer(index:Dictionary,ajouts:Dictionary={}) -> void:
	lieux.clear()
	numeros.clear()
	portes.clear()
	cles.clear()
	acces.clear()
	passages_par_lieu.clear()
	adresses.effacer()
	complements.clear()
	derniere_cle=""
	dernier_plan={}
	if index.get("format","")!="aincrad.interieurs/1":
		push_error("Répertoire des intérieurs du plateau 001 indisponible")
		return
	for cle:String in index.lieux:
		var plan:Dictionary=index.lieux[cle]
		var id:=int(plan.id)
		if plan.get("format","")!="aincrad.interieur/1" or numeros.has(id) or id<=1000 or id>=1100:
			push_error("Seuil du 001 invalide · "+cle)
			continue
		lieux[cle]=plan
		numeros[id]=cle
	# Le manifeste est compact ; les plans complets restent sur disque jusqu'au choix.
	for cle:String in ajouts:
		var plan:Dictionary=ajouts[cle]
		var id:=int(plan.get("id",-1))
		if plan.get("format")!="aincrad.interieur/1" or lieux.has(cle) or numeros.has(id) or Adresses.identifiant(cle)!=id or id<100001:
			push_error("Adresse complémentaire du 001 invalide · "+cle)
			continue
		lieux[cle]=plan
		complements[cle]=true
		numeros[id]=cle
	var ids:Array=numeros.keys()
	ids.sort()
	for id:int in ids:
		var cle:String=numeros[id]
		cles.append(cle)
		var d:Dictionary=lieux[cle]
		portes.append(Vector2(d.seuil[0],d.seuil[1]))
		acces[id]=d
		adresses.ajouter(id,Vector2(d.seuil[0],d.seuil[1]),true)
		passages_par_lieu[cle]=[id]
		for lien:Dictionary in d.get("issues",[]):
			var numero:=int(lien.id)
			if numero<1100 or numero>=2100 or numeros.has(numero):
				push_error("Numéro d’issue incorrect · "+cle)
				continue
			numeros[numero]=cle
			acces[numero]=lien
			adresses.ajouter(numero,Vector2(lien.seuil[0],lien.seuil[1]),false)
			passages_par_lieu[cle].append(numero)
		for lien:Dictionary in d.get("traverses",[]):
			var numero:=int(lien.id)
			if numero<2100 or numero>=3100 or numeros.has(numero):
				push_error("Numéro de traversée incorrect · "+cle)
				continue
			numeros[numero]=cle
			acces[numero]=lien
			adresses.ajouter(numero,Vector2(lien.seuil[0],lien.seuil[1]),false)

func plan_du_lieu(cle:String) -> Dictionary:
	if not lieux.has(cle): return {}
	if not complements.has(cle): return lieux[cle]
	if derniere_cle!=cle:
		dernier_plan=Adresses.lire_plan(cle,lieux[cle])
		derniere_cle=cle if not dernier_plan.is_empty() else ""
	return dernier_plan

func plan_pour(id:int) -> Dictionary:
	return plan_du_lieu(numeros.get(id,""))

func reperes_dans(zone:Rect2,maximum:=0) -> Array[int]:
	return adresses.dans(zone,true,maximum)

func rechercher(texte:String) -> String:
	var q:=texte.strip_edges().to_lower()
	if q.is_empty(): return ""
	if lieux.has(q): return q
	if q.is_valid_int() and numeros.has(int(q)): return numeros[int(q)]
	for cle:String in cles:
		var adresse:Dictionary=lieux[cle]
		if q in String(adresse.nom).to_lower() or q in String(adresse.rue).to_lower(): return cle
	return ""

static func point_issue(lien:Dictionary) -> Vector3:
	var t:Array=lien.get("ancre",[0.,0.,0.])
	return Vector3(t[0],t[1],t[2])

static func axe_interieur(lien:Dictionary) -> Vector3:
	var t:Array=lien.get("normale",[0.,1.])
	return Vector3(t[0],0.,t[1])

func seuil(id:int) -> Vector3:
	var t:Array=acces[id].seuil
	return Vector3(t[0],0.,t[1])

func proche(p:Node3D, q:Vector3) -> int:
	if p.actif():
		if not numeros.has(p.entree): return -1
		var point:Vector3=q-p.salle.position
		for id:int in passages_par_lieu[p.site]:
			var lien:Dictionary=acces[id]
			var delta:=point-point_issue(lien)
			if absf(delta.y)>.94: continue
			var axe:=axe_interieur(lien)
			var recul:float=-axe.dot(delta)
			if recul<-.28 or recul>maxf(lien.get("accueil",2.29)+.38,3.76): continue
			if absf(axe.cross(delta).y)<lien.get("largeur_sortie",2.4): return id
		return -1
	var ici:=Vector2(q.x,q.z)
	# Les portes mitoyennes ne dépendent plus de l'ordre des entrées du registre.
	# La requête examine seulement les carreaux autour des huit mètres utiles.
	var candidats:=adresses.dans(Rect2(ici-Vector2.ONE*8.01,Vector2.ONE*16.02))
	for id:int in candidats:
		var d:Dictionary=acces[id]
		var ecart:=ici-Vector2(d.seuil[0],d.seuil[1])
		if ecart.length_squared()>64.: continue
		var avant:=Vector2(d.dehors[0],d.dehors[1])
		var distance:=avant.dot(ecart)
		if distance<(-.064 if d.has("autre_cote") or d.has("ancre") else -1.05) or distance>float(d.get("portee",4.48)): continue
		if absf(avant.cross(ecart))>float(d.get("largeur_entree",2.44)): continue
		if absf(q.y-p.monde.altitude(seuil(id),true))>3.1: continue
		return id
	return -1

func indication(p:Node3D, id:int) -> String:
	var d:Dictionary=acces[id]
	var vue:Vector3=-p.joueur.camera.global_basis.z
	if p.actif():
		if vue.dot(axe_interieur(d))<.12: return ""
		return "Sortir    ·    "+d.rue
	if vue.dot(Vector3(d.dehors[0],0.,d.dehors[1]))>-.08: return ""
	if d.has("autre_cote"): return "Franchir    ·    "+acces[int(d.autre_cote)].rue
	return "Entrer    ·    "+lieux[numeros[id]].nom

func rejoindre(p:Node3D,id:int,sortie:=false) -> void:
	var d:Dictionary=acces[id]
	var direction:=Vector3(d.dehors[0],0.,d.dehors[1])
	var pos:=seuil(id)+direction*float(d.recul)
	var angle:=atan2(direction.x,direction.z)
	var voile:float=p.fondu if sortie else 0.
	p.jeu.interface.hud.guide=null
	p.joueur.placer(pos,angle+PI if sortie else angle,-.042)
	p.fondu=voile
	p.jeu.interface.hud.lieu(d.rue if sortie else lieux[numeros[id]].nom)
	if sortie:
		p.jeu.journal.ecrire("sortie_passage",{"repere":id})
	else:
		p.jeu.interface.hud.avis("M   Plan des intérieurs",3.9)

func lieu(d:Dictionary,q:Vector3) -> String:
	var mini:=INF
	var nom:=""
	for t:Array in d.stations:
		var dist:=Vector2(q.x-t[1],q.z-t[2]).length_squared()
		if t.size()>3: dist+=pow(absf(q.y-t[3])*3.3,2.)
		if dist<mini:
			mini=dist
			nom=t[0]
	return nom

static func matiere(d:Dictionary,bruit:Texture2D) -> ShaderMaterial:
	var mat:=ShaderMaterial.new()
	mat.shader=MATIERE
	if d.has("contact"): Fenetres.contact(mat,d.contact)
	mat.set_shader_parameter("bruit",bruit)
	mat.set_shader_parameter("lieu",LIEUX.find(d.ambiance))
	if d.has("centre"): mat.set_shader_parameter("origine_piece",Vector3(d.centre[0],d.centre[1],d.centre[2]))
	if d.has("eclats"):
		var g:Array=d.eclats.gabarit
		var r:Array=d.eclats.rythmes
		var u:Array=d.eclats.ouvertures
		mat.set_shader_parameter("dimensions_rue",Vector4(g[0],g[1],g[2],g[3]))
		mat.set_shader_parameter("rythme_rue",Vector4(r[0],r[1],r[2],r[3]))
		mat.set_shader_parameter("jours_rue",Vector4i(int(u[0]),int(u[1]),int(u[2]),int(u[3])))
		if d.eclats.has("echelle"):
			var e:Array=d.eclats.echelle
			mat.set_shader_parameter("echelle_rue",Vector3(e[0],e[1],e[2]))
		if u.size()==6:
			mat.set_shader_parameter("jours_hauts",Vector2i(u[4],u[5]))
		if d.eclats.has("foyer"):
			var feu:Array=d.eclats.foyer
			mat.set_shader_parameter("foyer_rue",Vector3(feu[0],feu[1],feu[2]))
	if d.has("machine"):
		var axe:Array=d.machine
		mat.set_shader_parameter("dimensions_rue",Vector4(axe[0],axe[1],axe[2],axe[3]))
		if d.has("court") and d.court=="Carillon":mat.set_shader_parameter("foyer_rue",Vector3(.815,1.161,-5.371))
	if d.ambiance=="fer":
		mat.set_shader_parameter("inscriptions",load(DOSSIER+"inscriptions.png"))
	elif d.ambiance=="douve":
		var f:Array=d.chambre
		mat.set_shader_parameter("baie",Vector3(f[0],f[1],f[2]))
		mat.set_shader_parameter("volume",Vector4(f[3],f[4],f[5],f[6]))
		mat.set_shader_parameter("bloc",Vector3(d.bloc[0],d.bloc[1],d.bloc[2]))
	return mat

static func lumiere(p:Node3D,q:Vector3) -> void:
	if p.plan.ambiance!="douve": return
	var d:Array=p.plan.chambre
	var adaptation:=smoothstep(-2.01,.22,q.x-d[0])*smoothstep(-6.,-2.,-absf(q.z-d[2]))
	var e:Environment=p.joueur.camera.environment
	e.fog_density=.0093*(1.-adaptation)
	e.glow_intensity=.642-.571*adaptation
	p.lanterne.light_energy=(.257 if q.z< -23.1 else .813)*(1.-adaptation)
	p.surface.set_shader_parameter("veille",1. if p.lanterne.visible else .0)

# Les anciens plans proceduraux peuvent contenir le RGB lineaire de maillage.rgb
# (puissance 2.2). Retrouver la teinte HTML 8 bits du contrat sRGB de l'atelier.
# Une valeur invalide laisse la valeur locale existante; aucun changement aux chaines valides.
static func couleur_eclairage(valeur:Variant, secours:Color) -> Color:
	if typeof(valeur)==TYPE_STRING:
		return Color(valeur) if Color.html_is_valid(valeur) else secours
	if typeof(valeur)!=TYPE_ARRAY or not valeur.size() in [3,4]: return secours
	var canaux:Array[int]=[]
	for i in range(valeur.size()):
		var composante:Variant=valeur[i]
		if typeof(composante) not in [TYPE_INT,TYPE_FLOAT]: return secours
		var v:float=float(composante)
		if not is_finite(v) or v<0. or v>1.: return secours
		canaux.append(roundi(255.*(pow(v,1./2.2) if i<3 else v)))
	return Color8(canaux[0],canaux[1],canaux[2],canaux[3] if canaux.size()==4 else 255)

static func ambiance(d:Dictionary) -> Environment:
	var e:=Environment.new()
	var froid:bool=d.ambiance in ["fer","douve"]
	e.background_mode=Environment.BG_COLOR
	e.background_color=Color("111d30" if froid else "dac193")
	e.ambient_light_source=Environment.AMBIENT_SOURCE_COLOR
	e.ambient_light_color=Color("a7c8ec" if froid else "f4e3d3")
	e.ambient_light_energy=.412 if froid else .62
	e.reflected_light_source=Environment.REFLECTION_SOURCE_DISABLED
	e.tonemap_mode=Environment.TONE_MAPPER_ACES
	e.tonemap_exposure=1.
	e.tonemap_white=4.
	e.fog_enabled=true
	e.fog_density=.0093 if froid else .003
	e.fog_light_color=Color("749ed1" if froid else "d6b684")
	e.fog_light_energy=.369
	e.fog_sky_affect=0.
	e.glow_enabled=true
	e.glow_intensity=.666
	e.glow_bloom=.048
	e.glow_hdr_threshold=.91
	e.glow_hdr_scale=1.48
	e.glow_blend_mode=Environment.GLOW_BLEND_MODE_ADDITIVE
	if d.ambiance=="douve":
		e.ambient_light_color=Color("aaa7bb")
		e.ambient_light_energy=.139
		e.fog_light_color=Color("35313d")
		e.fog_light_energy=.124
	if d.ambiance=="vitrail":
		e.ambient_light_color=Color("dfd5d4")
		e.ambient_light_energy=.215
		e.fog_light_color=Color("938d83")
		e.fog_light_energy=.194
		e.fog_density=.004
		e.glow_intensity=.568
		e.glow_hdr_threshold=.951
		e.glow_hdr_luminance_cap=2.684
	if d.has("abords"):
		Fenetres.ciel(e)
		e.ambient_light_color=Color("dfd0c4")
		e.ambient_light_energy=.351 if d.ambiance=="ferme" else .238
		e.glow_hdr_luminance_cap=2.516
		e.glow_intensity=.486
		e.fog_density=.0029
	# Le choix artistique d'un nouvel intérieur reste local à son plan.
	var ton_brut:Variant=d.get("eclairage",{})
	if typeof(ton_brut)!=TYPE_DICTIONARY: return e
	var ton:Dictionary=ton_brut
	e.background_color=couleur_eclairage(ton.get("fond"),e.background_color)
	e.ambient_light_color=couleur_eclairage(ton.get("ambiant"),e.ambient_light_color)
	e.fog_light_color=couleur_eclairage(ton.get("brume"),e.fog_light_color)
	if ton.has("energie"): e.ambient_light_energy=clampf(float(ton.energie),.1,1.2)
	if ton.has("densite"): e.fog_density=clampf(float(ton.densite),.0,.03)
	if ton.has("lueur"): e.glow_intensity=clampf(float(ton.lueur),.0,1.0)
	return e

static func regler(p:Node3D,qualite:int,ombres:bool,soir:float) -> void:
	var e:Environment=p.joueur.camera.environment
	p.surface.set_shader_parameter("qualite",qualite)
	p.surface.set_shader_parameter("soir",soir)
	e.ssao_enabled=qualite>=2
	e.ssao_radius=.885
	e.ssao_intensity=2.33
	e.ssao_detail=.786
	if LIEUX.find(p.plan.ambiance)>=2:
		e.ssao_light_affect=.683
		e.ssao_ao_channel_affect=.514
		p.lanterne.light_energy=.773
	e.glow_enabled=qualite>=1
	e.ssr_enabled=qualite>=3 and p.plan.ambiance in ["fer","douve"]
	e.ssr_max_steps=72 if qualite<4 else 118
	Fenetres.regler(p,e,qualite,soir)
	p.lanterne.shadow_enabled=ombres
	p.lanterne.shadow_bias=.046
	p.lanterne.shadow_normal_bias=.53
	p.proche=Vector3.INF

# Le shader classe round(UV2.x). L import compresse UV2 ; milieu ouvert
# pour garantir la couche 2 sans ambiguite aux demi-entiers, sur les 3 sommets.
static func a_bois_local(mesh:Mesh) -> bool:
	if not mesh is ArrayMesh: return false
	var maillage:ArrayMesh=mesh
	for s:int in maillage.get_surface_count():
		if maillage.surface_get_primitive_type(s)!=Mesh.PRIMITIVE_TRIANGLES: continue
		var a:Array=maillage.surface_get_arrays(s)
		if not a[Mesh.ARRAY_TEX_UV2] is PackedVector2Array: continue
		var uv:PackedVector2Array=a[Mesh.ARRAY_TEX_UV2]
		if uv.is_empty() or uv.size()!=a[Mesh.ARRAY_VERTEX].size(): continue
		var inds:PackedInt32Array=PackedInt32Array()
		if a[Mesh.ARRAY_INDEX] is PackedInt32Array: inds=a[Mesh.ARRAY_INDEX]
		var n:int=uv.size() if inds.is_empty() else inds.size()
		if n%3!=0: continue
		for i:int in range(0,n,3):
			var bois:bool=true
			for j:int in range(i,i+3):
				var k:int=j if inds.is_empty() else inds[j]
				if k<0 or k>=uv.size(): return false
				bois=bois and is_finite(uv[k].x) and uv[k].x>1.5 and uv[k].x<2.5
			if bois: return true
	return false

# JSON Godot numerique : index integral (le controle Python impose le type int).
# Retour null si un seul reglage est invalide; aucun assemblage partiel.
static func finitions_locales(d:Dictionary,banque:Dictionary) -> Variant:
	var resultat:Dictionary={}
	if not d.has("finitions_series"): return resultat
	var lignes:Variant=d.finitions_series
	var series:Variant=d.get("series")
	if not lignes is Array or lignes.is_empty() or lignes.size()>256 or not series is Dictionary: return null
	for r:Variant in lignes:
		if not r is Dictionary or r.size()!=3 or not r.has_all(["serie","instance","bois_pente"]): return null
		if not r.serie is String: return null
		var nom:String=r.serie
		if nom.is_empty() or nom.begins_with("EauLogis") or nom.begins_with("Perspective") or not series.has(nom) or not series[nom] is Array: return null
		if typeof(r.instance) not in [TYPE_INT,TYPE_FLOAT] or typeof(r.bois_pente) not in [TYPE_INT,TYPE_FLOAT]: return null
		var numero:float=float(r.instance)
		var valeur:float=float(r.bois_pente)
		if not is_finite(numero) or numero<0. or numero>=series[nom].size() or numero!=floorf(numero): return null
		if not is_finite(valeur) or valeur<0. or valeur>1.: return null
		var i:int=int(numero)
		if not resultat.has(nom):
			if not banque.get(nom) is Mesh or not a_bois_local(banque[nom]): return null
			resultat[nom]={}
		if resultat[nom].has(i): return null
		resultat[nom][i]=valeur
	return resultat

static func assembler(p:Node3D,banque:Dictionary) -> void:
	var modeles:Dictionary=p.plan.get("series",{})
	var finitions:Dictionary={}
	if p.plan.has("finitions_series"):
		# charger_lieu a deja refuse toute declaration invalide.
		for r:Dictionary in p.plan.finitions_series:
			if not finitions.has(r.serie): finitions[r.serie]={}
			finitions[r.serie][int(r.instance)]=float(r.bois_pente)
	if modeles.is_empty() and not p.plan.has("abords") and not p.plan.has("eau"):
		p._coque(banque)
		return
	var uniques:Dictionary=banque.duplicate()
	if p.plan.get("abords",{}).has("voiles"):
		var relais:=Entrainement.new()
		relais.name="Entrainement"
		relais.surface=p.surface
		if p.monde!=null:
			relais.bati=p.monde.plateau.bati
			if p.plan.has("moulin"): relais.decalage=relais.bati.dephasage(p.plan.moulin)
		p.salle.add_child(relais)
		relais._process(.0)
	Fenetres.monter(p,uniques)
	for nom:String in modeles:
		if not uniques.has(nom):
			push_error("Série absente de "+p.site+" · "+nom)
			continue
		var geometrie:Mesh=uniques[nom]
		uniques.erase(nom)
		# Une même ressource reste occultable et éclairée séparément dans chaque travée.
		var pivots:Array=p.plan.get("pivots",{}).get(nom,[])
		if not pivots.is_empty() and pivots.size()!=modeles[nom].size():
			push_error("Réglage incomplet de "+p.site+" · "+nom)
			continue
		var rayon:=0.
		if not pivots.is_empty():
			var limite:=geometrie.get_aabb()
			rayon=limite.get_center().length()+limite.size.length()*.5
		for i:int in modeles[nom].size():
			var pose:Array=modeles[nom][i]
			var objet:=MeshInstance3D.new()
			objet.mesh=geometrie
			objet.material_override=p.surface
			if finitions.has(nom) and finitions[nom].has(i):
				objet.set_instance_shader_parameter("pente_bois_locale",finitions[nom][i])
			if not pivots.is_empty():
				var v:Array=pivots[i]
				objet.set_instance_shader_parameter("pivot_local",Vector4(v[0],v[1],v[2],v[3]))
				var marge:float=rayon+(v[1] if v[3]==2. else .0)
				objet.custom_aabb=AABB(-Vector3.ONE*marge,Vector3.ONE*(2.*marge))
			objet.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
			objet.transform=Transform3D(Basis(Vector3.UP,-pose[3]),Vector3(pose[0],pose[1],pose[2]))
			p.salle.add_child(objet)
	p._coque(uniques)

static func charger_lieu(p:Node3D,cle:String,d:Dictionary) -> bool:
	p.dossier=DOSSIER
	var lots:=[cle]
	if d.has("mobilier"): lots.append(String(d.mobilier))
	for nom:String in lots: p._preparer(nom)
	for nom:String in lots: p._charger(nom,true)
	if not p.banques.has_all(lots):
		for nom:String in lots:p.banques.erase(nom)
		return false
	if d.has("mobilier"):
		var serie:Dictionary=p.banques[d.mobilier]
		var attendu:Dictionary=d.series
		if serie.size()!=attendu.size() or not serie.has_all(attendu.keys()):
			push_error("Banque de séries incomplète · "+cle)
			for nom:String in lots:p.banques.erase(nom)
			return false
		p.banques[cle].merge(serie)
		p.banques.erase(d.mobilier)
	if d.has("finitions_series") and finitions_locales(d,p.banques[cle])==null:
		push_error("Finition de serie invalide · "+cle)
		for nom:String in lots:p.banques.erase(nom)
		return false
	return true

func entrer(p:Node3D,id:int) -> void:
	if acces[id].has("autre_cote"):
		rejoindre(p,int(acces[id].autre_cote),true)
		return
	var cle:String=numeros[id]
	var d:=plan_pour(id)
	if d.is_empty() or not charger_lieu(p,cle,d):
		p.dossier="res://art/passages/"
		p.jeu.interface.hud.avis("Intérieur indisponible    ·    Vérifie les fichiers du jeu")
		return
	p.entree=int(d.id)
	p.site=cle
	p.niveau=0
	p.plan=d
	p.salle=Node3D.new()
	p.salle.name=cle
	p.salle.position=Vector3(d.centre[0],d.centre[1],d.centre[2])
	p.add_child(p.salle)
	p.surface=matiere(d,p.monde.ambiance.bruit)
	for parametre:String in Matieres.PLANS.values():
		p.surface.set_shader_parameter(parametre,p.monde.terre.get_shader_parameter(parametre))
	assembler(p,p.banques[cle])
	p.lanterne=p._foyer("ffe3bd",6.58,1.14)
	p.lanterne.visible=p.lampe_allumee
	p.joueur.camera.environment=ambiance(d)
	p.joueur.mobile.environment=p.joueur.camera.environment
	p.regler()
	p.monde.hide()
	p.monde.set_process(false)
	p.joueur.collision_mask=p.COUCHE
	var lien:Dictionary=acces[id]
	var avant:=axe_interieur(lien)
	var pied:=point_issue(lien)+Vector3.UP*.082-avant*float(lien.get("accueil",2.29))
	var cap:=atan2(avant.x,avant.z)+float(lien.get("orientation_accueil",0.))
	p.joueur.placer(p.salle.position+pied,cap,float(lien.get("regard",.136 if cle=="palais" else -.048)),true)
	p.suivre(p.joueur.camera.global_position,Vector3.ZERO,true)
	p.jeu.interface.hud.guide=null
	p.jeu.son.passage(cle,d)
	p.jeu.interface.hud.lieu(d.nom)
	p.jeu.interface.hud.avis("Tab   Mini-carte    ·    M   Plan    ·    L   Lanterne    ·    E   Sortir au seuil",4.6)
	p.jeu.journal.ecrire("entree_passage",{"site":cle,"repere":id,"plateau":1,"niveau":0})
