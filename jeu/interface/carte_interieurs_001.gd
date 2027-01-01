extends RefCounted
## Plan au sol sans itinéraire imposé. La mini-carte lit les mêmes pièces et appuis.

const TRAIT:=Color("64858a")
const FOND:=Color("163743")
const SOL:=Color("40666c")
const PORTE:=Color("8cf0dc")
const SABLE:=Color("ecc888")
const BLEU:=Color("a7cef0")

# Le bouton Retour global commence à x=867 (menus.gd).
# Tous les contrôles d'entête gardent leurs propres surfaces d'interaction.
const TITRE_MENU:="Intérieurs du 001"
const CADRE_TITRE:=Rect2(36,13,293,61)
const CADRE_RECHERCHE:=Rect2(341,28,204,42)
const CADRE_PASSAGES:=Rect2(557,28,140,42)
const CADRE_PLATEAU:=Rect2(708,28,144,42)


static func ouvrir(m:Control,cle:String) -> void:
	m.choisir_passage(cle)

static func onglet(m:Control,sens:int) -> void:
	var cles:Array=m.passages.interieurs.cles
	ouvrir(m,cles[posmod(cles.find(m.souterrain)+sens,cles.size())])

static func page(m:Control,sens:int) -> void:
	var cles:Array=m.passages.interieurs.cles
	var groupe:=floori(cles.find(m.souterrain)/4.)
	ouvrir(m,cles[4*posmod(groupe+sens,ceili(cles.size()/4.))])

static func presenter(m:Control) -> void:
	var cles:Array=m.passages.interieurs.cles
	var n:=cles.find(m.souterrain)
	var d:Dictionary=m.passages.interieurs.plan_du_lieu(m.souterrain)
	if d.is_empty():
		m._label(m.panneau,"Plan indisponible",39,142,581,80,28,m.BLANC,m.titre)
		return
	var dedans:bool=m.passages.site==m.souterrain
	m._label(m.panneau,TITRE_MENU,CADRE_TITRE.position.x,CADRE_TITRE.position.y,CADRE_TITRE.size.x,CADRE_TITRE.size.y,34,m.BLANC,m.titre)
	m._bouton(m.panneau,"Passages",CADRE_PASSAGES,func():m.choisir_passage("Grotte"),false,true)
	m._bouton(m.panneau,"Plateau 001",CADRE_PLATEAU,func():m.region_plan(0),false,true)
	# Accès direct : ne pas imposer des milliers de pages à parcourir.
	var recherche:=LineEdit.new()
	recherche.name="RechercheInterieur"
	recherche.position=CADRE_RECHERCHE.position
	recherche.size=CADRE_RECHERCHE.size
	recherche.placeholder_text="N° / nom"
	recherche.tooltip_text="Identifiant ou nom du bâtiment, puis Entrée"
	recherche.add_theme_font_override("font",m.texte)
	recherche.add_theme_font_size_override("font_size",16)
	recherche.add_theme_color_override("font_color",m.BLANC)
	recherche.add_theme_color_override("font_placeholder_color",m.CLAIR)
	recherche.add_theme_color_override("caret_color",m.OR)
	recherche.add_theme_stylebox_override("normal",m._style(Color("26404ad6"),5,Color("c2d5d426"),1))
	recherche.add_theme_stylebox_override("focus",m._style(Color.TRANSPARENT,5,m.OR,2))
	recherche.text_submitted.connect(func(texte:String):
		var cle:String=m.passages.interieurs.rechercher(texte)
		if cle.is_empty():
			recherche.text=""
			recherche.placeholder_text="Introuvable"
		else: ouvrir(m,cle))
	m.panneau.add_child(recherche)
	var premiere:=floori(n/4.)*4
	var debut:=87 if cles.size()>4 else 39
	var pas:=minf(303.,(914. if cles.size()>4 else 1006.)/mini(cles.size(),4))
	if cles.size()>4:
		m._onglet_plan("‹",Rect2(39,83,41,40),func():page(m,-1),false,23)
		m._onglet_plan("›",Rect2(1002,83,41,40),func():page(m,1),false,23)
	for i in range(premiere,mini(premiere+4,cles.size())):
		var cle:String=cles[i]
		var lieu:Dictionary=m.passages.interieurs.lieux[cle]
		var rect_onglet:=Rect2(debut+pas*(i-premiere),83,pas-6.,40)
		var tab:Button=m._onglet_plan(lieu.get("court",lieu.nom),rect_onglet,
				func():ouvrir(m,cle),i==n,16)
		ajuster_onglet(tab,rect_onglet,lieu.nom)
		if i==n: m.commande=tab
	var carte:Control=load("res://interface/plan_passage.gd").new()
	m.carte=carte
	carte.position=Vector2(39,142)
	carte.size=Vector2(581,509)
	m.panneau.add_child(carte)
	carte.initialiser(d,m.gras)
	if dedans:
		carte.altitude=m.position_carte.y-m.passages.salle.position.y
		carte.suivre(Vector2(m.position_carte.x,m.position_carte.z),m.angle_carte,2)
	m._label(m.panneau,d.nom,645,136,400,48,27 if d.nom.length()<=28 else 22,m.BLANC,m.titre)
	m._label(m.panneau,d.rue,646,183,400,29,16,m.CLAIR)
	var actif:String=m.passages.lieu(m.position_carte) if dedans else ""
	legende(m,carte,d,actif)
	var id:=int(d.id)
	var bouton:Button=m._bouton(m.panneau,"Retrouver la rue" if dedans else "Rejoindre le seuil",
			Rect2(645,598,397,53),func():m.point.emit(id),false,true)
	m.reperes[id]=bouton
	m._label(m.panneau,"E   Franchir le seuil à pied     •     Tab   Changer de lieu     •     M   Fermer",39,662,604,36,15,m.CLAIR)
	m._label(m.panneau,"Vol    ·    Alt + molette    ·    Zoom" if dedans else "Position et architecture interprétées",646,662,400,36,15,m.OR)

# Button's intrinsic minimum width can exceed the prescribed cell when a name
# is long. Keep the 6 px gutters and entire hit-box inside the cell. A shorter
# type size preserves more of the name before using an ellipsis; the complete
# name is retained in the tooltip and in the selected identity panel.
static func ajuster_onglet(tab:Button,rect:Rect2,nom_complet:String) -> void:
	var police:Font=tab.get_theme_font("font")
	var marges:=0.0
	for etat in ["normal","hover","pressed","focus"]:
		var style:StyleBox=tab.get_theme_stylebox(etat)
		marges=maxf(marges,style.get_margin(SIDE_LEFT)+style.get_margin(SIDE_RIGHT))
	var disponible:=maxf(0.,rect.size.x-marges-2.)
	var px:=16
	while px>12 and police.get_string_size(tab.text,HORIZONTAL_ALIGNMENT_LEFT,-1.,px).x>disponible:
		px-=1
	tab.add_theme_font_size_override("font_size",px)
	tab.text_overrun_behavior=TextServer.OVERRUN_TRIM_ELLIPSIS
	tab.tooltip_text=nom_complet
	# Reapply after changing the minimum size, not before.
	tab.position=rect.position
	tab.size=rect.size


# Une seule légende pour les pièces, paliers et escaliers. Les numéros restent
# ceux du plan, y compris quand on feuillette les noms au-delà du vingtième.
const PAR_PAGE=18

static func legende(m:Control,carte:Control,d:Dictionary,actif:String) -> void:
	var total:int=d.stations.size()
	var pages:=ceili(total/float(PAR_PAGE)) if total>20 else 1
	var double:=total>10
	var lignes:=9 if pages>1 else (ceili(total*.5) if double else total)
	var pas:=34. if pages>1 else minf(38.,354./maxi(1,lignes))
	var liste:Array[Button]=[]
	var depart:=0
	var hauteurs:Array[float]=[]
	if d.get("superpose",false): hauteurs=niveaux_plan(d)
	var etage:=niveau_proche(hauteurs,carte.altitude)
	for i in total:
		var a:Array=d.stations[i]
		var j:=i%PAR_PAGE if pages>1 else i
		var x:=645. if j<lignes else 848.
		var rect:=Rect2(x,221.+(j%lignes)*pas,194 if double else 397,pas-4.)
		var b:Button=m._onglet_plan("%02d   %s"%[i+1,a[0]],rect,
				func():selection(carte,i),false,13 if double else 16)
		b.name="LieuInterieur%d"%i
		b.alignment=HORIZONTAL_ALIGNMENT_LEFT
		ajuster_onglet(b,rect,a[0])
		b.mouse_entered.connect(func():selection(carte,i))
		b.focus_entered.connect(func():selection(carte,i))
		if a[0]==actif and sur_plan(a,3,hauteurs,etage):
			b.add_theme_color_override("font_color",m.MENTHE)
			depart=floori(i/float(PAR_PAGE))
			carte.accent=i
			carte.queue_redraw()
		liste.append(b)
	if pages<=1: return
	var gauche:Button=m._onglet_plan("‹",Rect2(645,535,51,43),func():pass,false,23)
	var droite:Button=m._onglet_plan("›",Rect2(991,535,51,43),func():pass,false,23)
	gauche.tooltip_text="Repères précédents"
	droite.tooltip_text="Repères suivants"
	var pagination:Label=m._label(m.panneau,"",702,535,283,43,16,m.CLAIR)
	pagination.horizontal_alignment=HORIZONTAL_ALIGNMENT_CENTER
	var afficher:=func(numero:int):
		var premier:=posmod(numero,pages)*PAR_PAGE
		var fin:=mini(total,premier+PAR_PAGE)
		for i in total: liste[i].visible=i>=premier and i<fin
		pagination.text="Repères %d – %d sur %d"%[premier+1,fin,total]
		pagination.set_meta("page",posmod(numero,pages))
	gauche.pressed.connect(func():afficher.call(int(pagination.get_meta("page"))-1))
	droite.pressed.connect(func():afficher.call(int(pagination.get_meta("page"))+1))
	afficher.call(depart)


static func sur_plan(a:Array,colonne:int,hauteurs:Array[float],etage:int) -> bool:
	return etage<0 or a.size()<=colonne or niveau_proche(hauteurs,a[colonne])==etage


static func selection(carte:Control,i:int) -> void:
	carte.accent=i
	var station:Array=carte.plan.stations[i]
	carte.altitude=station[3] if station.size()>3 else 0.
	carte.queue_redraw()

static func niveau(a:Array,y:float) -> bool:
	return a.size()<=4 or absf(a[4]-y)<2.78

# Les étages réels des plans sont donnés par la hauteur de chaque pièce,
# pas par une tranche arbitraire de 2,78 m. Le même index choisit l'étiquette
# et les volées touchant le niveau visible, sur le plan comme sur la mini-carte.
static func niveaux_plan(d:Dictionary) -> Array[float]:
	var niveaux:Array[float]=[]
	for a:Array in d.pieces:
		var h:=float(a[4]) if a.size()>4 else 0.
		if not niveaux.has(h): niveaux.append(h)
	niveaux.sort()
	return niveaux

static func niveau_proche(niveaux:Array[float],altitude:float) -> int:
	if niveaux.is_empty(): return -1
	var proche:=0
	for i in niveaux.size():
		if absf(niveaux[i]-altitude)<absf(niveaux[proche]-altitude): proche=i
	return proche

static func volee_visible(d:Dictionary,a:Array,altitude:float) -> bool:
	# Ne pas recadrer les vues historiques ni les plans sans superposition.
	if int(d.get("id",0))<100001 or not d.get("superpose",false): return true
	if a.size()<5: return false
	var niveaux:=niveaux_plan(d)
	var i:=niveau_proche(niveaux,altitude)
	if i<0: return true
	var bas:=minf(float(a[1]),float(a[4]))
	var haut:=maxf(float(a[1]),float(a[4]))
	# Les plans des recettes placent l'appui des escaliers à +1 mm.
	return niveaux[i]>=bas-.04 and niveaux[i]<=haut+.04

static func rectangle(c:Control,a:Array) -> Rect2:
	var s:Vector2=Vector2(a[2],a[3])/c.pas
	return Rect2(c.localiser(Vector2(a[0],a[1]))-s*.5,s)

static func dessiner(c:Control) -> void:
	var d:Dictionary=c.plan
	c.draw_rect(Rect2(Vector2.ZERO,c.size),FOND)
	var hauteurs:Array[float]=[]
	if d.get("superpose",false): hauteurs=niveaux_plan(d)
	var etage:=niveau_proche(hauteurs,c.altitude)
	for fond in [true,false]:
		for a:Array in d.pieces:
			if not fond:
				if etage<0 and not niveau(a,c.altitude): continue
				if not sur_plan(a,4,hauteurs,etage): continue
			var rect:=rectangle(c,a)
			if fond: c.draw_rect(rect.grow(1.),TRAIT)
			c.draw_rect(rect,Color("284854") if fond else SOL)
	for a:Array in d.murs:
		var delta:float=c.altitude-a[4]
		var prio:bool=delta>=-1.6 and delta<a[5]+.15
		var rect:=rectangle(c,a)
		c.draw_rect(rect,c.ENCRE if prio else Color(c.ENCRE,.38))
		if prio and not c.mini: c.draw_rect(rect,Color(TRAIT,.791),false,1.)
	for a:Array in d.piliers:
		if c.altitude<a[3]-.9 or c.altitude>a[3]+a[4]: continue
		var point:Vector2=c.localiser(c.point(a))
		var r:=maxf(1.25,a[2]/c.pas)
		c.draw_circle(point,r,c.ENCRE,true,-1.,true)
		if r>3.: c.draw_circle(point,r-.5,TRAIT,false,1.,true)
	for a:Array in d.volees:
		if not volee_visible(d,a,c.altitude): continue
		var bas:Vector2=c.localiser(Vector2(a[0],a[2]))
		var haut:Vector2=c.localiser(Vector2(a[3],a[5]))
		var normale:Vector2=bas.direction_to(haut).orthogonal()*a[6]/(2.*c.pas)
		var marches:=clampi(floori(bas.distance_to(haut)/4.),2,18)
		for j in marches:
			var p:=bas.lerp(haut,float(j)/marches)
			c.draw_line(p-normale,p+normale,BLEU,1.,true)
		c.draw_line(bas,haut,SABLE,1.3,true)
	var porte:Vector2=c.localiser(Vector2.ZERO)
	c.draw_rect(Rect2(porte-Vector2(6,4),Vector2(12,8)),PORTE)
	for lien:Dictionary in d.get("issues",[]):
		var ancre:Array=lien.ancre
		var point:Vector2=c.localiser(Vector2(ancre[0],ancre[2]))
		var axe:=Vector2(lien.normale[0],lien.normale[1])
		c.draw_line(point-axe.orthogonal()*6.,point+axe.orthogonal()*6.,PORTE,5.,true)
		c.draw_line(point,point+axe*7.,PORTE,2.,true)
	if not c.mini:
		if etage>=0:
			var niveau_nom:="Niveau %d • %+.2f m"%[etage,hauteurs[etage]]
			c.draw_rect(Rect2(10,8,183,25),Color(FOND,.95))
			c.draw_string(c.police,Vector2(17,26),niveau_nom,HORIZONTAL_ALIGNMENT_LEFT,169.,13,PORTE)
		var nord:Vector2=Vector2(d.dehors[0],-d.dehors[1]).normalized()
		var compas:=Vector2(c.size.x-30.,40.)
		c.draw_line(compas,compas+nord*14.,SABLE,2.,true)
		c.draw_string(c.police,compas+nord*23.+Vector2(-7.,4.),"N",HORIZONTAL_ALIGNMENT_CENTER,14.,12,SABLE)
		for i in d.stations.size():
			var a:Array=d.stations[i]
			var q:Vector2=c.localiser(Vector2(a[1],a[2]))
			var choisi:bool=i==c.accent
			if not sur_plan(a,3,hauteurs,etage): continue
			var ton:=PORTE if choisi else SABLE
			if choisi: c.draw_circle(q,17.,Color(PORTE,.246),true,-1.,true)
			c.draw_circle(q,11.8,c.ENCRE,true,-1.,true)
			c.draw_circle(q,11.6,ton,false,1.3,true)
			c.draw_string(c.police,q+Vector2(-11.,4.7),"%02d"%(i+1),HORIZONTAL_ALIGNMENT_CENTER,22.,12,ton)
	c._visiteur()
