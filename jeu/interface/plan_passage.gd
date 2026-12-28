extends Control
## Carte et mini-carte partagent les mêmes axes que les galeries.
const ENCRE=Color("0a222d")
const OR=Color("f8ce81")
const SOL=Color("91b5b7")
const MENTHE=Color("82ffe1")
var police:Font
var plan:Dictionary
var pas:=1.
var centre:=Vector2.ZERO
var ici:=Vector2.INF
var cap:=0.
var mini:=false
var trace:=true
var accent:=-1
var emprise:Rect2

func point(a:Array) -> Vector2:
	return Vector2(a[0],a[1])

func initialiser(d:Dictionary,texte:Font,petit:=false) -> void:
	plan=d
	clip_contents=true
	police=texte
	mini=petit
	mouse_filter=Control.MOUSE_FILTER_IGNORE
	emprise=Rect2(point(plan.axe[0]),Vector2.ZERO)
	for ligne:Array in [plan.axe]+plan.annexes:
		for q:Array in ligne: emprise=emprise.expand(point(q))
	for a:Array in plan.pieces:
		var s:=Vector2(a[2],a[3])
		emprise=emprise.merge(Rect2(point(a)-s*.5,s))
	cadrer()

func quartier() -> void:
	centre=Vector2.ZERO
	pas=354./size.y
	queue_redraw()

func cadrer() -> void:
	var marge:=36. if not mini else 17.
	pas=maxf(emprise.size.x/(size.x-marge*2.),emprise.size.y/(size.y-marge*2.))
	centre=emprise.get_center()
	queue_redraw()

func localiser(q:Vector2) -> Vector2:
	return (q-centre)/pas+size*.5

func suivre(p:Vector2,direction:float,niveau:int) -> void:
	ici=p-Vector2(plan.centre[0],plan.centre[2])
	cap=direction
	if niveau==2:
		cadrer()
	else:
		pas=(72. if niveau==0 else 178.)/size.x
		centre=ici
	queue_redraw()

func _ligne(chemin:Array,rayon:float,c:Color) -> void:
	var pts:=PackedVector2Array()
	for q:Array in chemin: pts.append(localiser(point(q)))
	var zone:=Rect2(Vector2.ZERO,size).grow(rayon)
	if mini and pts.size()==2 and not zone.has_point(pts[0]) and not zone.has_point(pts[1]):
		if not zone.intersects(Rect2(pts[0],pts[1]-pts[0]).abs().grow(1.)): return
	draw_polyline(pts,c,rayon,true)

func _draw() -> void:
	if plan.is_empty(): return
	draw_rect(Rect2(Vector2.ZERO,size),ENCRE)
	var fond:=Color("183944")
	var pas_grille:=25. if pas>.48 else 10.
	for i in 2:
		var u:=Vector2.RIGHT if i==0 else Vector2.DOWN
		var v:=Vector2.DOWN if i==0 else Vector2.RIGHT
		var t:=fposmod(size[i]*.5-centre[i]/pas,pas_grille/pas)
		while t<size[i]:
			draw_line(u*t,u*t+v*size[1-i],fond,1.)
			t+=pas_grille/pas
	for marge in [3.2,0.]:
		var bord:bool=marge>0.
		var teinte:=Color("365763") if bord else SOL
		for chemin:Array in plan.annexes:
			_ligne(chemin,maxf(3.2,plan.secondaire/pas)+marge,teinte)
		_ligne(plan.axe,maxf(4.,plan.largeur/pas)+marge,teinte)
		for salle:Array in plan.pieces:
			var q:=localiser(point(salle))
			var s:Vector2=Vector2(salle[2],salle[3])/pas+Vector2.ONE*marge
			if not Rect2(Vector2.ZERO,size).grow(s.length()*.5).has_point(q): continue
			var c:=teinte if bord or salle[4] not in ["repos","nef","up"] else Color("c4d9b2")
			if salle[4] in ["roche","goutte","nef","rot"]:
				var points:=PackedVector2Array()
				for j in 20: points.append(q+Vector2.from_angle(j*PI*.1)*s*.5)
				draw_colored_polygon(points,c)
			else:
				draw_rect(Rect2(q-s*.5,s),c)
	if plan.has("batiments") and pas<1.6:
		for route:Array in plan.annexes:
			_ligne(route,maxf(1.,2.1/pas),Color("e3cb99"))
		draw_arc(localiser(Vector2.ZERO),148./pas,0.,TAU,128,Color("c59878"),maxf(2.,4./pas),true)
		for b:Array in plan.batiments:
			var q:=localiser(point(b))
			if not Rect2(Vector2.ZERO,size).grow(53.).has_point(q): continue
			draw_set_transform(q,b[4])
			var boite:=Vector2(b[2],b[3])/pas
			draw_rect(Rect2(-boite*.5,boite),Color("835544"))
			draw_rect(Rect2(-boite*.5,boite),Color("eac496"),false,1.,true)
		draw_set_transform(Vector2.ZERO)
	for a:Array in plan.volees:
		for j in 8:
			var q:=localiser(Vector2(a[0],lerpf(a[1],a[2],j/7.)))
			var u:Vector2=Vector2.RIGHT*(a[6]*.42/pas)
			draw_line(q-u,q+u,ENCRE,1.,true)
	for a:Array in plan.get("escaliers",[]):
		var p:=Vector2(a[0],a[1])
		var u:=Vector2(a[2],a[3])
		var v:Vector2=u.orthogonal()*(a[5]*.427/pas)
		for j in 8:
			var q:Vector2=localiser(p+u*a[4]*(j/7.-.5))
			draw_line(q-v,q+v,ENCRE,1.,true)
	if trace:
		_ligne(plan.axe,3.8,Color("524729"))
		_ligne(plan.axe,2.,OR)
	for i in plan.stations.size():
		var t:Array=plan.stations[i]
		var q:=localiser(Vector2(t[1],t[2]))
		if mini and plan.has("batiments") and pas>1.6 and i>1 and i!=4: continue
		var r:=8. if mini else (15. if i==accent else 11.)
		if not Rect2(Vector2.ZERO,size).grow(-r).has_point(q): continue
		if not mini and plan.has("batiments") and pas>1.6 and i>1:
			var decal:Vector2=[Vector2(0,51),Vector2(-12,33),Vector2(1,2),Vector2(36,2),Vector2(-34,-23),Vector2(-2,-56),Vector2(55,29)][i-2]
			var cible:=localiser(Vector2.ZERO)+decal
			draw_line(q,cible,OR,1.3,true)
			q=cible
		if not mini and ici.is_finite() and q.distance_to(localiser(ici))<26.:
			var etiquette:=q+Vector2(29. if q.x<size.x*.5 else -29.,0)
			draw_line(q,etiquette,OR,1.6,true)
			q=etiquette
		var porte:bool=i==0 or (i==plan.stations.size()-1 and plan.reperes.size()>1)
		var encre:=OR if porte else Color("dfede4")
		if porte: draw_circle(q,r+3.4,OR,false,1.3,true)
		draw_circle(q,r+1.5,ENCRE,true,-1.,true)
		draw_circle(q,r,MENTHE if i==accent else encre,true,-1.,true)
		draw_string(police,q+Vector2(-13,4.5),str(i+1),HORIZONTAL_ALIGNMENT_CENTER,26,12 if mini else 14,ENCRE)
	if mini: return
	draw_string(police,Vector2(12,27),"N",HORIZONTAL_ALIGNMENT_CENTER,22,16,OR)
	draw_line(Vector2(23,36),Vector2(23,57),OR,1.65,true)
	draw_colored_polygon([Vector2(23,31),Vector2(19,40),Vector2(27,40)],OR)
	if plan.has("batiments") and pas>1.6:
		draw_string(police,localiser(Vector2.ZERO)+Vector2(83,14),"Urbus",HORIZONTAL_ALIGNMENT_LEFT,93,15,OR)
	var bas:=Vector2(23,size.y-28.)
	var longueur:=200. if plan.has("batiments") and pas>1.6 else 50.
	draw_line(bas,bas+Vector2.RIGHT*longueur/pas,OR,2.)
	draw_string(police,bas-Vector2(0,8),"%d m"%int(longueur),HORIZONTAL_ALIGNMENT_LEFT,85,13,OR)
	if ici.is_finite() and Rect2(Vector2.ZERO,size).has_point(localiser(ici)):
		draw_set_transform(localiser(ici),-cap)
		draw_circle(Vector2.ZERO,13.,Color(ENCRE,.78),true,-1.,true)
		draw_circle(Vector2.ZERO,14.,MENTHE,false,1.4,true)
		draw_colored_polygon([Vector2(0,-14),Vector2(9,8),Vector2(0,4),Vector2(-9,8)],MENTHE)
		draw_set_transform(Vector2.ZERO)
