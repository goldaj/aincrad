extends RefCounted
## Plan et mini-carte partagent le sol, les emprises et le trajet de 003-v1.
const OR=Color("f8ce81")
const SOMBRE=Color("0a222d")
const CLAIR=Color("c4e7d4")
const CHOIX=Color("8affdd")
const NOMS={
	0:["Porte du 002",12,5], 6:["Zumfut",12,-8], 15:["Camp",11,5],
	22:["Pont",10,8], 23:["Village",-64,3], 28:["Passe",10,-7],
	32:["Dessell",-73,4], 34:["Tour sombre",13,3], 35:["Lac du nord",13,4]
}

static func _ligne(c:Control,points:Array,largeur:float,couleur:Color) -> void:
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

static func dessiner(c:Control) -> void:
	var tout:bool=c.pas>5.
	var zone:=Rect2(Vector2.ZERO,c.size)
	var p:Dictionary=c.plan
	var coin:Vector2=c.localiser(Vector2(-4925.,-4925.))
	c.draw_texture_rect(c.paysage[0],Rect2(coin,Vector2.ONE*9850./c.pas),false)
	if tout: c.draw_arc(c.localiser(Vector2.ZERO),4920./c.pas,0.,TAU,180,OR,1.31,true)
	if not tout:
		for b:Array in p.batiments:
			var q:Vector2=c.localiser(Vector2(b[1],b[2]))
			var s:Vector2=Vector2(b[3],b[4])/c.pas
			if not zone.grow(s.length()).has_point(q): continue
			c.draw_set_transform(q,b[5])
			if b[0] in ["tour","tronc","moulin","arbre","tente","puits"]:
				var couleur:=Color("ad6688") if b[0]=="tente" else Color("896643")
				c.draw_circle(Vector2.ZERO,s.x*.5,couleur,true,-1.,true)
				c.draw_circle(Vector2.ZERO,s.x*.5,OR,false,1.3,true)
			else:
				c.draw_rect(Rect2(-s*.5,s),Color("c59569"))
				c.draw_rect(Rect2(-s*.5,s),SOMBRE,false,1.)
			c.draw_set_transform(Vector2.ZERO)
	if c.trace:
		for i in p.annexes.size():
			if tout and i>=13: break
			_ligne(c,p.annexes[i],maxf(1.15,p.largeurs[i+1]/c.pas),Color("d4c598" if i<13 else "afab83"))
		_ligne(c,p.axe,maxf(2.5,7./c.pas),OR)
		for pont:Array in p.pontons:
			_ligne(c,pont,maxf(2.6,4.2/c.pas),Color("ffefc2"))
	for i in p.stations.size():
		if tout and not NOMS.has(i) and i!=c.accent: continue
		var t:Array=p.stations[i]
		var q:Vector2=c.localiser(Vector2(t[1],t[2]))
		if not zone.grow(12.).has_point(q): continue
		var choisi:bool=i==c.accent
		var rayon:=5. if tout else (7. if c.mini else 10.)
		c.draw_circle(q,rayon+2.,SOMBRE,true,-1.,true)
		c.draw_circle(q,rayon,CHOIX if choisi else OR,true,-1.,true)
		if choisi: c.draw_circle(q,rayon+5.,CHOIX,false,1.7,true)
		if tout and NOMS.has(i) and not c.mini:
			var n:Array=NOMS[i]
			var a:=q+Vector2(n[1],n[2])
			c.draw_string_outline(c.police,a,n[0],HORIZONTAL_ALIGNMENT_LEFT,131,14,4,SOMBRE)
			c.draw_string(c.police,a,n[0],HORIZONTAL_ALIGNMENT_LEFT,131,14,CLAIR)
		elif not tout and not c.mini:
			c.draw_string(c.police,q+Vector2(-12,4),str(i+1),HORIZONTAL_ALIGNMENT_CENTER,24,12,SOMBRE)
	if c.mini: return
	var pied:=Vector2(23,c.size.y-24)
	var pas:=1000 if tout else (50 if c.pas>.45 else 20)
	c.draw_string(c.police,Vector2(19,31),"N  ↑",HORIZONTAL_ALIGNMENT_LEFT,65,16,OR)
	c.draw_line(pied,pied+Vector2.RIGHT*pas/c.pas,OR,2.)
	c.draw_string(c.police,pied-Vector2(0,8),"%d m"%pas,HORIZONTAL_ALIGNMENT_LEFT,88,14,OR)
	c._visiteur()

const GROUPES=["Arrivée","Zumfut","Brume","Rivières","Défilé","Nord"]
const DEBUT=[0,6,13,19,27,35,41]

static func presenter(m:Control,dedans:bool) -> void:
	var c:Control=m.carte
	var premier:=0
	var proche:=INF
	if dedans:
		c.suivre(Vector2(m.position_carte.x,m.position_carte.z),m.angle_carte,2)
		for i in c.plan.stations.size():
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
		if c.pas<5.:
			c.cadrer()
		else: localiser(c,c.accent)
		m.vue_urbus.text="Vue locale" if c.pas>5. else "Vue plateau",false,true)
	m.vue_urbus=zoom
	var selectionner:=func(i:int):
		var t:Array=c.plan.stations[i]
		c.accent=i
		titre.text=t[0]
		legende.text=t[3]
		source.text=t[5]+"    ·    Position interprétée"
		if c.pas<5.: localiser(c,i)
		c.queue_redraw()
	var groupes:Array[Button]=[]
	var montrer:=func(g:int):
		for j in groupes.size(): groupes[j].modulate=Color.WHITE if j==g else Color("9bb2b8")
		for i in c.plan.stations.size(): m.reperes[401+i].visible=i>=DEBUT[g] and i<DEBUT[g+1]
		selectionner.call(DEBUT[g])
	var initial:=0
	for g in GROUPES.size():
		var tab:Button=m._bouton(m.panneau,GROUPES[g],Rect2(644+132*(g%3),141+32*floori(g/3.),127,28),montrer.bind(g),false,true)
		m._ligne_002(tab,Vector2(127,28))
		tab.add_theme_font_size_override("font_size",14)
		groupes.append(tab)
		if premier>=DEBUT[g]: initial=g
		for i in range(DEBUT[g],DEBUT[g+1]):
			var j:int=i-DEBUT[g]
			var cadre:=Rect2(644+198*(j%2),222+44*floori(j/2.),193,38)
			var b:Button=m._bouton(m.panneau,"%02d   %s"%[i+1,c.plan.stations[i][0]],cadre,func():m.point.emit(401+i),false,true)
			b.alignment=HORIZONTAL_ALIGNMENT_LEFT
			b.add_theme_font_size_override("font_size",13)
			b.tooltip_text="Voyager vers "+c.plan.stations[i][0]
			m._ligne_002(b,cadre.size)
			b.mouse_entered.connect(selectionner.bind(i))
			b.focus_entered.connect(selectionner.bind(i))
			m.reperes[401+i]=b
	montrer.call(initial)
	selectionner.call(premier)
	m._label(m.panneau,"Choisis un lieu pour t’y rendre",644,561,395,37,16,OR,m.gras)
	m._label(m.panneau,"E   Franchir le seuil     •     Tab   Changer de lieu     •     M   Fermer",39,662,608,36,15,CLAIR)
	m._label(m.panneau,"003   ·   La forêt des trois troncs",645,662,395,36,15,OR,m.gras)

static func localiser(c:Control,i:int) -> void:
	var t:Array=c.plan.stations[i]
	var pose:Array=c.plan.poses[i]
	var objectif:=Vector2(t[1],t[2])
	var regard:=Vector2(pose[0],pose[2])
	c.pas=maxf(148.,objectif.distance_to(regard)*1.48)/c.size.y
	c.centre=objectif.lerp(regard,.5)
	c.queue_redraw()
