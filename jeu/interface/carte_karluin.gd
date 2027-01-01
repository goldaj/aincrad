extends RefCounted
## Plan du pays des ruines et de ses galeries. Les rues et les repères
## restent dans le cadre du 005, aussi bien à pied qu'en vol.
const Plan=preload("res://interface/carte_etage.gd")
const Logis=preload("res://interface/plan_logis.gd")
const GROUPES={
	"Pavillon":[0,27,78,79,28,29],
	"Karluin":[1,2,65,66,4,5],
	"Château":[7,67,68,69,70,71,72],
	"Auberge":[59,60,61,62,64,3,63],
	"Logis":[42,43,44,6],
	"Galeries":[30,31,32,33,34],
	"Tunnel":[35,36,37,38,39,40,41],
	"Bourg":[8,9,10,11,54,55],
	"Mine":[45,46,47,48,49,50,51],
	"Câble":[52,53,57,58,56],
	"Prés":[12,76,77,13,75],
	"Citerne":[25,73,74],
	"Occident":[21,26,22],
	"Orient":[24,23,14],
	"Tour":[16,17,15,18,19,20]
}
const NOMS={
	0:["Pavillon",-67,7],1:["Karluin",-66,2],7:["Château",13,9],
	9:["Mananarena",9,-7],12:["Shiyaya",11,-5],14:["Bois mort",10,7],
	20:["Tour",-44,-9],21:["Arches",9,6],22:["Forum",9,6],23:["Verrière",9,4],
	24:["Fouilles",11,4],25:["Citerne",9,-8],26:["Fours",9,3]
}
const NOTES={
	0:"Au sud, le grand battant sculpté ramène à la tour du 004. Entre les fûts brisés, la route descend vers Karluin. À gauche, deux volées de pierre conduisent à la lunette.",
	1:"La grande rue passe sous le dais. À l’est, le guet et les toiles du marché. À l’ouest, la ruelle de l’auberge.",
	3:"À l’ouest de Karluin, la salle du Blink & Brink ouvre sur la terrasse entre deux piles incurvées. Au couchant, les étoiles apparaissent au-dessus de la mer de nuages.",
	5:"Sous la grande ruine, descends entre les deux statues. Les galeries de la ville se prolongent en direction du puits de remontée.",
	8:"Les marches débouchent hors du bourg. Le puits de la mine se trouve plus bas, au fond de la cuvette.",
	9:"Les ruelles circulaires relient les maisons étagées de la mine. Au nord-ouest, le chemin des bains grimpe jusqu’à Shiyaya.",
	15:"Au pied du mur à prises, emprunte les marches à gauche. Le chemin de ronde surplombe la trouée du ciel.",
	17:"Les grands battants s’ouvrent au pied de la tour. La porte du chemin de ronde se trouve plus haut sur le flanc voisin."
}

static func nombre() -> int:
	var ids:=[]
	for groupe:Array in GROUPES.values(): ids.append_array(groupe)
	ids.sort()
	for i in ids.size():
		if ids[i]!=i:
			push_error("005 · repère absent ou répété au rang %d"%i)
			return 0
	return ids.size()

static func indexer(p:Dictionary) -> void:
	if p.has("segments"): return
	Logis.charger(p,"karluin")
	for edifice:Dictionary in p.releves:
		for niveau:Dictionary in edifice.coupes:
			niveau.lieu=edifice.cadre
			if niveau.has("limites"):
				var r:Array=niveau.limites
				niveau.lieu=Rect2(r[0],r[1],r[2]-r[0],r[3]-r[1])
	p.sous_roche=p.sous_roche.map(func(id): return int(id))
	p.segments=[]
	for v:Array in p.voies+p.annexes+p.get("sentiers",[]):
		var lots:=[]
		for i in range(0,v.size()-1,14):
			var extrait:=v.slice(i,i+15)
			var r:=Rect2(Vector2(v[i][0],v[i][1]),Vector2.ZERO)
			for q:Array in extrait: r=r.expand(Vector2(q[0],q[1]))
			lots.append([r.grow(6.),extrait])
		p.segments.append(lots)

static func presenter(m:Control,dedans:bool) -> void:
	m.carte.altitude=m.position_carte.y if dedans else -INF
	Plan.presenter(m,dedans,601,GROUPES,NOTES,["Routes du sud","Hauts chemins"])

static func _voies(c:Control,zone:Rect2,sous:bool) -> void:
	var p:Dictionary=c.plan
	if not sous and c.pas<5.:
		Plan.bandeaux(c,p.detours.bascule,maxf(1.81,2.7/c.pas),Color("efbb77"))
		Plan.bandeaux(c,p.detours.quai,maxf(1.81,2.7/c.pas),Color("efbb77"))
		Plan.bandeaux(c,p.levee_005,maxf(.974,1.71/c.pas),Color("774936"))
		Plan.bandeaux(c,p.detours.cafe,maxf(1.36,2.1/c.pas),Color("eda169"))
	if sous:
		var lac:Vector2=c.localiser(Vector2(p.bassin[0],p.bassin[1]))
		c.draw_circle(lac,26.82/c.pas,Color("214d61"))
		for v in [p.detours.filons,p.lac]:
			Plan.bandeaux(c,v,maxf(2.22,2.77/c.pas),Color("e6ad68"))
		Plan.bandeaux(c,p.verrier,maxf(2.18,2.34/c.pas),Color("f7dfb3"))
		Plan.bandeaux(c,p.detours.tabletiers.slice(2),maxf(2.,2.74/c.pas),Color("b49cca"))
		for caveau:Array in p.caveaux.values():
			Plan.bandeaux(c,caveau.slice(0,3),maxf(2.,2.74/c.pas),Color("b49cca"))
			Plan.bandeaux(c,caveau.slice(2,4),2.*caveau[4]/c.pas,Color("8976ae"))
		for salle in [Rect2(275.,3152.,20.,16.),Rect2(-247.5,332.5,15.,15.)]:
			if zone.intersects(salle):
				c.draw_rect(Rect2(c.localiser(salle.position),salle.size/c.pas),Color("8976ae"))
	var pistes:=[]
	for i in p.segments.size():
		var tunnel:bool=i==2
		if tunnel!=sous: continue
		var couleur:=Color("d8b8ff") if tunnel else Color("efd39a") if i==0 else Color("b69e85")
		var largeur:=float(p.largeurs[i]) if i<p.voies.size() else 3.
		for section:Array in p.segments[i]:
			if not section[0].intersects(zone): continue
			var w:=maxf(1.,largeur/c.pas)
			pistes.append([section[1],w,couleur,i])
			if not sous: Plan.bandeaux(c,section[1],w+1.84,Color("665948"))
	for ruban:Array in pistes:
		var j:int=ruban[3]
		var fond:=Color(ruban[2],.44) if sous else Color("f5e1b5") if j==0 else Color("e4c69d")
		Plan.bandeaux(c,ruban[0],ruban[1],fond)
		if c.trace and j<p.voies.size():
			Plan.bandeaux(c,ruban[0],2.08 if j==0 else 1.43,ruban[2])

static func _enceintes(c:Control,zone:Rect2) -> void:
	if not zone.intersects(Rect2(2612.,-3980.,1042.,994.)): return
	if not c.plan.has("murs"):
		var murs:=[]
		for pan:Array in c.plan.enceintes:
			var ligne:Array=pan[3]
			for i in range(0,ligne.size()-1,14):
				var bout:=ligne.slice(i,i+15)
				var rect:=Rect2(Vector2(bout[0][0],bout[0][1]),Vector2.ZERO)
				for p:Array in bout: rect=rect.expand(Vector2(p[0],p[1]))
				murs.append([rect.grow(6.),bout,pan[2],pan[0]==14])
		c.plan.murs=murs
	for mur:Array in c.plan.murs:
		if not zone.intersects(mur[0]): continue
		var ep:float=maxf(1.34,mur[2]/c.pas)
		Plan.bandeaux(c,mur[1],ep+1.6,Color("483846"))
		Plan.bandeaux(c,mur[1],ep,Color("e3b786" if mur[3] else "d6c3a7"))
	# Les culées de l'arc sont à cheval sur le débouché du chemin.
	for q in [Vector2(2858.,-3178.19),Vector2(2839.,-3194.86)]:
		c.draw_circle(c.localiser(q),6.74/c.pas,Color("796261"))

static func _forteresse(c:Control,zone:Rect2) -> void:
	if not zone.intersects(Rect2(2612.,-3980.,1042.,994.)): return
	# Le ruban de cuivre garde son altitude. Un liseré sombre le sépare
	# du chemin bleu au sol quand les passages se superposent.
	var ronde:Array=c.plan.detours.ronde
	Plan.bandeaux(c,ronde,maxf(3.,7.36/c.pas),Color("3a3042"))
	Plan.bandeaux(c,ronde,maxf(2.,5.62/c.pas),Color("c28363"))
	if c.trace: Plan.bandeaux(c,ronde,1.52,Color("ffe5a0"))
	var belvedere:Array=c.plan.detours.terrasse_du_ciel[1]
	c.draw_circle(c.localiser(Vector2(belvedere[0],belvedere[1])),maxf(2.4,6.26/c.pas),Color("d79f6a"))
	var centre:Vector2=c.localiser(Vector2(3150.,-3500.))
	c.draw_circle(centre,15.24/c.pas,Color("36405d"))
	c.draw_arc(centre,15.24/c.pas,.0,TAU,48,Color("f7c889"),1.41,true)
	for id in [17,19]:
		var station:Array=c.plan.stations[id]
		var porte:Vector2=c.localiser(Vector2(station[1],station[2]))
		c.draw_circle(porte,maxf(1.86,2.77/c.pas),Color("96e1ed") if id==17 else Color("fdaa66"))

static func _ilots(c:Control,zone:Rect2) -> void:
	for t:Array in c.plan.batiments:
		var q:=Vector2(t[1],t[2])
		if not zone.has_point(q) or t[0]=="chapelle": continue
		var centre:Vector2=c.localiser(q)
		if t[0]=="arbre":
			c.draw_circle(centre,.42*t[3]/c.pas,Color("3b735e"),true,-1.,true)
			continue
		var u:Vector2=Vector2.from_angle(t[5])*.5*t[3]/c.pas
		var v:Vector2=Vector2.from_angle(t[5]+PI*.5)*.5*t[4]/c.pas
		var coins:=PackedVector2Array([centre-u-v,centre+u-v,centre+u+v,centre-u+v])
		c.draw_colored_polygon(coins,Color("794c41") if t[0]=="tente" else Color("444457"))
		coins.append(coins[0])
		c.draw_polyline(coins,Color("ded1b2"),1.,true)
	for rect:Array in c.plan.ouvertures.values():
		var a:Vector2=c.localiser(Vector2(rect[0],rect[1]))
		var b:Vector2=c.localiser(Vector2(rect[2],rect[3]))
		c.draw_rect(Rect2(a,b-a),Color("2a263c"))
		c.draw_rect(Rect2(a,b-a),Color("c2abde"),false,1.66)

static func dessiner(c:Control) -> void:
	var p:Dictionary=c.plan
	var coupe:=Logis.choisir(c)
	var sous:bool=c.sous_roche()
	c.fond_local("karluin",5,sous or not coupe.is_empty())
	if not coupe.is_empty():
		# La carte d'ensemble cadre chaque pièce. La miniature reste
		# centrée sur la marche et conserve son échelle.
		var centre:Vector2=c.centre
		var pas:float=c.pas
		if not c.mini:
			var cadre:Rect2=coupe.lieu
			c.centre=cadre.get_center()
			c.pas=maxf(cadre.size.x/(c.size.x-76.),cadre.size.y/(c.size.y-128.))
		Logis.tracer(c,coupe)
		Plan.borner(c,NOMS,0,coupe.hauteur,coupe.lieu)
		c.centre=centre
		c.pas=pas
		return
	var tout:bool=c.pas>5.
	var zone:=Rect2(c.centre-c.size*.5*c.pas,c.size*c.pas).grow(18.)
	var coin:Vector2=c.localiser(Vector2(-5120.,-5120.))
	if not c.relief_local.visible and c.paysage.size()>0 and c.paysage[0]:
		c.draw_texture_rect(c.paysage[0],Rect2(coin,Vector2.ONE*10240./c.pas),false)
	if tout:
		c.draw_arc(c.localiser(Vector2.ZERO),4840./c.pas,0.,TAU,240,Plan.OR,1.29,true)
		if c.trace:
			for i in p.voies.size():
				var couleur:=Color("d1addd") if i==2 else Plan.OR if i==0 else Color("decaac")
				Plan.bandeaux(c,p.voies[i],2.24 if i==0 else 1.45,couleur)
	else:
		if sous:
			c.draw_rect(Rect2(Vector2.ZERO,c.size),Color("242340",.88))
		else:
			_ilots(c,zone)
			_enceintes(c,zone)
		c.tracer_ouvrages("karluin",zone,sous)
		_voies(c,zone,sous)
		if not sous: _forteresse(c,zone)
	Plan.borner(c,NOMS,-1 if tout else (1 if sous else 0))
