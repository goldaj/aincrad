extends RefCounted
## Plan de plateau. Les groupes de destinations et les légendes appartiennent au lieu.
const Cadastre=preload("res://interface/cadastre.gd")
const OR=Color("f8ce81")
const SOMBRE=Color("0a222d")
const CLAIR=Color("c4e7d4")
const CHOIX=Color("8affdd")

# La coupe du passage précise la hauteur aux escaliers et sous les voûtes.
# Seules les coordonnées horizontales servent au dessin.
static func chemin(p:Dictionary,i:int) -> Array:
	var points:Array=p.get("lacets",{}).get(str(i),p.voies[i])
	if points.is_empty() or points[0].size()==2: return points
	var plan:=[]
	for pt:Array in points: plan.append([pt[0],pt[2]])
	return plan

static func bandeaux(c:Control,points:Array,largeur:float,couleur:Color) -> void:
	var zone:=Rect2(Vector2.ZERO,c.size).grow(largeur+3.)
	var t:=PackedVector2Array()
	var dernier:=Vector2.INF
	for p:Array in points:
		var q:Vector2=c.localiser(c.point(p))
		if dernier.is_finite() and (zone.has_point(q) or zone.has_point(dernier) or zone.intersects(Rect2(dernier,q-dernier).abs().grow(1.))):
			if t.is_empty(): t.append(dernier)
			t.append(q)
		elif not t.is_empty():
			c.draw_polyline(t,couleur,largeur,true)
			t.clear()
		dernier=q
	if t.size()>1: c.draw_polyline(t,couleur,largeur,true)

# Laisser l'ancre sur le lieu. Réserver le numéro choisi, la flèche et la
# légende avant de disposer les autres numéros autour d'une grappe.
static func etiquette(ancre:Vector2,taille:Vector2,ici:Vector2,places:PackedVector2Array) -> Vector2:
	var zone:=Rect2(Vector2.ZERO,taille).grow(-16.)
	var echelle:=Rect2(0.,taille.y-68.,133.,68.)
	var depart:=(ancre-ici).angle() if ici.is_finite() and ancre.distance_to(ici)>3. else -.74
	for rayon:float in [0.,14.,28.,37.,52.,73.,95.]:
		for i in (1 if rayon==0. else 16):
			var q:=(ancre+Vector2.from_angle(depart+i*TAU/16.)*rayon).clamp(zone.position,zone.end)
			if q.distance_to(ici)<33. or q.distance_to(Vector2(39.,36.))<42. or echelle.has_point(q): continue
			var libre:=true
			for precedent in places:
				if q.distance_to(precedent)<28.:
					libre=false
					break
			if libre: return q
	return ancre

static func borner(c:Control,noms:Dictionary,couche:=-1,altitude:=-INF,interieur:=Rect2()) -> void:
	var tout:bool=c.pas>5.
	var zone:=Rect2(Vector2.ZERO,c.size).grow(14.)
	var ordre:=range(c.plan.stations.size())
	var detail:bool=not tout and not c.mini
	var fleche:Vector2=c.localiser(c.ici) if detail and c.ici.is_finite() else Vector2.INF
	var places:=PackedVector2Array()
	var numeros:=[]
	if c.accent in ordre:
		ordre.erase(c.accent)
		if detail: ordre.push_front(c.accent)
		else: ordre.append(c.accent)
	for i:int in ordre:
		if is_finite(altitude) and absf(c.plan.poses[i][1]-altitude)>.28: continue
		if couche>=0 and ((int(c.plan.get("premier",501))+i) in c.plan.sous_roche)!=(couche==1): continue
		if tout and not noms.has(i) and i!=c.accent: continue
		var t:Array=c.plan.stations[i]
		var q:Vector2=c.localiser(Vector2(t[1],t[2]))
		if interieur.has_area():
			var depart:Array=c.plan.poses[i]
			var ici:=Vector2(depart[0],depart[2])
			if not interieur.has_point(ici): continue
			q=c.localiser(ici)
		if not zone.has_point(q): continue
		var repere:=q
		if detail:
			q=etiquette(repere,c.size,fleche,places)
			places.append(q)
			if q.distance_to(repere)>1.:
				c.draw_line(repere,q,SOMBRE,3.8,true)
				c.draw_line(repere,q,CLAIR,1.8,true)
				c.draw_circle(repere,2.1,CLAIR,true,-1.,true)
		var choisi:bool=i==c.accent
		if choisi and not c.mini and not tout:
			var v:Array=c.plan.poses[i]
			var a:Vector2=c.localiser(Vector2(v[0],v[2]))
			var visee:=Vector2(v[3]-v[0],v[4]-v[2]).normalized()
			if a.distance_to(repere)>17.:
				c.draw_dashed_line(repere,a,SOMBRE,3.2,4.)
				c.draw_dashed_line(repere,a,CHOIX,1.5,4.)
				c.draw_circle(a,4.,CHOIX,true,-1.,true)
				c.draw_arc(a,12.,visee.angle()-.51,visee.angle()+.51,12,CHOIX,2.4,true)
		numeros.append([i,q])
	# Les traits restent sous les numéros, y compris au croisement de deux renvois.
	for numero:Array in numeros:
		var i:int=numero[0]
		var q:Vector2=numero[1]
		var t:Array=c.plan.stations[i]
		var choisi:bool=i==c.accent
		var rayon:=4.4 if tout else (5. if c.mini else 9.)
		var ton:Color=CHOIX if choisi else (OR if t[5]!="Extrapolation" else Color("f5a589"))
		c.draw_circle(q,rayon+2.,SOMBRE,true,-1.,true)
		c.draw_circle(q,rayon,ton,true,-1.,true)
		if choisi: c.draw_circle(q,rayon+5.,CHOIX,false,1.7,true)
		if tout and noms.has(i) and not c.mini:
			var n:Array=noms[i]
			var a:=q+Vector2(n[1],n[2])
			c.draw_string_outline(c.police,a,n[0],HORIZONTAL_ALIGNMENT_LEFT,131,14,4,SOMBRE)
			c.draw_string(c.police,a,n[0],HORIZONTAL_ALIGNMENT_LEFT,131,14,CLAIR)
		elif not tout and not c.mini:
			c.draw_string(c.police,q+Vector2(-12,4),str(i+1),HORIZONTAL_ALIGNMENT_CENTER,24,12,SOMBRE)
	if c.mini: return
	var pied:=Vector2(23,c.size.y-24)
	var pas:=1000 if tout else (100 if c.pas>1. else 50 if c.pas>.45 else 20)
	if not tout:
		var fond:=Color(SOMBRE,.84)
		var nord:=Vector2(39.,36.)
		c.draw_circle(nord,25.,fond,true,-1.,true)
		c.draw_arc(nord,23.,0.,TAU,48,Color(OR,.72),1.,true)
		c.draw_string(c.police,nord-Vector2(10,6),"N",HORIZONTAL_ALIGNMENT_CENTER,20,13,OR)
		c.draw_colored_polygon(PackedVector2Array([nord+Vector2.UP*4.,nord+Vector2(8,15),nord+Vector2(0,10),nord+Vector2(-8,15)]),OR)
		for sens in [-1,1]:
			c.draw_line(nord+Vector2(sens*17,4),nord+Vector2(sens*10,4),OR,1.45,true)
		var w:=maxf(68.,pas/c.pas+18.)
		c.draw_rect(Rect2(pied-Vector2(9,29),Vector2(w,38)),fond)
		for bout:Vector2 in [pied,pied+Vector2.RIGHT*pas/c.pas]:
			c.draw_line(bout,bout+Vector2.UP*5.,OR,1.5,true)
	else: c.draw_string(c.police,Vector2(19,31),"N  ↑",HORIZONTAL_ALIGNMENT_LEFT,65,16,OR)
	c.draw_line(pied,pied+Vector2.RIGHT*pas/c.pas,OR,2.)
	c.draw_string(c.police,pied-Vector2(0,8),"%d m"%pas,HORIZONTAL_ALIGNMENT_LEFT,88,14,OR)
	c._visiteur()

static func localiser(c:Control,i:int) -> void:
	var t:Array=c.plan.stations[i]
	var pose:Array=c.plan.poses[i]
	var objectif:=Vector2(t[1],t[2])
	var regard:=Vector2(pose[0],pose[2])
	c.pas=maxf(148.,objectif.distance_to(regard)*1.62)/c.size.y
	c.centre=objectif.lerp(regard,.5)
	if c.plan.has("releves") and not preload("res://interface/plan_logis.gd").choisir(c).is_empty():
		c.pas=54./c.size.y
	c.queue_redraw()

static func _marquer(b:Button,actif:bool) -> void:
	var fond:StyleBoxFlat=b.get_theme_stylebox("normal")
	fond.bg_color=Color("2d5a5a") if actif else Color("122e39",.89)
	fond.border_color=OR if actif else Color(CLAIR,.15)
	b.add_theme_color_override("font_color",OR if actif else CLAIR)

static func presenter(m:Control,dedans:bool,debut:int,groupes:Dictionary,notes:Dictionary,regions:Array=[]) -> void:
	var c:Control=m.carte
	var premier:=0
	var proche:=INF
	if dedans:
		c.suivre(Vector2(m.position_carte.x,m.position_carte.z),m.angle_carte,2,c.sur_crete(m.position_carte))
		for i in c.plan.stations.size():
			if c.plan.has("sous_roche") and ((debut+i) in c.plan.sous_roche)!=c.plan.get("sous_voute",false): continue
			var q:Array=c.plan.poses[i]
			var dist:float=c.ici.distance_to(Vector2(q[0],q[2]))
			if dist<proche:
				premier=i
				proche=dist
	m._signet(dedans)
	var titre:Label=m._label(m.panneau,"",644,408,397,38,22,OR,m.gras)
	var legende:Label=m._label(m.panneau,"",644,451,392,124,16,CLAIR)
	legende.autowrap_mode=TextServer.AUTOWRAP_WORD_SMART
	var source:Label=m._label(m.panneau,"",645,609,400,40,13,CLAIR,m.gras)
	var zoom:Button=m._bouton(m.panneau,"Vue locale",Rect2(356,28,141,42),func():
		if c.pas<5.: c.cadrer()
		else: localiser(c,c.accent)
		m.vue_urbus.text="Vue locale" if c.pas>5. else "Vue plateau",false,true)
	m.vue_urbus=zoom
	var selectionner:=func(i:int):
		var t:Array=c.plan.stations[i]
		c.accent=i
		titre.text=t[0]
		legende.text=notes.get(i,t[3])
		source.text="Lieu imaginé pour ce plateau" if t[5]=="Extrapolation" else t[5]+"    ·    Position interprétée"
		if c.pas<5.: localiser(c,i)
		c.queue_redraw()
	var onglets:Array[Button]=[]
	var pages:Array[Button]=[]
	var pagine:=groupes.size()>8
	var montrer:=func(g:int):
		var numero:=floori(float(g)/8.)
		for j in pages.size():
			_marquer(pages[j],numero==j)
		for j in onglets.size():
			onglets[j].visible=floori(float(j)/8.)==numero
			_marquer(onglets[j],j==g)
		var liste:Array=groupes.values()[g]
		for i in c.plan.stations.size(): m.reperes[debut+i].visible=i in liste
		selectionner.call(liste[0])
	if pagine:
		var n:=ceili(groupes.size()/8.)
		var w:=396./n
		for i in n:
			var texte:String=regions[i] if i<regions.size() else "Région %d"%(i+1)
			var b:Button=m._bouton(m.panneau,texte,Rect2(644+w*i,140,w-5.,28),montrer.bind(8*i),false,true)
			m._ligne_002(b,Vector2(w-5.,28))
			b.add_theme_font_size_override("font_size",15)
			b.name="Region%d"%i
			pages.append(b)
	var initial:=0
	var colonnes:=3 if groupes.size()<=6 else 4
	var largeur:=396./colonnes
	for g in groupes.size():
		var tab:Button=m._bouton(m.panneau,groupes.keys()[g],Rect2(644+largeur*(g%colonnes),(172 if pagine else 141)+32*floori(float(g%8)/colonnes),largeur-5.,28),montrer.bind(g),false,true)
		m._ligne_002(tab,Vector2(largeur-5.,28))
		tab.add_theme_font_size_override("font_size",14 if colonnes==3 else 13)
		tab.size=Vector2(largeur-5.,28)
		tab.name="Onglet%d"%g
		onglets.append(tab)
		var liste:Array=groupes.values()[g]
		if premier in liste: initial=g
		for j in liste.size():
			var i:int=liste[j]
			var cadre:=Rect2(644+198*(j%2),(238 if pagine else 222)+(42 if pagine else 44)*floori(j/2.),193,38)
			var b:Button=m._bouton(m.panneau,"%02d   %s"%[i+1,c.plan.stations[i][0]],cadre,func():m.point.emit(debut+i),false,true)
			b.alignment=HORIZONTAL_ALIGNMENT_LEFT
			b.clip_text=true
			b.text_overrun_behavior=TextServer.OVERRUN_TRIM_ELLIPSIS
			var taille:=13
			while taille>11 and m.gras.get_string_size(b.text,HORIZONTAL_ALIGNMENT_LEFT,-1,taille).x>181.: taille-=1
			b.add_theme_font_size_override("font_size",taille)
			b.tooltip_text="Voyager vers "+c.plan.stations[i][0]
			m._ligne_002(b,cadre.size)
			m.reperes[debut+i]=b
			b.mouse_entered.connect(selectionner.bind(i))
			b.focus_entered.connect(selectionner.bind(i))
	montrer.call(initial)
	selectionner.call(premier)
	if dedans:
		localiser(c,premier)
		c.centre=c.ici
		if c.plan.has("releves") and not preload("res://interface/plan_logis.gd").choisir(c).is_empty():
			c.pas=54./c.size.y
		zoom.text="Vue plateau"
	m._label(m.panneau,"Choisis un lieu pour t’y rendre",644,564,395,37,16,OR,m.gras)
	m._label(m.panneau,"E   Franchir le seuil     •     Tab   Changer de lieu     •     M   Fermer",39,662,608,36,15,CLAIR)
	m._label(m.panneau,c.plan.nom,645,662,395,36,15,OR,m.gras)

# Quatre sommets distincts pour le remplissage. Le contour se ferme après.
static func emprise(centre:Vector2,t:Array,pas:float) -> PackedVector2Array:
	return Cadastre.emprise(centre,t,pas)

static func dessiner_plateau(c:Control,noms:Dictionary,galeries:=false) -> void:
	var p:Dictionary=c.plan
	var tout:bool=c.pas>5.
	var zone:=Rect2(c.centre-c.size*.5*c.pas,c.size*c.pas)
	var sous:bool=galeries and not tout and c.sous_roche()
	if not sous and not c.relief_local.visible and c.paysage.size()>0 and c.paysage[0]:
		var coin:Vector2=c.localiser(Vector2(-float(p.rayon),-float(p.rayon)))
		c.draw_texture_rect(c.paysage[0],Rect2(coin,Vector2.ONE*(float(p.rayon)*2.)/c.pas),false)
	if tout:
		c.draw_arc(c.localiser(Vector2.ZERO),float(p.rayon)/c.pas,0.,TAU,240,OR,1.29,true)
		if c.trace:
			for i in p.voies.size():
				var couleur:=Color("d1addd") if p.modes[i]=="souterrain" else Color("d7c6a9")
				bandeaux(c,chemin(p,i),1.22,couleur)
	else:
		if not c.cadastre:
			c.cadastre=Cadastre.new()
			c.cadastre.indexer(p,galeries,chemin)
		c.cadastre.rues(c,zone,sous,c.Atlas.depuis_plan(p))
		c.cadastre.constructions(c,zone,sous)
	if c.trace and not sous: bandeaux(c,p.axe,2.38,OR)
	borner(c,noms,int(sous) if galeries and not tout else -1)
