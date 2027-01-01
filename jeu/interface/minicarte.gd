extends Control
const Atlas=preload("res://plateau/atlas.gd")
## Carte de marche sans focus. Le nord reste en haut, la flèche suit le
## regard. L’échelle du plateau fixe le centre sur l’axe du château.
const Voyages=preload("res://interface/voyages.gd")
const Marche=preload("res://marche.gd")
const Seuils=preload("res://plateau/passages.gd")
const Fond=preload("res://interface/fond_carte.gd")
const ENCRE=Color("0a2731")
const OR=Voyages.OR
const MENTHE=Voyages.MENTHE
const NOMS:=["Alentours","Région","Plateau"]
const TAILLES:=[248.,292.,364.]
const PORTEES:=[310.,1752.,10920.]
const MESURES:=[50.,250.,2000.]
var police: Font
var fond:=Fond.new()
var galerie:=preload("res://interface/plan_passage.gd").new()
var fenetre:=Control.new()
var passages:Node3D
var afficher_trace:=true
var site:=""
var bord:=StyleBoxFlat.new()
var ouverte:=false
var manette:=false
var niveau:=0
var pas:=0.
var ici:=Vector2.INF
var centre:=Vector2.INF
var cap:=0.
var reperes:Array[Vector2]=[]
var titres:Array[String]=[]
var largeurs:=PackedFloat32Array()
var nb_reperes_fixes:=0
var cellule_interieurs:=Vector2i(2147483647,2147483647)

func initialiser(plateau: Node3D, texte: Font) -> void:
	police=texte
	mouse_filter=Control.MOUSE_FILTER_IGNORE
	position=Vector2(29,27)
	bord.bg_color=Color(ENCRE,.94)
	bord.draw_center=false
	bord.set_border_width_all(6)
	bord.border_width_bottom=38
	bord.set_corner_radius_all(8)
	bord.border_color=Color(ENCRE,.94)
	bord.shadow_color=Color("03191e77")
	bord.shadow_size=6
	bord.shadow_offset=Vector2(0,2)
	fond.clip_contents=true
	fond.show_behind_parent=true
	add_child(fond)
	fond.initialiser(plateau)
	fenetre.clip_contents=true
	fenetre.mouse_filter=Control.MOUSE_FILTER_IGNORE
	fenetre.show_behind_parent=true
	add_child(fenetre)
	fenetre.add_child(galerie)
	fenetre.hide()
	_echelle()

func _echelle() -> void:
	size=Vector2.ONE*TAILLES[niveau]
	pas=PORTEES[niveau]/size.x
	# Mesurer les noms une seule fois à chaque changement d’échelle.
	reperes.clear()
	titres.clear()
	largeurs.clear()
	var ids:Array=Marche.REGIONS[0][1] if niveau==2 else range(Marche.POINTS.size())
	for id in ids:
		var q:Array=Marche.POINTS[id]
		var point:=Vector2(q[1],q[2])
		var titre:String=Voyages.NOMS[id] if niveau==2 else q[0]
		# Sur le plan rapproché, le monument donne un repère même quand
		# le point d’arrivée du voyage est caché sous la flèche du joueur.
		if Marche.PORTES.has(id) and niveau==0:
			point=Vector2(q[3],q[4])
		if niveau==0 and Seuils.SEUILS.has(id):
			point=Seuils.SEUILS[id][4]
			titre=Seuils.SEUILS[id][3]
		if id==Marche.DEPART and niveau==0:
			point=Vector2(q[3],q[4])
			titre="Horloge"
		reperes.append(point)
		titres.append(titre)
		largeurs.append(police.get_string_size(titre,HORIZONTAL_ALIGNMENT_LEFT,-1,13).x)

	nb_reperes_fixes=reperes.size()
	cellule_interieurs=Vector2i(2147483647,2147483647)

func _interieurs_locaux() -> void:
	if not passages or niveau!=0 or not centre.is_finite(): return
	var cellule:=Vector2i(floori(centre.x/16.),floori(centre.y/16.))
	if cellule_interieurs==cellule: return
	cellule_interieurs=cellule
	reperes.resize(nb_reperes_fixes)
	titres.resize(nb_reperes_fixes)
	largeurs.resize(nb_reperes_fixes)
	var origine:=Vector2(cellule)*16.+Vector2.ONE*8.
	var largeur:float=PORTEES[0]+32.
	for id:int in passages.interieurs.reperes_dans(Rect2(origine-Vector2.ONE*largeur*.5,Vector2.ONE*largeur),64):
		var fiche:Dictionary=passages.interieurs.lieux[passages.interieurs.numeros[id]]
		var nom:String=fiche.get("court",fiche.nom)
		var q:Vector3=passages.interieurs.seuil(id)
		reperes.append(Vector2(q.x,q.z))
		titres.append(nom)
		largeurs.append(police.get_string_size(nom,HORIZONTAL_ALIGNMENT_LEFT,-1,13).x)

func changer() -> void:
	niveau=(niveau+1)%NOMS.size()
	_echelle()
	ici=Vector2.INF

func quitter_vallee() -> void:
	if site not in (["Urbus","Zumfut","Rovia","Karluin"]+Atlas.SITES.keys()): return
	site=""
	galerie.effacer()
	fenetre.hide()
	fond.show()
	_echelle()
	ici=Vector2.INF

func suivre(p: Vector3, direction: float, guide: RefCounted) -> void:
	var position_xz:=Vector2(p.x,p.z)
	var lieu:String=passages.site if passages else ""
	if site!=lieu or (lieu=="Tour" and galerie.plan.get("nom","")!=passages.plan.nom):
		site=lieu
		fond.visible=site.is_empty()
		fenetre.visible=not site.is_empty()
		if not site.is_empty():
			galerie.size=size
			galerie.initialiser(passages.plan,police,true)
		else:
			_echelle()
			galerie.effacer()
		ici=Vector2.INF
	if not site.is_empty():
		if passages.tour_005():
			var h:float=p.y-passages.salle.position.y
			if absf(galerie.altitude-h)>.043: ici=Vector2.INF
			galerie.altitude=h
		elif passages.interieurs.lieux.has(site): galerie.altitude=p.y-passages.salle.position.y
		elif site in ["Rovia","Karluin"]: galerie.altitude=p.y
		var haut:=galerie.sur_crete(p)
		var vue_locale:=""
		if site=="Urbus" and galerie.plan.has("plans_urbus"):
			var locale:Vector3=p-passages.salle.position
			if passages.galerie.active(): vue_locale="galerie"
			elif galerie.dans_grotte(locale): vue_locale="grotte"
			elif locale.y>3.18 and locale.y<12.93 and ((locale.y>9.2 and absf(locale.x-1171.)<4.59 and absf(locale.z-7906.)<3.56) or (absf(locale.x-1167.)<1.15 and locale.z>7908.8 and locale.z<7921.)): vue_locale="chambre"
			elif locale.x>33.45 and locale.x<52.49 and absf(locale.z)<6.99 and locale.y<14.25: vue_locale="nef"
		if ici==position_xz and cap==direction and galerie.trace==afficher_trace and galerie.en_haut==haut and galerie.interieur==vue_locale: return
		ici=position_xz
		cap=direction
		fenetre.size=size
		galerie.size=size
		galerie.trace=afficher_trace
		galerie.suivre(ici,cap,niveau,haut)
		galerie.interieur=vue_locale
		if site in ["Rovia","Karluin"] and niveau==0 and not preload("res://interface/plan_logis.gd").choisir(galerie).is_empty():
			galerie.pas=31./size.x
		if not vue_locale.is_empty():
			var courte:float=71. if vue_locale=="grotte" else 29. if vue_locale=="galerie" else 19.
			if niveau==2:
				galerie.ouvrir_plan(vue_locale)
			else:
				galerie.pas=(courte if niveau==0 else courte*1.48)/size.x
				galerie.centre=galerie.ici
			galerie.queue_redraw()
		pas=galerie.pas
		centre=galerie.centre+Vector2(galerie.plan.centre[0],galerie.plan.centre[2])
		queue_redraw()
		return
	if ici==position_xz and cap==direction and fond.voies.sentier==guide: return
	ici=position_xz
	cap=direction
	centre=Voyages.ORIGINE if niveau==2 else ici
	_interieurs_locaux()
	fond.cadrer(size,centre,pas,guide)
	queue_redraw()

func localiser(p: Vector2) -> Vector2:
	return (p-centre)/pas+size*.5

func _draw() -> void:
	if not ici.is_finite(): return
	draw_style_box(bord,Rect2(-6,-6,size.x+12.,size.y+44.))
	draw_rect(Rect2(Vector2.ZERO,size),Color(OR,.72),false,1.3,true)
	if niveau==2 and site.is_empty():
		draw_arc(size*.5,Voyages.RAYON/pas+2.,0.,TAU,160,OR,1.3,true)
	var zone:=Rect2(Vector2.ZERO,size).grow(-12.)
	var fleche:=localiser(ici).clamp(zone.position,zone.end)
	if site.is_empty(): _reperes(fleche,zone)
	var guide:RefCounted=fond.voies.sentier if site.is_empty() else null
	if guide:
		var but:=localiser(guide.points[-1])
		if zone.has_point(but) and but.distance_to(fleche)>24.:
			draw_circle(but,11.,ENCRE,true,-1.,true)
			draw_circle(but,9.,OR,true,-1.,true)
			draw_string(police,but+Vector2(-9,5),"B",HORIZONTAL_ALIGNMENT_CENTER,18,13,ENCRE)
	# Nord et flèche utilisent deux silhouettes, même à proximité d’un lac.
	var nord:=Vector2(19,19)
	draw_circle(nord,15.,Color(ENCRE,.88),true,-1.,true)
	draw_colored_polygon([nord+Vector2(0,-14),nord+Vector2(4,-8),nord+Vector2(-4,-8)],OR)
	draw_string(police,nord+Vector2(-10,7),"N",HORIZONTAL_ALIGNMENT_CENTER,20,14,OR)
	draw_set_transform(fleche,-cap)
	draw_circle(Vector2.ZERO,11.,ENCRE,true,-1.,true)
	draw_circle(Vector2.ZERO,12.,Color(Voyages.SEL,.9),false,1.4,true)
	draw_colored_polygon([Vector2(0,-17),Vector2(11,10),Vector2(0,6),Vector2(-11,10)],ENCRE)
	draw_colored_polygon([Vector2(0,-13),Vector2(8,7),Vector2(0,4),Vector2(-8,7)],MENTHE)
	draw_set_transform(Vector2.ZERO)
	_legende()

func _reperes(fleche: Vector2, zone: Rect2) -> void:
	# La carte d’ensemble conserve les mêmes repères que l’onglet Ensemble.
	# Écarter les noms trop proches de l’aiguille ou d’un autre nom.
	var reserves:Array[Rect2]=[Rect2(0,0,38,38),Rect2(fleche-Vector2.ONE*17,Vector2.ONE*34)]
	var trajet:RefCounted=fond.voies.sentier
	if trajet:
		reserves.append(Rect2(localiser(trajet.points[-1])-Vector2.ONE*12,Vector2.ONE*24))
	for i in reperes.size():
		var point:=localiser(reperes[i])
		if not zone.has_point(point): continue
		var distance:=point.distance_to(fleche)
		if niveau==0 and i>=Marche.POINTS.size():
			if distance>11.:
				draw_circle(point,6.1,ENCRE,true,-1.,true)
				draw_circle(point,5.,Color("82ffe1"),false,1.5,true)
				draw_circle(point,2.1,Color("82ffe1"),true,-1.,true)
			if distance<19.: continue
		if niveau==0 and (Marche.PORTES.has(i) or Seuils.SEUILS.has(i)) and distance>11.:
			draw_circle(point,5.,ENCRE,true,-1.,true)
			draw_circle(point,4.,OR,false,1.,true)
			draw_circle(point,1.7,OR,true,-1.,true)
		if distance<19. and niveau!=2: continue
		var proche:=false
		for r in reserves:
			if r.has_point(point):
				proche=true
				break
		if i>=Marche.POINTS.size() and niveau==0:
			if proche: continue
		elif not proche and distance>=19. and (niveau!=0 or not Seuils.SEUILS.has(i)):
			draw_circle(point,4.7,ENCRE,true,-1.,true)
			draw_circle(point,2.9,OR,true,-1.,true)
		elif niveau!=2: continue
		var largeur:=largeurs[i]
		var rect:=Rect2(point-Vector2(largeur*.5+3,0),Vector2(largeur+6,18))
		rect.position.x=clampf(rect.position.x,5.,size.x-rect.size.x-5.)
		var marge:=20. if distance<19. else 6.
		for dessous in [false,true]:
			rect.position.y=point.y+(marge if dessous else -marge-rect.size.y)
			if rect.position.y<3. or rect.end.y>size.y-3.: continue
			var libre:=true
			for r in reserves:
				if rect.intersects(r):
					libre=false
					break
			if not libre: continue
			var base:=(rect.position+Vector2(3,14)).round()
			draw_string_outline(police,base,titres[i],HORIZONTAL_ALIGNMENT_LEFT,-1,13,4,Color(ENCRE,.94))
			draw_string(police,base,titres[i],HORIZONTAL_ALIGNMENT_LEFT,-1,13,Voyages.SEL)
			reserves.append(rect.grow(2.))
			break
		reserves.append(Rect2(point-Vector2.ONE*6,Vector2.ONE*12))

func _legende() -> void:
	var y:=size.y+17.
	var touche:="R3" if manette else "V"
	draw_rect(Rect2(7,y-10,23,20),Color(OR,.18))
	draw_string(police,Vector2(7,y+5),touche,HORIZONTAL_ALIGNMENT_CENTER,23,13,OR)
	var libelles:=["Rue","Quartier","Vallée"] if site=="Urbus" else ["Galerie","Détour","Plan entier"]
	if not galerie.interieur.is_empty():
		var local:Dictionary={"grotte":"Courant","chambre":"Chambre","galerie":"Galerie","nef":"Nef"}
		libelles=[local[galerie.interieur],"Abords","Plan entier"]
	if site=="Rovia": libelles=["Rive","Canal","Plateau"]
	if site=="Karluin" or Atlas.SITES.has(site): libelles=["Rue","Quartier","Plateau"]
	var piece:bool=galerie.plan.get("format","")=="aincrad.interieur/1"
	var tour_cristal:bool=galerie.plan.get("format","")=="aincrad.cristal/1"
	if piece: libelles=["Pièce","Bâtiment","Plan entier"]
	if tour_cristal: libelles=["Volée","Paliers","Fût entier"]
	if site=="Zumfut": libelles=["Sentier","Clairière","Plateau"]
	if galerie.en_haut: libelles=["Crête","Sept ponts","Vallée"]
	draw_string(police,Vector2(39,y+5),NOMS[niveau] if site.is_empty() else libelles[niveau],HORIZONTAL_ALIGNMENT_LEFT,110,15,Voyages.SEL)
	var m:float=MESURES[niveau] if site.is_empty() else [10.,25.,50.][niveau]
	if piece or tour_cristal:
		m=1. if pas*size.x<14. else (2. if pas*size.x<31. else (5. if pas*size.x<77. else 10.))
	elif not galerie.interieur.is_empty():
		m=2. if pas*size.x<25. else (5. if pas*size.x<55. else 10.)
	elif site in (["Urbus","Zumfut","Rovia","Karluin"]+Atlas.SITES.keys()) and niveau==2: m=1000.
	var t:=("%d km"%roundi(m*.001)) if m>=1000. else "%d m"%m
	var fin:=size.x-16.-police.get_string_size(t,HORIZONTAL_ALIGNMENT_LEFT,-1,13).x
	var debut:=fin-m/pas
	draw_polyline([Vector2(debut,y-3),Vector2(debut,y+3),Vector2(fin,y+3),Vector2(fin,y-3)],OR,1.6,true)
	draw_string(police,Vector2(fin+8,y+5),t,HORIZONTAL_ALIGNMENT_LEFT,-1,13,OR)
