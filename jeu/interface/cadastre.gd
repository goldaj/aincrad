extends RefCounted
## Plan de proximité. Conserver les rues en mètres et les projeter par portions
## visibles. Chaque portion partage sa dernière borne avec la suivante.
const BORD=Color("645b46")
const RUE=Color("ebdbb3")
const PLACE=Color("f7eccd")
const SABLE=Color("dbc289")
const ROCHER=Color("a58db5")
const GOSKAI=Vector2(35.,3230.)

class Troncon:
	var cadre:Rect2
	var points:PackedVector2Array
	var largeur:float
	var ton:Color
	var bas:bool

var voies:Array[Troncon]=[]
var parcelles:Array[Rect2]=[]
var souterrains:=PackedByteArray()

func enregistrer(ligne:Array,largeur:float,ton:Color,bas:bool) -> void:
	for debut in range(0,ligne.size()-1,24):
		var t:=Troncon.new()
		t.largeur=largeur
		t.ton=ton
		t.bas=bas
		var fin:=mini(debut+25,ligne.size())
		for j in range(debut,fin):
			var q:=Vector2(ligne[j][0],ligne[j][1])
			t.cadre=Rect2(q,Vector2.ZERO) if j==debut else t.cadre.expand(q)
			t.points.append(q)
		t.cadre=t.cadre.grow(largeur*.5)
		voies.append(t)

func indexer(p:Dictionary,galeries:bool,projection:Callable) -> void:
	for i in p.annexes.size():
		var bas:bool=galeries and i>=61 and i<=71
		enregistrer(p.annexes[i],3.5,ROCHER if bas else RUE,bas)
	for i in p.voies.size():
		var mode:String=p.modes[i]
		var bas:=mode=="souterrain"
		var ton:=ROCHER if bas else SABLE if mode=="sentier" else PLACE
		enregistrer(projection.call(p,i),p.largeurs[i],ton,bas)
	for t:Array in p.batiments:
		var q:=Vector2(t[1],t[2])
		parcelles.append(Rect2(q,Vector2.ZERO).grow(.5*Vector2(t[3],t[4]).length()))
		souterrains.append(int(galeries and q.distance_to(GOSKAI)<274.))

func rues(c:Control,zone:Rect2,sous:bool,site:String) -> void:
	var vue:=Transform2D(0.,Vector2.ONE/c.pas,0.,c.localiser(Vector2.ZERO))
	var bord:=Color("594e6d") if sous else BORD
	var largeur:=1.4 if c.mini else 2.2
	var emprise:=zone.grow(c.pas*2.)
	var lignes:Array[PackedVector2Array]=[]
	var visibles:Array[Troncon]=[]
	if sous:
		c.draw_rect(Rect2(Vector2.ZERO,c.size),Color("1c2236"))
		if emprise.grow(276.).has_point(GOSKAI):
			c.draw_circle(c.localiser(GOSKAI),276./c.pas,Color("3b3853"),true,-1.,true)
			c.draw_circle(c.localiser(GOSKAI),276./c.pas,ROCHER,false,1.3,true)
	c.tracer_ouvrages(site,zone,sous)
	# Le trait de rive passe sous toutes les chaussées, y compris au carrefour.
	for t:Troncon in voies:
		if t.bas!=sous or not emprise.intersects(t.cadre,true): continue
		var points:=vue*t.points
		var l:=maxf(1.45,t.largeur/c.pas)
		c.draw_polyline(points,bord,l+largeur,true)
		lignes.append(points)
		visibles.append(t)
	for i in lignes.size():
		var t:=visibles[i]
		c.draw_polyline(lignes[i],t.ton,maxf(1.45,t.largeur/c.pas),true)

## Distinguer une façade, un arbre et une tente même quand la carte est petite.
static func emprise(centre:Vector2,t:Array,pas:float) -> PackedVector2Array:
	var axe:=Vector2.from_angle(t[5])
	var u:Vector2=axe*.5*t[3]/pas
	var v:Vector2=Vector2(-axe.y,axe.x)*.5*t[4]/pas
	return PackedVector2Array([centre-u-v,centre+u-v,centre+u+v,centre-u+v])

func constructions(c:Control,zone:Rect2,sous:bool) -> void:
	var ombre:=Vector2(1.65,2.4) if not c.mini else Vector2(1.,1.4)
	var decalage:=Transform2D(0.,ombre)
	var bord:=Color("413d3b")
	var portee:=Color("18282a",.39)
	var vue:=zone.grow(4.*c.pas)
	for i in parcelles.size():
		if not vue.intersects(parcelles[i]) or bool(souterrains[i])!=sous: continue
		var t:Array=c.plan.batiments[i]
		var q:Vector2=c.localiser(Vector2(t[1],t[2]))
		var forme:String=t[0]
		var r:float=minf(t[3],t[4])*.5/c.pas
		if forme in ["arbre","puits","fontaine","tronc"]:
			var vert:=forme=="arbre" or forme=="tronc"
			c.draw_circle(q+ombre,r,portee,true,-1.,true)
			c.draw_circle(q,r,Color("244338") if vert else bord,true,-1.,true)
			c.draw_circle(q,maxf(.7,r-.95),Color("407554") if vert else Color("98dfeb"),true,-1.,true)
			if r>3.:
				c.draw_circle(q-Vector2.ONE*r*.19,r*.59,Color("6c955e") if vert else Color("2e7085"),true,-1.,true)
			continue
		var coins:=emprise(q,t,c.pas)
		var ton:=Color("b96745")
		match forme:
			"tente": ton=Color("d68742")
			"kiosque": ton=Color("398682")
			"portail": ton=Color("ecc462")
			"toit": ton=Color("99604b") if i%3==0 else ton
			_: ton=Color("556d84")
		c.draw_colored_polygon(decalage*coins,portee)
		c.draw_colored_polygon(coins,ton.darkened(.21))
		if r>2.8:
			var a:Vector2=coins[0].lerp(coins[3],.5)
			var b:Vector2=coins[1].lerp(coins[2],.5)
			var vers_nord:bool=(coins[0]-a).dot(Vector2(-.45,-1.))>=0.
			var u:=0 if vers_nord else 3
			var v:=1 if vers_nord else 2
			c.draw_colored_polygon(PackedVector2Array([a,coins[u],coins[v],b]),ton.lightened(.18))
			if forme=="kiosque" or forme=="tente":
				c.draw_colored_polygon(PackedVector2Array([coins[0],q,coins[3]]),ton)
				c.draw_colored_polygon(PackedVector2Array([coins[1],q,coins[2]]),ton.darkened(.08))
			else:
				c.draw_line(a,b,ton.lightened(.41),.95,true)
		coins.append(coins[0])
		c.draw_polyline(coins,bord,1.15,true)
