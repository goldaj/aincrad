extends RefCounted
## Plan du lieu où l'on marche, ou de la destination survolée dans le menu.
## Dans un volume sans transition de scène, la hauteur détermine la coupe.

const FOND:=Color("172e3b")
const CONTOUR:=Color("102831")
const PAPIER:=Color("e2d5b9")
const ACCENT:=Color("f7cd83")
const PALETTE:=[PAPIER,Color("be8555"),Color("516575")]

static func charger(plan:Dictionary,lieu:="rovia") -> void:
	var doc:Variant=JSON.parse_string(FileAccess.get_file_as_string("res://monde/niveaux_%s.json"%lieu))
	plan.releves=[]
	if not doc is Array:
		push_error("Coupes intérieures absentes · "+lieu)
		return
	for fiche:Dictionary in doc:
		var b:Array=fiche.cadre
		fiche.cadre=Rect2(Vector2(b[0],b[1]),Vector2(b[2]-b[0],b[3]-b[1]))
		for niveau:Dictionary in fiche.coupes:
			for couches:Array in niveau.formes:
				for element:Array in couches:
					for k in element.size():
						var points:Array=element[k]
						var profil:=PackedVector2Array()
						for j in range(0,points.size()-2,2): profil.append(Vector2(points[j],points[j+1]))
						element[k]=profil
		plan.releves.append(fiche)


static func _palier(v:Array,q:Vector2,h:float) -> Dictionary:
	if h<=v[2]+.109 or h>=v[3]+1.848 or q.distance_squared_to(Vector2(v[0],v[1]))>11.1*11.1:
		return {}
	var n:=int(v[7])
	var fraction:float=(h-v[2])/(v[3]-v[2])
	var tour:=clampi(floori(fraction*n)+1,1,n)
	var sommet:bool=h>=v[3]-.105
	var nom:="Fanal   ·   Balcon" if sommet else "Fanal   ·   Tour %d / %d"%[tour,n]
	return {"vis":v,"hauteur":h,"titre":nom,"balcon":sommet,"formes":[[],[],[]],"escaliers":[]}


static func _vis(c:Control,niveau:Dictionary) -> void:
	var v:Array=niveau.vis
	var centre:Vector2=c.localiser(Vector2(v[0],v[1]))
	var pas:float=c.pas
	var r:float=v[4]/pas
	var n:=int(v[5])
	var entre:=int(v[6])
	var ouverture:float=TAU*entre/n
	var petit:float=v[8]/pas
	var grand:float=v[9]/pas
	var bord:float=v[10]/pas
	var sommet:bool=niveau.balcon
	# La découpe de la galerie est celle de la dernière volée dans Blender.
	if sommet:
		c.draw_circle(centre,bord,PAPIER)
		c.draw_arc(centre,bord,0.,TAU,97,CONTOUR,1.66,true)
		c.draw_arc(centre,v[11]/pas,0.,TAU,65,PALETTE[2],4.,true)
		c.draw_circle(centre,v[11]/pas,PALETTE[2])
	else:
		c.draw_circle(centre,petit,PALETTE[2])
		c.draw_arc(centre,grand,.0,TAU,n+1,CONTOUR,1.27,true)
		c.draw_arc(centre,petit,.0,TAU,n+1,CONTOUR,1.27,true)
	var a:=PI-(ouverture if sommet else TAU)
	var marches:=entre if sommet else n
	for k in marches:
		var u:=Vector2.from_angle(a+k*TAU/n)
		var b:=Vector2.from_angle(a+(k+1)*TAU/n)
		var teinte:=Color("803835").lerp(Color("c05a42"),float(k)/marches)
		var points:=PackedVector2Array([centre+u*petit,centre+u*grand,centre+b*grand,centre+b*petit])
		c.draw_colored_polygon(points,teinte)
		if k%2==0:c.draw_line(centre+u*petit,centre+u*grand,Color("d68d61"),.67,true)
	for j in (1 if sommet else 4):
		var u:=Vector2.from_angle(a+(.5+j)*PI*.5)
		var p:=centre+u*r
		var b:=u.orthogonal()
		var t:=minf(6.7,r*.115)
		c.draw_line(p-b*t,p+b*t,ACCENT,1.8,true)
		for s in [-1,1]:c.draw_line(p+b*t,p+u*s*t*.643,ACCENT,1.6,true)


static func etage(plan:Dictionary,q:Vector2,h:float) -> Dictionary:
	if plan.has("vis_fanal"):
		var palier:=_palier(plan.vis_fanal,q,h)
		if not palier.is_empty(): return palier
	for fiche:Dictionary in plan.releves:
		if not fiche.cadre.has_point(q): continue
		if fiche.has("emprise"):
			# Dans une rue oblique, les coins du cadre englobent la voie.
			var e:Array=fiche.emprise
			var local:Vector2=(q-Vector2(e[0],e[1])).rotated(-e[4]).abs()
			if local.x>e[2]*.5 or local.y>e[3]*.5: continue
		if h<fiche.coupes[0].hauteur-.21 or h>fiche.coupes[-1].hauteur+2.68: continue
		var retenu:Dictionary={}
		var meilleur:=INF
		for niveau:Dictionary in fiche.coupes:
			var ecart:=absf(niveau.hauteur-h)
			if ecart<meilleur:
				meilleur=ecart
				retenu=niveau
		return retenu
	return {}

static func choisir(c:Control) -> Dictionary:
	if c.pas>5. or c.mini and c.pas*c.size.x>100.: return {}
	if c.mini or c.accent<0 or c.centre.distance_to(c.ici)<.25:
		return etage(c.plan,c.ici,c.altitude)
	var vue:Array=c.plan.poses[c.accent]
	return etage(c.plan,Vector2(vue[0],vue[2]),vue[1])

static func tracer(c:Control,niveau:Dictionary) -> void:
	c.draw_rect(Rect2(Vector2.ZERO,c.size),FOND)
	if niveau.has("vis"): _vis(c,niveau)
	for k in [0,2,1]:
		for element:Array in niveau.formes[k]:
			for j in element.size():
				var dessin:=PackedVector2Array()
				for q:Vector2 in element[j]: dessin.append(c.localiser(q))
				var teinte:Color=PALETTE[k] if j==0 else (FOND if k==0 else PAPIER)
				c.draw_colored_polygon(dessin,teinte)
				dessin.append(dessin[0])
				c.draw_polyline(dessin,CONTOUR,.88 if k else 1.53,true)
	for e:Array in niveau.escaliers:
		var a:Vector2=c.localiser(Vector2(e[2],e[3]))
		var b:Vector2=c.localiser(Vector2(e[4],e[5]))
		var u:Vector2=a.direction_to(b)
		var v:Vector2=u.orthogonal()*(e[6]*.5/c.pas)
		c.draw_colored_polygon(PackedVector2Array([a-v,b-v,b+v,a+v]),Color("933c37"))
		var n:=clampi(int(a.distance_to(b)/4.3),6,48)
		for j in n+1:
			var q:=a.lerp(b,float(j)/n)
			c.draw_line(q-v,q+v,Color("d68d61"),.8,true)
		var p:=a.lerp(b,.59)
		var bras:=minf(v.length()*.58,8.)
		c.draw_line(a.lerp(b,.22),p,ACCENT,2.,true)
		for s in [-1,1]: c.draw_line(p,p+(-u+u.orthogonal()*s)*bras,ACCENT,2.,true)
	if not c.mini:
		var texte:String=niveau.titre
		var w:float=c.police.get_string_size(texte,HORIZONTAL_ALIGNMENT_LEFT,-1,18).x
		var coin:=Vector2(c.size.x-w-34.,12.)
		c.draw_rect(Rect2(coin,Vector2(w+20.,32.)),Color("07202ce3"))
		c.draw_string(c.police,coin+Vector2(10,22),texte,HORIZONTAL_ALIGNMENT_LEFT,-1,18,ACCENT)
