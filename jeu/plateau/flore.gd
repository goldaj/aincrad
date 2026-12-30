extends Node3D
## Les plantations du plateau sont adressées au pas de 24 m. La forêt passe
## de 20 essences à deux silhouettes communes aux grandes distances. Le sol
## et les obstacles possèdent des rayons distincts, même pendant le vol.
const Portees = preload("res://rendu/portees.gd")
const Lecture = preload("res://plateau/flore_lecture.gd")
const Matieres = preload("res://rendu/matieres.gd")
const SOURCES = ["bocage","sylve","rives","parcs","sol"]
const MOTTE = ["Fetuque","Canche","Laiche","Fleurette"]
const COUVERT = {0:true,1:true,2:true,3:true}
const SILHOUETTE = ["Bocage_Cime","Epicea_Cime"]
const HORIZON = ["Bocage_Horizon","Epicea_Horizon"]
const SEUIL_HORIZON := 2000.
const NIVEAU = ["Pres","Moyen","Loin","Cime","Pres","Moyen","Pres","Moyen","Loin"]
const CENTRE := Vector2(2834.,-218.)
const PAS := Lecture.PAS
const COURONNE := 10.5
const JARDIN := 38
const PLACE := Vector2(2834.,3062.)
const FLEURS_PLACE := ["Anemone","Pavot","Doree"]
const PAS_ARC := .35/16.
const INCONNU := Vector2i(99999,99999)
enum {ARBRE, BOIS, LOIN, CIME, SOL, TALUS, HERBE, PRES, PRAIRIE}
const PYRAMIDE := [24,48,96,192,24,48,8,12,24]
const MARGES := [5.,12.,25.,36.,5.,12.,3.,5.,8.]
const MAX_REQUETES := 14
const COTE_FUTAIE := 3840

## Un arbre en gros plan peut porter plusieurs dizaines de milliers de
## triangles. Avancer les seuls pieds voisins en tête du tampon puis donner
## leur nombre au MultiMesh évite de soumettre les arbres de la maille entière.
## Le programme des sommets garde la décision exacte dans la zone de recouvrement.
class Relais:
	var sujet: MultiMeshInstance3D
	var lignes: PackedFloat32Array
	var plage: Vector2
	var jardin: bool
	var depart := Vector3.INF
	var marge2 := 0.
	var nombre := -1

	func trier(oeil: Vector3) -> void:
		if depart.distance_squared_to(oeil)<marge2: return
		var fin := 0
		var change := false
		var proche := INF
		var bas := plage.x-3.16
		var haut := plage.y+3.16
		for i in range(0,lignes.size(),16):
			var e := oeil-Vector3(lignes[i+3],lignes[i+7],lignes[i+11])
			e.y-=clampf(e.y,0.,lignes[i+15])
			var r := 7. if jardin else Vector2(lignes[i],lignes[i+8]).length()
			var d := e.length()-r
			var ecart := maxf(d-haut,bas-d) if bas>0. else d-haut
			proche=minf(proche,absf(ecart))
			if ecart>0.: continue
			if i!=fin:
				for k in 16:
					var v := lignes[i+k]
					lignes[i+k]=lignes[fin+k]
					lignes[fin+k]=v
				change=true
			fin+=16
		var nb := fin>>4
		if change: sujet.multimesh.buffer=lignes
		if nb!=nombre:
			nombre=nb
			sujet.multimesh.visible_instance_count=nb
			sujet.visible=nb>0
		depart=oeil
		marge2=proche*proche

class Parcelle:
	var relais: Array[Relais] = []
	var objets: Array[MultiMeshInstance3D] = []
	var octets := 0
	var instances := 0
	var eloignee := false

var monde: Node3D
var trouees:=preload("res://plateau/trouees.gd").new()
var fetuques:=preload("res://plateau/fetuques.gd").new()
var libre: Texture2D
var octets_futaie := 0
var info: Dictionary
var table := Lecture.new()
var modeles: Dictionary = {}
var variantes: Dictionary = {}
var arcs_fleuris: Dictionary = {}
var matieres: Dictionary = {}
var gabarits: Dictionary = {}
var mailles: Array = []
var niveaux: Array[Vector2] = []
var appuis: Dictionary = {}
var pied_actuel := INCONNU
var options := Vector4(-1.,-1.,-1.,-1.)
var ombres := 2
var horizon := 750.
var detail := 0.
var actifs: Dictionary = {}
var demandes: Dictionary = {}
var zone: Dictionary = {}
var attente: Array[Vector3i] = []
var a_poser: Array = []
var retraits: Array[Vector3i] = []
var lecteur: Lecture
var travail := -1
var derniere_vue := Vector3.INF
var perimetre := 0.
var erreurs := 0
var entrees := 0
var sorties := 0
var lots := 0
var instances := 0
var cimes_horizon := 0
var cout_us := 0
var pic_us := 0
var cout_io_us := 0
var pic_io_us := 0
var octets_lus := 0
var octets := 0
var maximum_octets := 0
var maximum_lots := 0
var troncs := 0
var rochers := 0
var manques := 0
var rattrapages := 0
var pic_rattrapage_us := 0
var garde := INCONNU
var precedente := Vector3.INF
var ancre_retour := INCONNU
var budget_us := 1050
var nb_par_bande := PackedInt32Array()
var objectif := 0.
var niveaux_sol := Vector2(INF,-INF)

func _erreur(cause: String) -> void:
	erreurs+=1
	push_error("Flore du plateau · "+cause)

func _matiere(id: int,modele: Shader) -> ShaderMaterial:
	var mat := ShaderMaterial.new()
	mat.shader=modele
	matieres[id]=mat
	mat.set_shader_parameter("plateau",monde.plateau.hauteurs)
	mat.set_shader_parameter("regions",monde.plateau.masque)
	if modele==preload("res://plateau/flore_vive.gdshader"):
		mat.set_shader_parameter("bruit",monde.ambiance.bruit)
		for plan in Matieres.PLANS.values():
			mat.set_shader_parameter(plan,monde.terre.get_shader_parameter(plan))
	elif modele==preload("res://plateau/flore_cimes.gdshader"):
		mat.set_shader_parameter("feuillage",preload("res://art/feuillage.png"))
		mat.set_shader_parameter("ramures",preload("res://art/ramures.png"))
		mat.set_shader_parameter("pigments",monde.terre.get_shader_parameter("pigments"))
		mat.set_shader_parameter("cimes",id==CIME)
	else:
		mat.set_shader_parameter("gazon_libre",libre)
		mat.set_shader_parameter("parvis",monde.plateau.parvis)
		mat.set_shader_parameter("usure",monde.plateau.usure)
	return mat

func _surfaces() -> void:
	var proche := preload("res://plateau/flore_vive.gdshader")
	_matiere(ARBRE,proche)
	for id in [BOIS,LOIN,CIME]: _matiere(id,preload("res://plateau/flore_cimes.gdshader"))
	for id in [SOL,TALUS]:
		_matiere(id,proche).set_shader_parameter("sous_bois",true)
		_matiere(id+10,proche).set_shader_parameter("pierre",true)
		_matiere(id+20,proche).set_shader_parameter("jardin",true)
	for id in [HERBE,PRES]:
		for famille in MOTTE.size():
			var m := _matiere(id+famille*10,preload("res://plateau/flore_brins.gdshader"))
			m.set_shader_parameter("famille",famille)
			m.set_shader_parameter("brin_fin",id==HERBE)
	var pre:=_matiere(PRAIRIE,preload("res://plateau/flore_brins.gdshader"))
	pre.set_shader_parameter("famille",4)
	pre.set_shader_parameter("brin_fin",false)

func _pied_modele(x: float, z: float, parent: int) -> Vector3i:
	# Adresse au centimètre, commune au JSON et aux matrices simple précision.
	return Vector3i(roundi(100.*x),parent,roundi(100.*z))

func initialiser(paysage: Node3D) -> void:
	name="Flore"
	monde=paysage
	info=monde._json("flore")
	if info.get("schema","")!="aincrad.flore/1" or int(info.get("plateau",0))!=1 or int(info.pas)!=PAS:
		_erreur("Registre incompatible")
		return
	if not table.ouvrir(info):
		_erreur(table.erreur)
		return
	var grille: Dictionary=info.get("gazon",{})
	var taille:=int(grille.get("cote",-1))
	if taille!=monde.plateau.COTE or grille.get("format","")!="R8":
		_erreur("Grille d'exclusion des brins incompatible")
		return
	var gazon:=FileAccess.get_file_as_bytes("res://monde/flore_gazon.bin").decompress(taille*taille,FileAccess.COMPRESSION_DEFLATE)
	if gazon.size()!=taille*taille:
		_erreur("Grille d'exclusion des brins incomplète")
		return
	libre=ImageTexture.create_from_image(Image.create_from_data(taille,taille,false,Image.FORMAT_R8,gazon))
	for tuile in monde.plateau.description.tuiles:
		niveaux_sol.x=minf(niveaux_sol.x,tuile[2])
		niveaux_sol.y=maxf(niveaux_sol.y,tuile[3])
	for famille in SOURCES:
		var modele: PackedScene=load("res://art/flore_"+famille+".glb")
		if not modele:
			_erreur("Collection indisponible · "+famille)
			return
		var pepiniere := modele.instantiate()
		for piece: MeshInstance3D in pepiniere.find_children("*","MeshInstance3D",true,false):
			var nom := String(piece.name).trim_prefix("Modele_")
			if modeles.has(nom) or piece.mesh==null or piece.mesh.get_surface_count()!=1:
				_erreur("Gabarit invalide · "+nom)
			modeles[nom]=piece.mesh
		pepiniere.free()
	for id in info.noms.size():
		for suffixe in (["Pres","Moyen","Loin"] if id<Lecture.TRONCS else ["Pres","Moyen"]):
			var modele: String=info.noms[id]+"_"+suffixe
			if not modeles.has(modele): _erreur("Gabarit absent · "+modele)
	for forme: Dictionary in info.get("variantes",[]):
		var cle:=_pied_modele(forme.x,forme.z,forme.parent)
		if variantes.has(cle) or cle.y<0 or cle.y>=Lecture.TRONCS:
			_erreur("Variante de plantation invalide · "+str(cle))
			return
		for suffixe in ["Pres","Moyen","Loin"]:
			if not modeles.has(forme.nom+"_"+suffixe): _erreur("Variante absente · "+forme.nom)
		variantes[cle]=forme.nom
	for indice in info.arcs_fleuris: arcs_fleuris[int(indice)]=true
	for fleur: String in FLEURS_PLACE:
		for suffixe in ["Pres","Moyen"]:
			if not modeles.has("Place"+fleur+"_"+suffixe): _erreur("Fleur absente · "+fleur)
	for nom in MOTTE:
		for suffixe in ["Pres","Moyen"]:
			if not modeles.has(nom+"_"+suffixe): _erreur("Graminée absente · "+nom)
	for nom in SILHOUETTE+HORIZON:
		if not modeles.has(nom): _erreur("Silhouette absente · "+nom)
	if not modeles.has("Prairie_Loin"): _erreur("Prairie absente")
	nb_par_bande.resize(NIVEAU.size())
	_surfaces()

func _gabarit(famille: int,profil: int) -> void:
	# La position locale d'une motte est commune aux deux définitions.
	# Les variations de la motte dépendent ensuite de sa position absolue.
	var densite: float=[.66,.983,1.52,1.982,2.426][profil]
	var rng := RandomNumberGenerator.new()
	rng.seed=613139+famille*21
	# Les mailles de 8 et de 12 m contiennent les mêmes groupes de 4 m.
	# Un passage au maillage éloigné ne change pas le pied de la touffe.
	var pieds:=PackedVector2Array()
	var nombre:=maxi(1,roundi(16.*densite*[1.,.43,.197,.278,.173][famille]))
	for i in nombre:
		var pied:=Vector2(rng.randf(),rng.randf())*4.
		pieds.append(pied.snapped(Vector2.ONE/512.))
	for bande in ([PRAIRIE] if famille==4 else [HERBE,PRES]):
		var cote: int=mailles[bande]
		var nb:=nombre*(cote>>2)*(cote>>2)
		var mm:=MultiMesh.new()
		mm.transform_format=MultiMesh.TRANSFORM_3D
		mm.mesh=modeles["Prairie_Loin" if bande==PRAIRIE else MOTTE[famille]+"_"+NIVEAU[bande]]
		mm.instance_count=nb
		var lignes:=PackedFloat32Array()
		lignes.resize(nb*12)
		var a:=0
		for x in range(0,cote,4):
			for z in range(0,cote,4):
				for pied in pieds:
					lignes[a]=1.
					lignes[a+3]=x+pied.x
					lignes[a+5]=1.
					lignes[a+10]=1.
					lignes[a+11]=z+pied.y
					a+=12
		mm.buffer=lignes
		gabarits[PRAIRIE if bande==PRAIRIE else bande+10*famille]=mm

func _limites(o: Dictionary) -> void:
	var q:=int(o.vegetation)
	ombres=int(o.ombres)
	detail=Portees.detail(o)
	horizon=float(o.horizon)
	mailles=PYRAMIDE.duplicate()
	# Éviter les millions de nœuds de 8 m dans le cas du plein détail
	# sur le disque entier. Les instances et leurs coordonnées sont partagées.
	if detail>=90.:
		var cote:=48 if detail<400. else 96 if detail<1400. else 192
		for id in [ARBRE,BOIS,LOIN,SOL,TALUS]:
			mailles[id]=maxi(mailles[id],cote)
		mailles[HERBE]=mini(96,cote)
		mailles[PRES]=mailles[HERBE]
		mailles[PRAIRIE]=mailles[HERBE]
	var proche:=minf(horizon,detail+[8.,10.,13.,19.,27.][q])
	var bois:=minf(horizon,detail+[48.,54.,67.,97.,165.][q])
	var loin:=minf(horizon,detail+[135.,161.,218.,309.,476.][q])
	var sol:=minf(horizon,detail+[7.,10.,14.,21.,31.][q])
	var talus:=minf(horizon,detail+[26.,34.,47.,69.,93.][q])
	var roche:=minf(horizon,detail+[64.,81.,102.,148.,227.][q])
	var fins:=minf(horizon,detail+[3.7,5.1,7.63,10.,15.][q])
	var herbes:=minf(horizon,detail+[13.,19.,27.,35.,54.][q])
	var prairie:=minf(horizon,detail+[26.,43.,65.,89.,126.][q])
	niveaux=[Vector2(-1.,proche),Vector2(proche,bois),Vector2(bois,loin),Vector2(loin,horizon),
		Vector2(-1.,sol),Vector2(sol,roche),Vector2(-1.,fins),Vector2(fins,herbes),
		Vector2(detail+.429*(herbes-detail),prairie)]
	for id: int in matieres:
		var mat: ShaderMaterial=matieres[id]
		var lim:=niveaux[id%10]
		if id==TALUS: lim.y=talus
		if lim.y>lim.x: lim.y=Portees.portee_shader(lim.y)
		mat.set_shader_parameter("relais",lim)
		if id%10>=HERBE: mat.set_shader_parameter("herbes",(prairie if id==PRAIRIE else herbes)-detail)
	var densite:=4 if detail>0. else q
	for famille in MOTTE.size()+1: _gabarit(famille,densite)

func _regler_ombres_futaie() -> void:
	# La pente du dernier fondu dynamique vient de la lumière déjà réglée.
	var lumiere: DirectionalLight3D=monde.ambiance.soleil
	var fin:=lumiere.directional_shadow_max_distance
	var debut:=fin*lumiere.directional_shadow_fade_start
	var borne:=Portees.portee_shader(horizon)
	var bois:=borne if detail>0. or ombres==4 else niveaux[BOIS].y
	# Inutile de réserver l'atlas si les cascades vont jusqu'à l'horizon.
	if ombres==0 or not lumiere.shadow_enabled or minf(bois,debut)>=horizon:
		monde.terre.set_shader_parameter("portees_futaie",Vector4.ZERO)
		monde.terre.set_shader_parameter("empreinte_futaie",null)
		octets_futaie=0
		return
	if octets_futaie==0:
		var taille:=COTE_FUTAIE*COTE_FUTAIE*2
		var donnees: PackedByteArray=monde.plateau._ouvrir("ombres_futaie",taille)
		if donnees.size()!=taille:
			_erreur("Grille des ombres de futaie incomplète")
			return
		var image:=Image.create_from_data(COTE_FUTAIE,COTE_FUTAIE,false,Image.FORMAT_RG8,donnees)
		if image.generate_mipmaps()!=OK:
			_erreur("Pyramide des ombres de futaie incomplète")
			return
		octets_futaie=image.get_data_size()
		monde.terre.set_shader_parameter("empreinte_futaie",ImageTexture.create_from_image(image))
	monde.terre.set_shader_parameter("portees_futaie",Vector4(debut,fin,borne,Portees.portee_shader(niveaux[TALUS].y)))
	monde.terre.set_shader_parameter("fin_bois_futaie",bois)

func regler(o: Dictionary) -> void:
	if erreurs: return
	var opt:=Vector4(o.horizon,Portees.detail(o),o.vegetation,o.ombres)
	if opt!=options:
		options=opt
		_vider()
		_limites(o)
		_regler_ombres_futaie()
	trouees.regler(monde.ambiance.soleil.global_basis.z,o)
	fetuques.regler(o,niveaux[PRES].y,monde.ambiance.soleil.global_basis.z)
	budget_us=720 if get_viewport().use_xr else 1050
	for id: int in matieres:
		var mat: ShaderMaterial=matieres[id]
		mat.set_shader_parameter("limite",horizon)
		mat.set_shader_parameter("plein_detail",Portees.portee_shader(detail))
		mat.set_shader_parameter("soleil",monde.ambiance.soleil.global_basis.z)
		mat.set_shader_parameter("vent",o.vent)
		mat.set_shader_parameter("soir",o.soir)
		if id%10 in [ARBRE,SOL,TALUS]:
			mat.set_shader_parameter("qualite",4 if detail>0. else Portees.niveau(o))

func _ombre(bande: int) -> GeometryInstance3D.ShadowCastingSetting:
	var seuil:=3 if bande>=HERBE else 1
	var demande:=ombres>=seuil and (bande not in [CIME,LOIN] or detail>0. or ombres==4)
	return GeometryInstance3D.SHADOW_CASTING_SETTING_ON if demande else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF

func _au_loin(cle: Vector3i,vue: Vector3,deja: bool) -> bool:
	# Une maille entière doit dépasser 2 km au-delà du plein détail.
	# La demi-diagonale, le rayon des couronnes et 94 m de battement
	# protègent le changement de silhouette à l'approche du secteur.
	var cote: float=mailles[CIME]
	var centre:=Vector3((cle.x+.5)*cote,clampf(vue.y,niveaux_sol.x,niveaux_sol.y+52.),(cle.z+.5)*cote)
	var borne:=detail+SEUIL_HORIZON+cote*.708+COURONNE+(.0 if deja else 94.)
	return vue.distance_squared_to(centre)>borne*borne

func _changer_cimes(cle: Vector3i,secteur: Parcelle,vue: Vector3,force: bool) -> void:
	var loin:=_au_loin(cle,vue,secteur.eloignee and not force)
	if secteur.eloignee==loin: return
	# Le tampon de matrices est déjà en place, seul le maillage change.
	var source:=SILHOUETTE if loin else HORIZON
	var cible:=HORIZON if loin else SILHOUETTE
	for objet in secteur.objets:
		var type:=0 if objet.multimesh.mesh==modeles[source[0]] else 1
		objet.multimesh.mesh=modeles[cible[type]]
	secteur.eloignee=loin
	cimes_horizon+=secteur.instances if loin else -secteur.instances

# Grandes mailles seulement. Chaque germe est dans un motif de 4 m,
# sa racine bouge au plus de 0,2635 m sur chaque axe dans flore_brins.
# Une seule composante doit exclure tout le rectangle des texels de
# l'interpolation linéaire. Les zones mixtes conservent tous leurs lots.
func _sans_gazon(base: Vector2, cote: int) -> bool:
	var centre:=base+Vector2.ONE*(.5*cote)
	var demi:=Vector2.ONE*(.5*cote+.30)
	var bord:=(centre-CENTRE).abs()-demi
	if bord.max(Vector2.ZERO).length()>4999.3: return true
	if (centre.abs()+demi).length()<321.9: return true
	var terrain: Node3D=monde.plateau
	var image: Image=terrain.couleurs
	var p: Vector2=base-terrain.ORIGINE
	var debut:=Vector2i(((p-Vector2.ONE*.30)/terrain.PAS-Vector2.ONE*.5).floor()).max(Vector2i.ZERO)
	var fin:=Vector2i(((p+Vector2.ONE*(cote+.30))/terrain.PAS-Vector2.ONE*.5).floor())+Vector2i(2,2)
	fin=fin.min(image.get_size())
	if image.get_format()!=Image.FORMAT_RGBA8 or debut.x>=fin.x or debut.y>=fin.y: return false
	var c:=image.get_pixelv(debut)
	if c.a<.25 and c.r<.43 and c.g<.43: return false
	# Parcourir les octets uniquement si le premier texel est masqué.
	# A dès 64/255, R ou V dès 110/255. B module la variété dans le shader.
	var texels:=image.get_region(Rect2i(debut,fin-debut)).get_data()
	# L’image a des mipmaps, le shader lit uniquement le niveau zéro.
	var taille:=(fin.x-debut.x)*(fin.y-debut.y)*4
	if texels.size()<taille: return false
	for canal: int in [3,0,1]:
		var seuil:=64 if canal==3 else 110
		var masque:=true
		for i in range(canal,taille,4):
			if texels[i]<seuil:
				masque=false
				break
		if masque: return true
	return false

# Le sol du shader est interpolé entre les sommets du relief. Garder les
# extrêmes de toutes les tuiles touchées, la canche dressée, la largeur
# des feuilles, le pas et le vent. Le moteur teste chaque vue et ses ombres.
func _volume_brins(p: Vector3, cote: int) -> AABB:
	var terrain: Node3D=monde.plateau
	var q: Vector2=Vector2(p.x,p.z)-terrain.ORIGINE
	var debut:=Vector2i(((q-Vector2.ONE*3.)/terrain.METRES).floor())
	var fin:=Vector2i(((q+Vector2.ONE*(cote+3.))/terrain.METRES).floor())
	var bas:=INF
	var haut:=-INF
	for z in range(debut.y,fin.y+1):
		for x in range(debut.x,fin.x+1):
			var limites: Vector2=terrain.grille.get(Vector2i(x,z),niveaux_sol)
			bas=minf(bas,limites.x)
			haut=maxf(haut,limites.y)
	return AABB(Vector3(-3.,bas-p.y-2.,-3.),Vector3(cote+6.,haut-bas+10.,cote+6.))

func _parterre(lignes: PackedFloat32Array,dalle: bool) -> void:
	# Le semis conserve le centre de chaque bouquet et son échelle. Seule sa
	# présentation tient compte du débord des feuilles à la limite du pavé.
	for i in range(0,lignes.size(),16):
		var pied:=Vector2(lignes[i+3],lignes[i+11])-PLACE
		var a:=fposmod(pied.angle(),TAU)
		var arc:=floori(a*12./TAU)
		var t:=(a-arc*TAU/12.-.08)/PAS_ARC
		var rang:=floori(t)
		var indice:=16*arc+rang
		var debut:=rang==0 or not arcs_fleuris.has(indice-1)
		var fin:=rang==15 or not arcs_fleuris.has(indice+1)
		if dalle:
			# Masquer les traverses internes, garder celles des deux bouts.
			lignes[i+12]=float(debut)
			lignes[i+13]=float(fin)
			continue
		var r:=pied.length()
		var emprise:=.52*lignes[i+5]
		var bord:=maxf(.0,emprise-.46)
		var dr:=(clampf(136.38-r,.0,1.04)-clampf(r-145.62,.0,1.04))*bord/1.04
		var sortie:=(.303+emprise)/(PAS_ARC*r)
		var da:=.0
		if debut: da+=PAS_ARC*sortie*maxf(.0,1.-(t-rang)/.89)
		if fin: da-=PAS_ARC*sortie*maxf(.0,1.-(rang+1.-t)/.89)
		if da==.0 and dr==.0: continue
		var pose:=PLACE+Vector2.from_angle(a+da)*(r+dr)
		lignes[i+3]=pose.x
		lignes[i+7]=monde.altitude(Vector3(pose.x,0.,pose.y))+.061
		lignes[i+11]=pose.y

func _poser(cle: Vector3i,groupes: Dictionary) -> void:
	if actifs.has(cle): return
	var secteur:=Parcelle.new()
	var id:=cle.y
	var ombre:=_ombre(id)
	var origine:=Vector3.ZERO
	var volume:=AABB()
	if id>=HERBE:
		var cote: int=mailles[id]
		origine=Vector3(cle.x*cote,0.,cle.z*cote)
		if cote>=48 and _sans_gazon(Vector2(origine.x,origine.z),cote):
			actifs[cle]=secteur
			return
		origine.y=monde.altitude(origine+Vector3(.5*cote,0.,.5*cote))
		volume=_volume_brins(origine,cote) if cote>=48 else AABB(Vector3(-.91,-cote,-.91),Vector3(cote+1.82,2.*cote+2.,cote+1.82))
	if id==CIME and horizon>detail+SEUIL_HORIZON:
		secteur.eloignee=_au_loin(cle,derniere_vue,false)
	for type: int in groupes:
		var mm: MultiMesh
		var materiau:=id
		var lignes: PackedFloat32Array
		if id>=HERBE:
			materiau+=type*10
			mm=gabarits[materiau]
		else:
			var nom: String=(HORIZON[type] if secteur.eloignee else SILHOUETTE[type]) if id==CIME else info.noms[type]+"_"+NIVEAU[id]
			lignes=groupes[type]
			if (id<CIME and type==Lecture.TILLEUL) or (id==CIME and type==0 and Lecture.case_de_place(cle,mailles[id])):
				# Tester le pied et jamais la cellule entière. À faible densité les
				# autres tilleuls peuvent partager le même lot de 192 m.
				for i in range(0,lignes.size(),16):
					if not Lecture.arbre_de_place(lignes[i+3],lignes[i+11]):continue
					var autres:=lignes.slice(0,i)
					autres.append_array(lignes.slice(i+16))
					lignes=autres
					break
				if lignes.is_empty():continue
			# Les variantes ont un lot individuel, contrôlé à la fabrication
			# jusque dans les cellules de 192 m. Les appuis se lisent séparément.
			if id<CIME and lignes.size()==16:
				var pied:=_pied_modele(lignes[3],lignes[11],type)
				if variantes.has(pied): nom=variantes[pied]+"_"+NIVEAU[id]
			if id==SOL or id==TALUS:
				if type<Lecture.TRONCS+Lecture.PIERRES: materiau+=10
				elif type==JARDIN or type==JARDIN+1: materiau+=20
				# Les groupes cultivés sont distincts des groupes sauvages
				# de la même espèce, y compris au pas maximum de 192 m.
				if type==JARDIN:
					lignes=lignes.duplicate()
					_parterre(lignes,true)
				elif info.noms[type] in FLEURS_PLACE and absf(Vector2(lignes[3],lignes[11]).distance_to(PLACE)-141.)<5.67:
					nom="Place"+nom
					lignes=lignes.duplicate()
					_parterre(lignes,false)
			mm=MultiMesh.new()
			mm.transform_format=MultiMesh.TRANSFORM_3D
			mm.use_custom_data=true
			mm.mesh=modeles[nom]
			mm.instance_count=lignes.size()>>4
			mm.buffer=lignes
			secteur.octets+=lignes.size()*4
		var objet:=MultiMeshInstance3D.new()
		objet.multimesh=mm
		objet.material_override=matieres[materiau]
		objet.cast_shadow=ombre
		if id>=HERBE:
			objet.custom_aabb=volume
		elif id in [ARBRE,BOIS,SOL,TALUS] and detail<horizon:
			objet.extra_cull_margin=2.06 if id<SOL else .518
			var selection:=Relais.new()
			selection.sujet=objet
			selection.lignes=lignes
			selection.plage=matieres[materiau].get_shader_parameter("relais")
			selection.jardin=type==JARDIN or type==JARDIN+1 or info.noms[type]=="Treille"
			selection.trier(derniere_vue)
			secteur.relais.append(selection)
		else:
			objet.extra_cull_margin=4.
		objet.position=origine
		secteur.instances+=mm.instance_count
		secteur.objets.append(objet)
		add_child(objet)
	actifs[cle]=secteur
	if secteur.instances==0: return
	nb_par_bande[id]+=1
	entrees+=1
	lots+=secteur.objets.size()
	instances+=secteur.instances
	if secteur.eloignee: cimes_horizon+=secteur.instances
	octets+=secteur.octets
	maximum_octets=maxi(maximum_octets,octets)
	maximum_lots=maxi(maximum_lots,lots)

func _restituer(cle: Vector3i) -> void:
	var secteur: Parcelle=actifs[cle]
	actifs.erase(cle)
	if secteur.instances==0: return
	for objet in secteur.objets: objet.free()
	nb_par_bande[cle.y]-=1
	sorties+=1
	lots-=secteur.objets.size()
	instances-=secteur.instances
	if secteur.eloignee: cimes_horizon-=secteur.instances
	octets-=secteur.octets

func _memoire(lecture: Lecture) -> bool:
	octets_lus+=lecture.octets
	cout_io_us=lecture.duree
	pic_io_us=maxi(pic_io_us,cout_io_us)
	if not lecture.erreur.is_empty():
		_erreur(lecture.erreur)
		return false
	return true

func _collisions(pied: Vector3) -> void:
	var ancre:=Vector2i(floori(pied.x/PAS),floori(pied.z/PAS))
	if ancre==pied_actuel: return
	var nouveaux: Dictionary={}
	var lecture: Lecture=table.lot()
	for x in range(ancre.x-1,ancre.x+2):
		for z in range(ancre.y-1,ancre.y+2):
			var cle:=Vector2i(x,z)
			if appuis.has(cle): continue
			nouveaux[cle]=[null,0,0]
			for i in 2:
				if table.adresse(x,z,i):
					lecture.ajouter(Vector3i(x,i,z),1,i==1)
	if not lecture.lots.is_empty():
		lecture.lire()
		if not _memoire(lecture): return
	for bloc in lecture.reponse:
		var cle:=Vector2i(bloc[0].x,bloc[0].z)
		var entree: Array=nouveaux[cle]
		for id: int in bloc[1]:
			if id>=Lecture.TRONCS+Lecture.PIERRES: continue
			var lignes: PackedFloat32Array=bloc[1][id]
			var arbre:=id<Lecture.TRONCS
			for i in range(0,lignes.size(),16):
				var r:=Vector2(lignes[i],lignes[i+8]).length()
				var q:=lignes[i+5]
				var p:=Vector3(lignes[i+3],lignes[i+7],lignes[i+11])
				var h: float
				if arbre:
					r*=float(info.troncs[id])
					h=minf(6.,lignes[i+15]*.63)
					entree[1]+=1
					troncs+=1
				else:
					if r<.51: continue
					r*=float(info.rochers[id-Lecture.TRONCS])
					h=q*float(info.hauteurs_rochers[id-Lecture.TRONCS])
					entree[2]+=1
					rochers+=1
				if entree[0]==null:
					var corps:=StaticBody3D.new()
					corps.collision_layer=2
					corps.collision_mask=0
					entree[0]=corps
				monde._cylindre(entree[0],p+Vector3.UP*(.5*h-.093),r,h+.186)
	# Rendre les formes disponibles dès le premier contrôle de capsule au
	# retour du vol, en attachant uniquement les corps complètement montés.
	for entree: Array in nouveaux.values():
		if entree[0]!=null: add_child(entree[0])
	for cle: Vector2i in appuis.keys():
		if absi(ancre.x-cle.x)<=1 and absi(ancre.y-cle.y)<=1: continue
		var entree: Array=appuis[cle]
		if entree[0]!=null: entree[0].free()
		troncs-=entree[1]
		rochers-=entree[2]
		appuis.erase(cle)
	appuis.merge(nouveaux)
	pied_actuel=ancre

func _demandes(oeil: Vector3,avance: Vector2,force: bool) -> void:
	# La caméra détermine les plantations. Le marcheur garde ses obstacles.
	# Limiter le nombre de nouveaux lots par image, même au premier vol en Max.
	var p:=Vector2(oeil.x,oeil.z)
	var ici:=p.distance_to(CENTRE)
	var a_venir: Dictionary={}
	var file: Array[Vector3i]=[]
	var priorite: Dictionary={}
	var haut:=absf(oeil.y-monde.altitude(oeil))
	var deplacement:=avance.length_squared()
	var futur:=p+avance
	for bande in NIVEAU.size():
		var lim:=niveaux[bande]
		if lim.x>=lim.y: continue
		var cote: int=mailles[bande]
		var marge: float=MARGES[bande]
		var debord:=COURONNE if bande<SOL else 7. if bande<HERBE else .55
		var seuil:=minf(lim.y,perimetre)+marge+debord
		# La cime la plus haute reste sous 52 m dans la pépinière. En vol,
		# ne pas traiter les petites plantes quand le plateau entier est trop bas.
		var hauteur:=52. if bande<SOL else 5.
		var vertical:=maxf(.0,maxf(oeil.y-niveaux_sol.y-hauteur,niveaux_sol.x-oeil.y)-8.)
		if vertical>=seuil: continue
		seuil=sqrt(seuil*seuil-vertical*vertical)
		var debut:=maxf(.0,lim.x-marge-haut-64.)
		if seuil+5000.<ici or debut>seuil+cote: continue
		var ix:=floori((minf(p.x,futur.x)-seuil)/cote)
		var iz:=floori((minf(p.y,futur.y)-seuil)/cote)
		var jx:=floori((maxf(p.x,futur.x)+seuil)/cote)
		var jz:=floori((maxf(p.y,futur.y)+seuil)/cote)
		ix=maxi(ix,floori((CENTRE.x-5000.)/cote))
		iz=maxi(iz,floori((CENTRE.y-5000.)/cote))
		jx=mini(jx,floori((CENTRE.x+5000.)/cote))
		jz=mini(jz,floori((CENTRE.y+5000.)/cote))
		var demi:=cote*.5
		var bord:=cote*.708
		var d2:=seuil*seuil
		var d1:=maxf(.0,debut-bord)
		for x in range(ix,jx+1):
			var dx:=maxf(.0,absf(x*cote+demi-p.x)-demi)
			for z in range(iz,jz+1):
				var dz:=maxf(.0,absf(z*cote+demi-p.y)-demi)
				var centre:=Vector2(x*cote+demi,z*cote+demi)
				if dx*dx+dz*dz>d2:
					if deplacement<.01: continue
					var t:=clampf((centre-p).dot(avance)/deplacement,.0,1.)
					if centre.distance_to(p+avance*t)>seuil+bord: continue
				var distance2:=centre.distance_squared_to(p)
				if distance2<d1*d1 or centre.distance_to(CENTRE)>5000.+bord: continue
				if centre.length()+bord<(322. if bande>=HERBE else 332.): continue
				var cle:=Vector3i(x,bande,z)
				a_venir[cle]=true
				if actifs.has(cle) or demandes.has(cle): continue
				file.append(cle)
				priorite[cle]=dx*dx+dz*dz
	# Les seuls pieds de la promenade en attente restent auprès du marcheur
	# pendant le vol. Leur matière masque les géométries éloignées de l'œil.
	ancre_retour=pied_actuel
	if p.distance_to(Vector2(pied_actuel)*PAS)>36.:
		for case_sol: Vector2i in appuis:
			for bande in [ARBRE,SOL]:
				var cote: int=mailles[bande]
				var cle:=Vector3i(floori(case_sol.x*PAS/float(cote)),bande,floori(case_sol.y*PAS/float(cote)))
				if a_venir.has(cle): continue
				a_venir[cle]=true
				if actifs.has(cle) or demandes.has(cle): continue
				file.append(cle)
				priorite[cle]=10000.
	zone=a_venir
	retraits.clear()
	for cle: Vector3i in actifs:
		if zone.has(cle):
			if cle.y==CIME and horizon>detail+SEUIL_HORIZON:
				_changer_cimes(cle,actifs[cle],oeil,force)
			continue
		if not force:
			var taille: float=mailles[cle.y]
			var centre:=(Vector2(cle.x,cle.z)+Vector2(.5,.5))*taille
			var plage:=niveaux[cle.y]
			var d:=centre.distance_to(p)
			var marge: float=MARGES[cle.y]+taille*.981+COURONNE
			if d<plage.y+marge and d>plage.x-haut-64.-marge: continue
		# Une sortie différée n'efface jamais le prochain relais à l'entrée.
		retraits.append(cle)
	file.sort_custom(func(a,b): return priorite[a]>priorite[b])
	attente=file
	derniere_vue=oeil

func _proteger(oeil: Vector3) -> void:
	# La marche laisse normalement le temps au fil de lecture de préparer
	# les voisins. Un déplacement instantané exige au moins la maille touchée.
	var depart:=Time.get_ticks_usec()
	var p:=Vector2(oeil.x,oeil.z)
	if p.length()<282. or p.distance_to(CENTRE)>5030.: return
	if absf(oeil.y-monde.altitude(oeil))>49.: return
	var tache: Lecture=table.lot()
	var urgent: Array[Vector3i]=[]
	for bande in [ARBRE,SOL,HERBE]:
		var cote: int=mailles[bande]
		var rayon:=3.+(COURONNE if bande==ARBRE else 1.)
		for x in range(floori((p.x-rayon)/cote),floori((p.x+rayon)/cote)+1):
			for z in range(floori((p.y-rayon)/cote),floori((p.y+rayon)/cote)+1):
				var cle:=Vector3i(x,bande,z)
				if actifs.has(cle) or not zone.has(cle): continue
				urgent.append(cle)
				if bande==HERBE:
					_poser(cle,COUVERT)
				else:
					tache.ajouter(cle,cote/PAS,bande==SOL)
	if urgent.is_empty(): return
	if not tache.lots.is_empty():
		tache.lire()
		if _memoire(tache):
			for bloc in tache.reponse: _poser(bloc[0],bloc[1])
	for cle in urgent:
		if not actifs.has(cle): manques+=1
		else: rattrapages+=1
	pic_rattrapage_us=maxi(pic_rattrapage_us,Time.get_ticks_usec()-depart)

func _deposer(lecture: Lecture) -> void:
	if not _memoire(lecture): return
	for bloc in lecture.reponse:
		if zone.has(bloc[0]): a_poser.append(bloc)
		else: demandes.erase(bloc[0])

func _ouvrir_lot(force: bool) -> void:
	lecteur=table.lot()
	var poids:=0
	while not attente.is_empty() and lecteur.lots.size()<MAX_REQUETES and poids<260:
		var cle: Vector3i=attente.pop_back()
		if actifs.has(cle): continue
		var cote:=int(mailles[cle.y])
		demandes[cle]=true
		if cle.y>=HERBE:
			a_poser.append([cle,{0:true} if cle.y==PRAIRIE else COUVERT])
			poids+=29
		else:
			var cellules:=cote/PAS
			lecteur.ajouter(cle,cellules,cle.y>=SOL,cle.y==CIME)
			poids+=cellules*cellules
	if lecteur.lots.is_empty(): return
	if force:
		lecteur.lire()
		_deposer(lecteur)
	else:
		travail=WorkerThreadPool.add_task(lecteur.lire,false,"Plantations du plateau")
		if travail<0: _erreur("Lecture non planifiée")

func _joindre() -> bool:
	if travail<0: return true
	var code:=WorkerThreadPool.wait_for_task_completion(travail)
	travail=-1
	if code==OK: return true
	_erreur("Lecture du semis · "+error_string(code))
	return false

func _recevoir(force: bool) -> bool:
	if travail<0: return true
	if not force and not WorkerThreadPool.is_task_completed(travail): return false
	if not _joindre(): return false
	_deposer(lecteur)
	lecteur=null
	return true

func _traiter(force: bool,fin: int) -> void:
	var sortants:=mini(24,ceili(retraits.size()*.38))
	var liberes:=0
	while not erreurs and (force or Time.get_ticks_usec()<fin):
		var pret:=_recevoir(force)
		# Lancer la lecture suivante avant les retraits. Ils peuvent être
		# nombreux au demi-tour en vol. Le fil de travail reste alors utile.
		if pret and not attente.is_empty() and a_poser.size()<5: _ouvrir_lot(force)
		if not retraits.is_empty() and (liberes<sortants or a_poser.is_empty()):
			_restituer(retraits.pop_back())
			liberes+=1
			continue
		if not a_poser.is_empty():
			var bloc: Array=a_poser.pop_back()
			demandes.erase(bloc[0])
			if zone.has(bloc[0]): _poser(bloc[0],bloc[1])
			if not retraits.is_empty(): _restituer(retraits.pop_back())
		elif not force or attente.is_empty(): return

func _disque_cimes(vue: Vector3) -> bool:
	# Simple cas du disque entièrement chargé, au-dessus ou sous la couche
	# des dernières cimes. Aucun profil de détail plus proche ne peut entrer.
	if not vue.is_finite(): return false
	if Vector2(vue.x,vue.z).distance_squared_to(Vector2(pied_actuel)*PAS)<=1296.: return false
	var vertical:=absf(vue.y-clampf(vue.y,niveaux_sol.x,niveaux_sol.y+52.))
	if vertical<=detail+SEUIL_HORIZON+.708*mailles[CIME]+COURONNE+94.: return false
	return perimetre>=vue.distance_to(Vector3(CENTRE.x,0.,CENTRE.y))+5100.

func suivre(oeil: Vector3,pied: Vector3,force: bool=false) -> void:
	if erreurs or niveaux.is_empty(): return
	var debut:=Time.get_ticks_usec()
	trouees.suivre(self,monde,oeil,force)
	fetuques.suivre(self,oeil,pied,force)
	_collisions(pied)
	for bande in [HERBE,PRES]:
		for i in MOTTE.size():
			matieres[bande+10*i].set_shader_parameter("marcheur",pied)
	matieres[PRAIRIE].set_shader_parameter("marcheur",pied)
	if perimetre==0.: perimetre=minf(horizon,860. if detail<80. else 196.)
	objectif=minf(horizon,oeil.distance_to(Vector3(CENTRE.x,0.,CENTRE.y))+5100.)
	var prochain:=attente.is_empty() and demandes.is_empty() and perimetre<objectif
	if prochain: perimetre=minf(horizon,perimetre+196.)
	var mouvement:=oeil-precedente
	precedente=oeil
	var saut:=mouvement.length_squared()>4624.
	var entier:=detail==Portees.SANS_LIMITE and perimetre>=objectif
	var recalcul:=ancre_retour!=pied_actuel or oeil.distance_squared_to(derniere_vue)>5.29
	if recalcul and horizon==Portees.SANS_LIMITE and ancre_retour==pied_actuel:
		if _disque_cimes(oeil) and _disque_cimes(derniere_vue):
			recalcul=false
	if force or prochain or (not entier and recalcul):
		var avance:=Vector2.ZERO
		if not force and not saut and mouvement.length_squared()>.16:
			avance=(Vector2(mouvement.x,mouvement.z)*(.232/maxf(.004,get_process_delta_time()))).limit_length(94.)
		_demandes(oeil,avance,force)
		if not entier:
			for parcelle: Parcelle in actifs.values():
				for selection in parcelle.relais: selection.trier(oeil)
	# Préparer immédiatement les poses de contrôle du trajet courant.
	# La portée étendue continue à croître par couronnes, sans borne cachée.
	var complet:=force and detail<80. and horizon<=860.
	var petite:=Vector2i(floori(oeil.x/8.),floori(oeil.z/8.))
	if not complet and (saut or force or garde!=petite): _proteger(oeil)
	garde=petite
	_traiter(complet,maxi(debut+budget_us,Time.get_ticks_usec()+mini(budget_us,869)))
	cout_us=Time.get_ticks_usec()-debut
	if not force: pic_us=maxi(pic_us,cout_us)

func suspendre() -> void:
	# Garder seulement les gabarits réutilisables, jamais leurs poses en terrain.
	_vider(true)
	for entree:Array in appuis.values():
		if entree[0]!=null: entree[0].free()
	appuis.clear()
	troncs=0
	rochers=0
	pied_actuel=INCONNU
	ancre_retour=INCONNU

func _vider(garder_modeles:=false) -> void:
	_joindre()
	lecteur=null
	for cle: Vector3i in actifs.keys(): _restituer(cle)
	demandes.clear()
	a_poser.clear()
	attente.clear()
	retraits.clear()
	zone.clear()
	if not garder_modeles: gabarits.clear()
	derniere_vue=Vector3.INF
	precedente=Vector3.INF
	garde=INCONNU
	perimetre=0.

func _exit_tree() -> void:
	_joindre()

func plan(centre: Vector2,etendue: Vector2) -> PackedVector3Array:
	var arbres:=PackedVector3Array()
	if erreurs: return arbres
	var lecture: Lecture=table.lot()
	var mini_plan:=(centre-etendue)/PAS
	var maxi_plan:=(centre+etendue)/PAS
	for x in range(floori(mini_plan.x),floori(maxi_plan.x)+1):
		for z in range(floori(mini_plan.y),floori(maxi_plan.y)+1):
			if table.adresse(x,z,0): lecture.ajouter(Vector3i(x,0,z),1,false)
	if lecture.lots.is_empty(): return arbres
	lecture.lire()
	if not _memoire(lecture): return arbres
	for bloc in lecture.reponse:
		for lignes: PackedFloat32Array in bloc[1].values():
			for i in range(0,lignes.size(),16):
				var x:=lignes[i+3]
				var z:=lignes[i+11]
				if absf(x-centre.x)<etendue.x and absf(z-centre.y)<etendue.y:
					arbres.append(Vector3(x,z,Vector2(lignes[i],lignes[i+8]).length()))
	return arbres

func bilan() -> Dictionary:
	return {
		"actifs":entrees-sorties,"erreurs":erreurs,"manques":manques,
		"rattrapages":rattrapages,"pic_rattrapage_us":pic_rattrapage_us,
		"entrees":entrees,"sorties":sorties,"lots":lots,"instances":instances,
		"cimes_horizon":cimes_horizon,
		"octets":octets,"maximum_octets":maximum_octets,"maximum_lots":maximum_lots,
		"attente":attente.size()+demandes.size()+retraits.size()+int(perimetre<objectif),
		"tache":travail,"prevus":attente.size(),"a_poser":a_poser.size(),"retraits":retraits.size(),
		"cout_us":cout_us,"pic_us":pic_us,"lecture_us":cout_io_us,
		"pic_lecture_us":pic_io_us,"octets_lus":octets_lus,
		"troncs":troncs,"rochers":rochers,"appuis":appuis.size(),
		"octets_masque_brins":int(info.gazon.cote)*int(info.gazon.cote) if libre else 0,
		"octets_ombres_futaie":octets_futaie,
		"par_bande":Array(nb_par_bande),"horizon":horizon,"plein_detail":detail,
		"perimetre":perimetre,"modeles":modeles.size()
	}
