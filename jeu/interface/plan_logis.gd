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

static func etage(plan:Dictionary,q:Vector2,h:float) -> Dictionary:
	for fiche:Dictionary in plan.releves:
		if not fiche.cadre.has_point(q): continue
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
