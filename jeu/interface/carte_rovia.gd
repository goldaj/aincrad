extends RefCounted
## Rives, chenaux et emprises du 004. Les tracés suivent le cheminement jouable.
const Plan=preload("res://interface/carte_etage.gd")
const Logis=preload("res://interface/plan_logis.gd")
const EAU=Color("225b71")
const BORD=Color("7eb8ac")
const QUAI=Color("928363")
const PIERRE=Color("cab692")
const BATI=Color("c97b59")
const GROUPES={
	"Îlot":[0,1,2,3,35,44],
	"Amont":[4,30,45],
	"Rovia":[5,6,7,8,9,10,12,43],
	"Bateliers":[36,38,89,11,37,88,66,67],
	"Verriers":[14,60,61,62,63,64,65],
	"Corniche":[15,31,46,47,34],
	"Rive est":[13,83,82,32,75,76,77,78],
	"Fanal":[33,79,80,81],
	"Caldeira":[16,17],
	"Usco":[18,39,40,90,91],
	"Souterrain":[19,48,49,50,51,52,53],
	"Fort":[54,20,55,56,59,57,58],
	"Lac":[21,22,23,74],
	"Yofel":[24,26,25,41,42,71,72,73],
	"Village":[27,84,85,86,87],
	"Tour":[68,28,69,70,29]
}
const NOMS={
	0:["Îlot",10,-7], 6:["Rovia",10,-6], 13:["Bois",9,-6], 14:["Village",-64,-6],
	16:["Caldeira",12,5], 18:["Usco",-48,4], 20:["Fort",-38,5], 25:["Yofel",11,4],
	29:["Tour",11,5], 30:["Sources",-65,-6], 31:["Oratoire",-72,4],
	32:["Viviers",11,4], 33:["Fanal",11,4]
}
const NOTES={
	0:"Au pied du grand arbre, les battants de pierre ramènent au 003. De l’autre côté du pavillon, la pente de mousse descend jusqu’à l’eau. La barque y prend le relais.",
	1:"Depuis la grève, l’arbre étend ses branches sur la toiture du pavillon. Longe le pied de la falaise pour trouver les deux ouvertures.",
	2:"En remontant ce bras à l’ouest de l’îlot, tu rejoins le rideau des fougères.",
	3:"Du côté du soleil levant, le goulet le plus étroit débouche sur la rivière qui rejoint Rovia.",
	4:"Vers l’est, la rivière s’élargit. Suis son cours jusqu’au quai nord de Rovia.",
	6:"Les quatre quartiers s’ouvrent autour de la place. Quatre passages en arche relient les quais du centre aux rives. Le canal du sud conduit au grand méandre.",
	29:"Devant les portes du parvis, appuie sur E pour entrer dans la tour. Au pied du premier escalier, la même commande ramène au canyon."
}

static func nombre() -> int:
	# La répartition des onglets donne la limite, même lors d'un ajout.
	var ids:=[]
	for groupe:Array in GROUPES.values(): ids.append_array(groupe)
	ids.sort()
	for i in ids.size():
		if ids[i]!=i:
			push_error("004 · point absent ou répété dans les onglets au rang %d"%i)
			return 0
	return ids.size()

static func indexer(p:Dictionary) -> void:
	if p.has("segments"): return
	p.sous_roche=p.sous_roche.map(func(id): return int(id))
	Logis.charger(p)
	p.empreintes=[]
	var formes:Variant=JSON.parse_string(FileAccess.get_file_as_string("res://monde/emprises_rovia.json"))
	if not formes is Array:
		push_error("Carte des rives introuvable")
		return
	for lot:Array in formes:
		var cadre:=Rect2(Vector2(lot[1][0],lot[1][1]),Vector2(lot[1][2]-lot[1][0],lot[1][3]-lot[1][1]))
		var dessins:=[]
		for forme:Array in lot[2]:
			var lignes:=[]
			for coords:Array in forme[1]:
				var trace:=PackedVector2Array()
				for i in range(0,coords.size()-2,2): trace.append(Vector2(coords[i],coords[i+1]))
				lignes.append(trace)
			dessins.append([int(forme[0]),lignes])
		p.empreintes.append([bool(lot[0]),cadre,dessins])
	p.segments=[]
	for chemin:Array in p.voies:
		var lots:=[]
		for j in range(0,chemin.size()-1,20):
			var bout:=chemin.slice(j,j+21)
			var r:=Rect2(Vector2(bout[0][0],bout[0][1]),Vector2.ZERO)
			for q:Array in bout: r=r.expand(Vector2(q[0],q[1]))
			r=r.grow(18.)
			lots.append([r.position.x,r.position.y,r.size.x,r.size.y,bout])
		p.segments.append(lots)

static func presenter(m:Control,dedans:bool) -> void:
	m.carte.altitude=m.position_carte.y if dedans else -INF
	Plan.presenter(m,dedans,501,GROUPES,NOTES,["Rivières du nord","Lacs du sud"])

static func _canal(c:Control,a:Vector2,b:Vector2,w:float) -> void:
	var p:Vector2=c.localiser(a)
	var q:Vector2=c.localiser(b)
	c.draw_line(p,q,Plan.SOMBRE,(w+1.4)/c.pas,true)
	c.draw_line(p,q,EAU,w/c.pas,true)

static func _ville(c:Control) -> void:
	var a:Vector2=c.localiser(Vector2(732.,-3228.))
	c.draw_rect(Rect2(a,Vector2(616.,616.)/c.pas),QUAI)
	for bras:Array in c.plan.canaux: _canal(c,c.point(bras[0]),c.point(bras[1]),10.)
	_canal(c,Vector2(1040,-3230),Vector2(1040,-2610),18.)
	_canal(c,Vector2(728,-2920),Vector2(1352,-2920),18.)
	_canal(c,Vector2(963,-2766),Vector2(963,-2689),4.6)
	var centre:Vector2=c.localiser(Vector2(1040.,-2920.))
	for r in [36.,21.]:
		c.draw_rect(Rect2(centre-Vector2.ONE*r/c.pas,Vector2.ONE*(2.*r)/c.pas),EAU if r>22. else PIERRE)
	for voie:Array in c.plan.annexes:
		Plan.bandeaux(c,voie,maxf(1.,3.4/c.pas),Color("b8a57e"))
	for voie:Array in c.plan.passerelles:
		Plan.bandeaux(c,voie,maxf(2.,5./c.pas),Plan.SOMBRE)
		Plan.bandeaux(c,voie,maxf(1.7,3.8/c.pas),PIERRE)
	for x in [-15.351,15.351]:
		for s in [-1,1]:
			c.draw_line(centre+Vector2(x,s*16.)/c.pas,centre+Vector2(x,s*40.)/c.pas,PIERRE,4.5/c.pas,true)

static func _bati(c:Control,zone:Rect2) -> void:
	for b:Array in c.plan.batiments:
		var q:=Vector2(b[1],b[2])
		var s:=Vector2(b[3],b[4])
		if not zone.grow(s.length()).has_point(q): continue
		s/=c.pas
		c.draw_set_transform(c.localiser(q),b[5])
		if b[0] in ["tour","puits","phare","arbre"]:
			var couleur:=Color("387458") if b[0]=="arbre" else Color("8c5749")
			c.draw_circle(Vector2.ZERO,s.x*.5,couleur,true,-1.,true)
			c.draw_circle(Vector2.ZERO,s.x*.5,Plan.SOMBRE,false,1.,true)
		else:
			c.draw_rect(Rect2(-s*.5,s),BATI)
			c.draw_rect(Rect2(-s*.5,s),Plan.SOMBRE,false,1.)
		c.draw_set_transform(Vector2.ZERO)

static func _souterrain(c:Control) -> bool:
	if c.pas>5.: return false
	if c.mini or c.accent<0: return c.plan.get("sous_voute",false)
	return (c.accent+501) in c.plan.sous_roche

static func _ouvrages(c:Control,zone:Rect2,souterrain:bool) -> void:
	var eau:=Color("275674")
	var rives:=Color("8fdae8")
	var fond:=Color("121f33")
	var palette:=[PIERRE,BATI,QUAI,eau,Color("667c99"),Color("c4ab80")]
	if souterrain:
		c.draw_rect(Rect2(Vector2.ZERO,c.size),fond)
		palette[0]=Color("c69c61")
	for lot:Array in c.plan.empreintes:
		if lot[0]!=souterrain or not zone.intersects(lot[1]): continue
		# Centrer les petits polygones près de l'origine pour limiter
		# l'erreur de triangulation à plusieurs kilomètres du centre.
		for forme:Array in lot[2]:
			var couleur:Color=palette[forme[0]]
			var ombre:Color=rives if forme[0]==3 else Plan.SOMBRE
			var contour:=true
			for pts:PackedVector2Array in forme[1]:
				var trace:=PackedVector2Array()
				for p in pts: trace.append(c.localiser(p))
				if forme[0]==5:
					c.draw_colored_polygon(trace,couleur if contour else Color("476945"))
					contour=false
					continue
				c.draw_colored_polygon(trace,couleur if contour else (eau if souterrain else EAU))
				trace.append(trace[0])
				c.draw_polyline(trace,ombre,.83 if c.mini else 1.07,true)
				contour=false


static func dessiner(c:Control) -> void:
	var p:Dictionary=c.plan
	var tout:bool=c.pas>5.
	var coupe:=Logis.choisir(c)
	if not coupe.is_empty():
		Logis.tracer(c,coupe)
		Plan.borner(c,NOMS,0,coupe.hauteur)
		return
	var dedans:=_souterrain(c)
	var zone:=Rect2(c.centre-c.size*.5*c.pas,c.size*c.pas)
	var coin:Vector2=c.localiser(Vector2(-4900.,-4900.))
	c.draw_texture_rect(c.paysage[0],Rect2(coin,Vector2.ONE*9800./c.pas),false)
	if tout: c.draw_arc(c.localiser(Vector2.ZERO),4850./c.pas,0.,TAU,180,Plan.OR,1.31,true)
	elif dedans: _ouvrages(c,zone,true)
	else:
		if zone.intersects(Rect2(671,-3290,740,740)): _ville(c)
		if zone.intersects(Rect2(-1210,-4320,460,774)):
			Plan.bandeaux(c,p.voies[1],3./c.pas,EAU)
		_ouvrages(c,zone,false)
		_bati(c,zone)
		for pont:Array in p.pontons: Plan.bandeaux(c,pont,maxf(2.6,4.2/c.pas),PIERRE)
	if c.trace:
		for i in p.voies.size():
			if dedans and i!=11: continue
			var eau:bool=p.modes[i] in ["barque","canal"] and i!=0
			var principal:bool=i in [0,1,4,5,6,12]
			if tout and i>=18: continue
			var couleur:Color=Color("88d9db") if eau else Plan.OR
			if i==11: couleur=Color("d1addd")
			if principal: couleur=Color("d7ffec") if eau else Plan.OR
			var largeur:=2.1 if principal else 1.43
			if i==11 and not tout and not dedans:
				Plan.bandeaux(c,p.voies[i].slice(0,22),largeur,couleur)
				Plan.bandeaux(c,p.voies[i].slice(225),largeur,couleur)
			elif tout or not c.plan.has("segments"):
				Plan.bandeaux(c,p.voies[i],largeur,couleur)
			else:
				for segment:Array in p.segments[i]:
					var r:=Rect2(segment[0],segment[1],segment[2],segment[3])
					if zone.intersects(r): Plan.bandeaux(c,segment[4],largeur,couleur)
		if not tout:
			for nom:String in p.detours:
				if (nom in p.detours_couverts)==dedans: Plan.bandeaux(c,p.detours[nom],2.4,Plan.OR)
	Plan.borner(c,NOMS,-1 if tout else (1 if dedans else 0))
