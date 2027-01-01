extends Control
const Ouvrages=preload("res://interface/ouvrages_plan.gd")
const Cadastre=preload("res://interface/cadastre.gd")
const ReliefLocal=preload("res://interface/relief_carte.gd")
const Atlas=preload("res://plateau/atlas.gd")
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
var selection:Array=[]
var emprise:Rect2
var ouvrages:Ouvrages
var cadastre:Cadastre
var relief_local:ReliefLocal
var paysage:Array[Texture2D]=[]
var en_haut:=false
var altitude:=0.
var interieur:=""
# Pointes des traits de rappel. Le point d'intérêt conserve sa position réelle.
const DECALAGES=[Vector2(-16,66),Vector2(-31,32),Vector2(0,0),Vector2(36,-8),
	Vector2(-42,-18),Vector2(-8,-57),Vector2(53,26)]


func effacer() -> void:
	interieur=""
	plan={}
	en_haut=false
	paysage.clear()
	ouvrages=null
	cadastre=null
	if relief_local: relief_local.vider()
	queue_redraw()

func point(a:Array) -> Vector2:
	return Vector2(a[0],a[1])

func initialiser(d:Dictionary,texte:Font,petit:=false) -> void:
	plan=d
	interieur=""
	en_haut=false
	paysage.clear()
	ouvrages=null
	cadastre=null
	if relief_local: relief_local.vider()
	if d.get("format","")=="aincrad.zumfut/1":
		paysage.append(load("res://art/zumfut/carte.png"))
	if d.get("format","")=="aincrad.rovia/1":
		paysage.append(load("res://art/rovia/carte.png"))
		preload("res://interface/carte_rovia.gd").indexer(d)
	var nom_site:=Atlas.depuis_plan(d)
	if not relief_local and (not nom_site.is_empty() or d.get("format","")=="aincrad.karluin/1"):
		relief_local=ReliefLocal.new()
		add_child(relief_local)
	if not nom_site.is_empty():
		paysage.append(load("res://art/"+nom_site.to_lower()+"/carte.webp"))
	if d.get("format","")=="aincrad.karluin/1":
		paysage.append(load("res://art/karluin/carte.png"))
		preload("res://interface/carte_karluin.gd").indexer(d)
	for bande:Array in d.get("fonds",[]):
		paysage.append(load("res://art/urbus/"+bande[0]+".png"))
	clip_contents=true
	police=texte
	mini=petit
	mouse_filter=Control.MOUSE_FILTER_IGNORE
	emprise=Rect2(point(plan.axe[0]),Vector2.ZERO)
	for ligne:Array in [plan.axe]+plan.annexes:
		for q:Array in ligne: emprise=emprise.expand(point(q))
	for q:Array in plan.get("contour",[]): emprise=emprise.expand(point(q))
	for a:Array in plan.pieces:
		var s:=Vector2(a[2],a[3])
		emprise=emprise.merge(Rect2(point(a)-s*.5,s))
	cadrer()

func quartier(bourg:=false) -> void:
	interieur=""
	centre=point(plan.marome.centre) if bourg else Vector2.ZERO
	pas=(218. if bourg else 354.)/size.y
	queue_redraw()

func sous_roche() -> bool:
	if mini or accent<0: return plan.get("sous_voute",false)
	for id in plan.get("sous_roche",[]):
		if int(id)==int(plan.premier)+accent: return true
	return false

func cadrer() -> void:
	interieur=""
	var marge:=36. if not mini else 17.
	pas=maxf(emprise.size.x/(size.x-marge*2.),emprise.size.y/(size.y-marge*2.))
	centre=emprise.get_center()
	queue_redraw()

func localiser(q:Vector2) -> Vector2:
	return (q-centre)/pas+size*.5

func sur_crete(p:Vector3) -> bool:
	if plan.get("format","")=="aincrad.karluin/1":
		return p.y>33. and p.x>3000. and p.z< -3090.
	if plan.get("format","")=="aincrad.zumfut/1":
		return p.y>28.9 and Vector2(p.x-780.,p.z-1831.).length()<77.
	if not plan.has("ponts") or p.y-plan.centre[1]<38.5: return false
	return Vector2(p.x-plan.centre[0],p.z-plan.centre[2]).length()<172.

func suivre(p:Vector2,direction:float,niveau:int,haut:=false) -> void:
	en_haut=haut
	ici=p-Vector2(plan.centre[0],plan.centre[2])
	cap=direction
	if niveau==2:
		cadrer()
	else:
		if plan.get("format","")=="aincrad.cristal/1":
			pas=(13. if niveau==0 else 24.)/size.x
		elif plan.get("format","")=="aincrad.interieur/1":
			pas=(22. if niveau==0 else 47.)/size.x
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

func _ponts() -> void:
	# La silhouette des toitures reste lisible sous les sept voies hautes.
	var q:=localiser(Vector2.ZERO)
	draw_rect(Rect2(Vector2.ZERO,size),Color(ENCRE,.66))
	for marge in [3.8,0.]:
		var bord:bool=marge>0.
		var couleur:=ENCRE if bord else (OR if trace else SOL)
		draw_arc(q,148./pas,0.,TAU,224,couleur,4./pas+marge,true)
		for a:Array in plan.ponts:
			var u:=point(a).normalized()
			draw_line(q,q+u*(148./pas),couleur,maxf(2.4,1.65/pas)+marge,true)
		draw_circle(q,5./pas+marge*.54,couleur,true,-1.,true)
	for a:Array in plan.ponts:
		var b:=q+point(a).normalized()*(148./pas)
		draw_circle(b,maxf(3.,1.8/pas),ENCRE,true,-1.,true)
		draw_circle(b,maxf(1.7,1./pas),MENTHE,true,-1.,true)


func ouvrir_plan(nom:String) -> void:
	interieur=nom
	if nom=="grotte":
		centre=Vector2(-595.,8200.)
		pas=389./size.y
	elif nom=="chambre":
		centre=Vector2(1171.,7911.)
		pas=26./size.y
	elif nom=="galerie":
		centre=Vector2(-51.5,-114.)
		pas=64./size.y
	else:
		centre=Vector2(41.5,.0)
		pas=25./size.y
	queue_redraw()

func dans_grotte(p:Vector3) -> bool:
	if p.z<8069. or p.z>8355. or p.x< -805. or p.x> -432. or p.y<47. or p.y>65.: return false
	if not plan.get("plans_urbus",{}).has("grotte"): return false
	var fiche:Dictionary=plan.plans_urbus.grotte
	var pos:=Vector2(p.x,p.z)
	if (pos-Vector2(-450.,8330.)).dot(Vector2(.729,.684))>1.: return false
	for a:Array in fiche.salles:
		if ((pos-point(a))/Vector2(a[2],a[3])).length_squared()<=.26: return true
	for voie:Array in [fiche.ligne]+fiche.branches:
		var r2:=10.89 if voie==fiche.ligne else 5.53
		for i in range(1,voie.size()):
			var q:=Geometry2D.get_closest_point_to_segment(pos,point(voie[i-1]),point(voie[i]))
			if q.distance_squared_to(pos)<r2: return true
	return false

func _courant(fiche:Dictionary) -> void:
	for bord in [true,false]:
		var ton:=Color("d9b677") if bord else Color("34575d")
		var marge:=1.6 if bord else 0.
		for voie:Array in [fiche.ligne]+fiche.branches:
			var r:float=(3.2 if voie==fiche.ligne else 2.26)/pas+marge
			_ligne(voie,2.*r,ton)
			for p:Array in voie: draw_circle(localiser(point(p)),r,ton,true,-1.,true)
		for a:Array in fiche.salles:
			var ellipse:=PackedVector2Array()
			for i in 36:
				ellipse.append(localiser(point(a)+Vector2.from_angle(i*TAU/36.)*(.5*Vector2(a[2],a[3])+Vector2.ONE*marge*pas)))
			draw_colored_polygon(ellipse,ton)
	_ligne(fiche.ligne,maxf(1.7,1.52/pas),Color("6acabf"))
	if trace:
		_ligne(fiche.ligne,1.5,OR)
		for voie:Array in fiche.branches: _ligne(voie,1.2,OR)
	if mini: return
	draw_string(police,Vector2(21,30),"Sous le jardin    ·    Le courant",HORIZONTAL_ALIGNMENT_LEFT,430,19,OR)
	draw_string(police,Vector2(size.x-46,30),"N ↑",HORIZONTAL_ALIGNMENT_LEFT,41,15,MENTHE)
	for i in fiche.jalons.size():
		var a:Array=fiche.jalons[i]
		var q:=localiser(point(a))
		var sens:float=[1.,-1.,1.,-1.,1.,-1.][i]
		var t:=q+Vector2(sens*39.,[-9.,23.,-34.,25.,-44.,27.][i])
		var teinte:=MENTHE if accent==121+i else OR
		draw_line(q,t,teinte,1.3,true)
		draw_circle(q,4.,teinte,true,-1.,true)
		draw_circle(t,4.,teinte,true,-1.,true)
		var decalage:=Vector2(9.,5.) if sens>0. else Vector2(-170.,5.)
		draw_string(police,t+decalage,a[3],HORIZONTAL_ALIGNMENT_LEFT if sens>0. else HORIZONTAL_ALIGNMENT_RIGHT,161,14,teinte)
	var bas:=Vector2(23.,size.y-24.)
	draw_line(bas,bas+Vector2.RIGHT*50./pas,OR,2.)
	draw_string(police,bas+Vector2(0.,-7.),"50 m",HORIZONTAL_ALIGNMENT_LEFT,80,14,OR)
	_visiteur()

func _interieur() -> void:
	var fiche:Dictionary=plan.plans_urbus[interieur]
	if interieur=="grotte":
		_courant(fiche)
		return
	var galerie:=interieur=="galerie"
	var voie:Array=fiche.ligne.slice(0,-1) if galerie else fiche.ligne
	var largeur:float=fiche.largeur/pas
	var grille:=5./pas
	for i in 2:
		var u:=Vector2.RIGHT if i==0 else Vector2.DOWN
		var t:=fposmod(size[i]*.5-centre[i]/pas,grille)
		while t<size[i]:
			draw_line(u*t,u*t+Vector2(u.y,u.x)*size[1-i],Color("1b3943"),1.)
			t+=grille
	for bord in [true,false]:
		var ton:=Color("d9b677") if bord else Color("447170")
		var marge:=3. if bord else 0.
		_ligne(voie,largeur+2.*marge,ton)
		for a:Array in voie:
			var q:=localiser(point(a))
			draw_circle(q,largeur*.5+marge,ton,true,-1.,true)
		for a:Array in fiche.salles:
			var q:=localiser(point(a))
			var s:=Vector2(a[2],a[3])/pas
			draw_rect(Rect2(q-s*.5,s).grow(marge),ton)
	for e:Array in fiche.escaliers:
		var a:=localiser(point(voie[e[0]]))
		var b:=localiser(point(voie[e[1]]))
		var n:Vector2=(b-a).normalized().orthogonal()*largeur*.42
		for i in int(e[2]):
			var q:=a.lerp(b,(i+.5)/e[2])
			draw_line(q-n,q+n,ENCRE,1.,true)
	if trace: _ligne(voie,2.,OR)
	if galerie:
		var q:=localiser(point(voie[-1]))
		draw_circle(q,1.21/pas,ENCRE,true,-1.,true)
		for h in range(-2,3):
			var t:=q+Vector2.UP*h*.31/pas
			draw_line(t-Vector2.RIGHT*.49/pas,t+Vector2.RIGHT*.49/pas,OR,1.5,true)
	if interieur=="chambre":
		_plan_chambre(voie)
		return
	if mini: return
	var titre:="Maison du nord    ·    Galerie" if galerie else "Temple    ·    Chambre haute"
	draw_string(police,Vector2(21,30),titre,HORIZONTAL_ALIGNMENT_LEFT,430,19,OR)
	draw_string(police,Vector2(size.x-46,30),"N ↑",HORIZONTAL_ALIGNMENT_LEFT,41,15,MENTHE)
	var noms:Array=["Maison du nord","Mur mobile","Galerie   −1 m","Échelle   +41 m"] if galerie else ["Escalier sud","Fenêtre   +11 m"]
	var debut:=19 if galerie else 23
	for j in noms.size():
		var a:Array=plan.stations[debut+j]
		var q:=localiser(Vector2(a[1],a[2]))
		var sens:float=[1.,-1.,-1.,1.][j] if galerie else (-1. if j else 1.)
		var t:=q+Vector2(sens*(58. if galerie else 65.),(-31. if j==1 else 18.) if galerie else (0. if j else 36.))
		if not galerie and j==1:
			t=q+Vector2(-55.,-118.)
			sens=1.
		draw_line(q,t,Color("d9b677"),1.25,true)
		draw_circle(q,4.8,MENTHE if accent==debut+j else OR,true,-1.,true)
		draw_circle(t,13.,MENTHE if accent==debut+j else OR,true,-1.,true)
		draw_string(police,t+Vector2(-14.,5.),str(debut+j+1),HORIZONTAL_ALIGNMENT_CENTER,28,13,ENCRE)
		var decalage:=Vector2(19.,5.) if sens>0. else Vector2(-177.,5.)
		draw_string(police,t+decalage,noms[j],HORIZONTAL_ALIGNMENT_LEFT if sens>0. else HORIZONTAL_ALIGNMENT_RIGHT,158,14,Color("e7efe4"))
	var bas:=Vector2(23.,size.y-24.)
	var m:=5 if galerie else 2
	draw_line(bas,bas+Vector2.RIGHT*m/pas,OR,2.)
	draw_string(police,bas-Vector2(0,8),"%d m"%m,HORIZONTAL_ALIGNMENT_LEFT,85,13,OR)
	_visiteur()

func _plan_chambre(voie:Array) -> void:
	var a:=localiser(Vector2(1167.,7921.))
	var b:=localiser(Vector2(1167.,7909.))
	draw_line(a,b,Color("d9b677"),2.16/pas)
	for i in 40:
		var q:=a.lerp(b,(i+.5)/40.)
		draw_line(q-Vector2.RIGHT/pas,q+Vector2.RIGHT/pas,ENCRE,1.,true)
	var table:=localiser(Vector2(1172.5,7906.6))
	draw_circle(table,.88/pas,Color("b68247"),true,-1.,true)
	for s in [Vector2(1169.46,7903.44),Vector2(1172.54,7903.61),Vector2(1172.45,7907.84),Vector2(1173.78,7906.51)]:
		draw_rect(Rect2(localiser(s)-Vector2.ONE*.27/pas,Vector2.ONE*.54/pas),OR)
	var q:=localiser(point(voie[-1]))
	var but:=localiser(Vector2(1182.,7866.))
	draw_line(q,q.lerp(but,.089),MENTHE,2.,true)
	draw_circle(q,4.2,MENTHE,true,-1.,true)
	if mini: return
	draw_string(police,Vector2(21,30),"Taran    ·    Chambre haute",HORIZONTAL_ALIGNMENT_LEFT,430,19,OR)
	draw_string(police,Vector2(size.x-46,30),"N ↑",HORIZONTAL_ALIGNMENT_LEFT,41,15,MENTHE)
	draw_string(police,q+Vector2(26.,-32.),"Vers le tapis",HORIZONTAL_ALIGNMENT_LEFT,136,14,MENTHE)
	draw_string(police,table+Vector2(23.,5.),"Table",HORIZONTAL_ALIGNMENT_LEFT,80,14,OR)
	draw_string(police,b+Vector2(36.,43.),"Palier    +9,40 m",HORIZONTAL_ALIGNMENT_LEFT,211,15,OR)
	draw_string(police,a+Vector2(36.,4.),"Rue    +3 m",HORIZONTAL_ALIGNMENT_LEFT,183,15,OR)

func fond_local(site:String,rang:int,masque:bool) -> void:
	if not relief_local.afficher(plan,site,rang,centre,size,pas,masque):
		draw_rect(Rect2(Vector2.ZERO,size),ENCRE)

func tracer_ouvrages(site:String,zone:Rect2,sous:bool) -> void:
	if not ouvrages: ouvrages=Ouvrages.new(site)
	ouvrages.dessiner(self,zone,sous)

func _draw() -> void:
	if plan.is_empty(): return
	var site:=Atlas.depuis_plan(plan)
	if not site.is_empty() and relief_local:
		fond_local(site,Atlas.SITES[site].RANG,sous_roche())
		Atlas.SITES[site].CARTE.dessiner(self)
		return
	if plan.get("format","")=="aincrad.karluin/1":
		preload("res://interface/carte_karluin.gd").dessiner(self)
		return
	draw_rect(Rect2(Vector2.ZERO,size),ENCRE)
	if plan.get("format","")=="aincrad.cristal/1":
		preload("res://interface/carte_cristal.gd").dessiner(self)
		return
	if plan.get("format","")=="aincrad.rovia/1":
		preload("res://interface/carte_rovia.gd").dessiner(self)
		return
	if plan.get("format","")=="aincrad.interieur/1":
		preload("res://interface/carte_interieurs_001.gd").dessiner(self)
		return
	if plan.get("format","")=="aincrad.zumfut/1":
		preload("res://interface/carte_zumfut.gd").dessiner(self)
		return
	if not interieur.is_empty():
		_interieur()
		return
	var pistes:Dictionary=plan.get("pistes",{})
	if plan.has("contour"):
		var limites:=PackedVector2Array()
		for q:Array in plan.contour: limites.append(localiser(point(q)))
		if paysage:
			# Un même sommet d'écran pour deux bords contigus. La copie
			# du pixel voisin assure le filtrage bilinéaire à la jonction.
			for i in paysage.size():
				var t:Array=plan.fonds[i]
				var a:=Vector2(t[1],t[2])
				var d:=Vector2(t[3],t[4])
				var cible:=Rect2(localiser(a),localiser(a+d)-localiser(a))
				if cible.intersects(Rect2(Vector2.ZERO,size)):
					draw_texture_rect_region(paysage[i],cible,Rect2(Vector2(t[5],t[6]),d),Color.WHITE,false,false)
		else:
			draw_colored_polygon(limites,Color("15363b"))
		limites.append(limites[0])
		draw_polyline(limites,Color("62928f"),1.7,true)
	var fond:=Color("48717450") if not pistes.is_empty() else Color("183944")
	var pas_grille:=50. if paysage and pas>1.6 else (25. if pas>.48 else 10.)
	for i in 2:
		var u:=Vector2.RIGHT if i==0 else Vector2.DOWN
		var v:=Vector2.DOWN if i==0 else Vector2.RIGHT
		var t:=fposmod(size[i]*.5-centre[i]/pas,pas_grille/pas)
		while t<size[i]:
			draw_line(u*t,u*t+v*size[1-i],fond,1.)
			t+=pas_grille/pas
	if plan.has("faille") and trace:
		_ligne(plan.faille.lit,maxf(2.4,1.8/pas),Color("7eccc8"))
	for marge in [3.2,0.]:
		var bord:bool=marge>0.
		var teinte:=Color("365763") if bord else SOL
		for chemin:Array in plan.annexes:
			_ligne(chemin,maxf(3.2,plan.secondaire/pas)+marge,teinte)
		if plan.has("marome") and pas<1.6:
			for rue:Array in plan.marome.rues: _ligne(rue,maxf(3.2,2.1/pas)+marge,teinte)
		for cle:String in pistes:
			if cle=="eau": continue
			_ligne(pistes[cle],maxf(3.2,plan.largeurs[cle]/pas)+marge,teinte)
		_ligne(plan.axe,maxf(4.,plan.largeur/pas)+marge,teinte)
		if paysage and pas>1.6: continue
		for salle:Array in plan.pieces:
			var q:=localiser(point(salle))
			var s:Vector2=Vector2(salle[2],salle[3])/pas+Vector2.ONE*marge
			if not Rect2(Vector2.ZERO,size).grow(s.length()*.5).has_point(q): continue
			var c:=teinte if bord or salle[4] not in ["repos","nef","nef_rectangulaire","up"] else Color("c4d9b2")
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
		if plan.has("lampes_bois") and centre.distance_to(Vector2(2140.,8060.))<1080.:
			var rosace:=localiser(Vector2(2140.,8060.))
			for j in 22:
				var u:=Vector2.DOWN.rotated(j*TAU/22.)
				draw_line(rosace+u*2./pas,rosace+u*13./pas,Color("eed09d" if j%2==0 else "bc8546"),1.3/pas,true)
			for z in [8045.,8075.]:
				var cote:=Vector2(4.5,4.5)/pas
				draw_rect(Rect2(localiser(Vector2(2142.75,z))-cote*.5,cote),Color("665532"))
			for t:Array in plan.lampes_bois:
				draw_circle(localiser(Vector2(t[0],t[2])),maxf(1.7,1.56/pas),OR)
			_ligne([[2245.,8120.],[2251.,8128.]],maxf(1.,4.7/pas),Color("c5ab81"))
		var emprises:Array=plan.batiments
		if plan.has("marome") and centre.distance_to(point(plan.marome.centre))<384.:
			emprises=plan.marome.batiments
			for sentier:Array in plan.marome.acces: _ligne(sentier,maxf(1.,1.16/pas),Color("b19c71"))
			var puits:=localiser(Vector2(2127.5,2127.65))
			draw_circle(puits,2.77/pas,Color("d8b576"))
			draw_circle(puits,1.93/pas,Color("37858b"))
			draw_circle(puits,.81/pas,Color("b2ebce"))
			for rue:Array in plan.marome.rues: _ligne(rue,maxf(1.,2.1/pas),Color("e3cb99"))
		if plan.has("taran") and centre.distance_to(Vector2(1160.,7880.))<420.:
			emprises=[]
			for t:Array in plan.taran.batiments: emprises.append(t.slice(1))
			var c:=localiser(Vector2(1160.,7880.))
			for j in 2:
				var di:=j*PI*.5+.065
				draw_arc(c,90./pas,di-PI*.5,di+(1 if j==0 else 3)*PI*.5-.129-PI*.5,124,Color("c89b73"),9./pas,true)
			for rue:Array in plan.taran.voies: _ligne(rue[0],maxf(1.,rue[1]/pas),Color("e3cb99"))
			for t:Dictionary in plan.taran.portes: _ligne([t.trajet[-2],t.approche,t.seuil],maxf(1.,1./pas),Color("b19c71"))
			draw_circle(localiser(Vector2(1132.,7856.)),3.2/pas,Color("54b4b1"))
			draw_circle(localiser(Vector2(1194.,7880.)),24./pas,Color("ddae74"),false,1.9,true)
			draw_rect(Rect2(localiser(Vector2(1179.25,7863.75)),Vector2(5.5,4.5)/pas),Color("d95242"))
			for q:Array in plan.taran.lanternes: draw_circle(localiser(point(q)),1.54,OR)
			_ligne([[1167,7921],[1167,7909]],2./pas,Color("b9865c"))
		for b:Array in emprises:
			var q:=localiser(point(b))
			if not Rect2(Vector2.ZERO,size).grow(53.).has_point(q): continue
			draw_set_transform(q,b[4])
			var boite:=Vector2(b[2],b[3])/pas
			draw_rect(Rect2(-boite*.5,boite),Color("835544"))
			draw_rect(Rect2(-boite*.5,boite),Color("eac496"),false,1.,true)
		draw_set_transform(Vector2.ZERO)
	if plan.has("spirale"):
		var s:Dictionary=plan.spirale
		var pivot:=localiser(point(s.centre))
		var r:float=s.rayon/pas
		var marge:float=s.largeur*.5/pas
		draw_circle(pivot,r+marge,Color("d4c095"))
		draw_circle(pivot,maxf(.7,r-marge),ENCRE)
		for j in 28:
			var u:=Vector2.from_angle(j*TAU/28.)
			draw_line(pivot+u*(r-marge),pivot+u*(r+marge),Color("765535"),.7,true)
		if plan.get("cle","")=="granit20":
			for i in 7:
				for x in [-10.72,10.72]:
					draw_circle(localiser(Vector2(x,1.644+i*6.616)),maxf(1.7,1.13/pas),Color("4e8eb9"))
			_ligne([[0.,45.],[0.,78.]],maxf(1.2,2.4/pas),Color("82ccc7"))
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
	if trace and not (en_haut and pas<1.6):
		if plan.has("belvedere"):
			_ligne(plan.belvedere,3.4,ENCRE)
			_ligne(plan.belvedere,1.56,MENTHE)
		_ligne(plan.axe,3.8,Color("524729"))
		_ligne(plan.axe,2.,OR)
		for cle:String in pistes:
			if cle=="eau": continue
			_ligne(pistes[cle],3.7,Color("524729"))
			_ligne(pistes[cle],2.,OR)
	if plan.has("montee") and pas<2.8:
		_ligne(plan.montee,3.8,Color("28443b"))
		_ligne(plan.montee,1.9,Color("91e2c5"))
	if plan.has("abords") and pas<1.6:
		for b:Array in plan.abords.barrieres:
			var q:=localiser(point(b))
			var v:Vector2=Vector2.from_angle(b[2]+PI*.5)*b[3]*.5/pas
			draw_line(q-v,q+v,ENCRE,4.,true)
			draw_line(q-v,q+v,OR,1.9,true)
	var crete:=en_haut and pas<1.6
	if crete: _ponts()
	for i in plan.stations.size():
		if not mini and not selection.is_empty() and not i in selection: continue
		if crete and (mini or accent<0): break
		if crete and i!=accent: continue
		var t:Array=plan.stations[i]
		var q:=localiser(Vector2(t[1],t[2]))
		if mini and plan.has("batiments") and pas>1.6 and i>1 and i<9 and i!=4: continue
		if pas>1.6 and i>30 and i<35 and i!=accent: continue
		if pas>1.6 and i>=56 and i!=59 and i!=accent: continue
		var r:=8. if mini else (15. if i==accent else 11.)
		if not Rect2(Vector2.ZERO,size).grow(-r).has_point(q): continue
		if not mini:
			var cible:=q
			if paysage and pas>1.6:
				if i>1 and i<9: cible=localiser(Vector2.ZERO)+DECALAGES[i-2]
				if i==9: cible=q+Vector2(-19.,35.)
				if i==10: cible=q+Vector2(12.,38.)
				if i==11: cible=q+Vector2(-14.,-31.)
				if i==13: cible=q+Vector2(12.,35.)
				if i==14: cible=q+Vector2(0.,-37.)
				if i==16: cible=q+Vector2(-28.,-27.)
				if i==17: cible=q+Vector2(36.,19.)
				if i==25: cible=q+Vector2(28.,-28.)
				if i==26: cible=q+Vector2(28.,27.)
				if i==27: cible=q+Vector2(-13.,-29.)
				if i==28: cible=q+Vector2(-35.,17.)
				if i==35: cible=q+Vector2(-20.,-22.)
				if i==36: cible=q+Vector2(7.,-34.)
				if i==37: cible=q+Vector2(-14.,-31.)
				if i==38: cible=q+Vector2(21.,-27.)
				if i==41: cible=q+Vector2(5.,-31.)
				if i==44: cible=q+Vector2(7.,-34.)
				if i==45: cible=q+Vector2(-36.,-11.)
				if i==46: cible=q+Vector2(39.,7.)
				if i==47: cible=q+Vector2(-23.,31.)
				if i==48: cible=q+Vector2(36.,-27.)
				if i==49: cible=q+Vector2(-26.,-19.)
				if i==50: cible=q+Vector2(24.,12.)
				if i==53: cible=q+Vector2(-30.,-13.)
				if i==54: cible=q+Vector2(33.,2.)
			if pas<1.6 and i==57: cible=q+Vector2(-12.,-21.)
			if pas<1.6 and i==61: cible=q+Vector2(-15.,-4.)
			if pas<1.6 and i==32: cible=q+Vector2(-27.,7.)
			if pas<1.6 and i==31: cible=q+Vector2(19.,-23.)
			if ici.is_finite() and cible.distance_to(localiser(ici))<31.:
				cible+=Vector2(34. if cible.x<size.x*.5 else -34.,0.)
			if cible!=q:
				draw_line(q,cible,Color("c5e0d1"),1.25,true)
				draw_circle(q,2.4,Color("c5e0d1"),true,-1.,true)
				q=cible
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
		var urbus:=localiser(Vector2.ZERO)
		draw_string(police,urbus+Vector2(-54,-79),"Urbus",HORIZONTAL_ALIGNMENT_CENTER,100,16,OR)
		if plan.has("taran"):
			draw_string(police,localiser(Vector2(1160.,7880.))+Vector2(-104,-7),"Taran",HORIZONTAL_ALIGNMENT_CENTER,69,15,OR)
		if plan.has("marome"):
			var marome:=localiser(point(plan.marome.centre))
			draw_string(police,marome+Vector2(-57,-29),"Marome",HORIZONTAL_ALIGNMENT_CENTER,100,15,OR)
		var falaise:=localiser(point(plan.axe[0]))
		draw_string(police,falaise-Vector2(80,33),"Falaise  ·  +32 m",HORIZONTAL_ALIGNMENT_CENTER,160,14,OR)
		if plan.has("contour"):
			draw_line(Vector2(size.x-191,size.y-28),Vector2(size.x-158,size.y-28),Color("62928f"),2.,true)
			draw_string(police,Vector2(size.x-150,size.y-23),"Limite de la zone",HORIZONTAL_ALIGNMENT_LEFT,148,14,Color("a7d2ca"))
	var bas:=Vector2(23,size.y-28.)
	var longueur:=200. if plan.has("batiments") and pas>1.6 else 50.
	draw_line(bas,bas+Vector2.RIGHT*longueur/pas,OR,2.)
	draw_string(police,bas-Vector2(0,8),"%d m"%int(longueur),HORIZONTAL_ALIGNMENT_LEFT,85,13,OR)
	_visiteur()

func _visiteur() -> void:
	if ici.is_finite() and Rect2(Vector2.ZERO,size).has_point(localiser(ici)):
		draw_set_transform(localiser(ici),-cap)
		draw_circle(Vector2.ZERO,13.,Color(ENCRE,.78),true,-1.,true)
		draw_circle(Vector2.ZERO,14.,MENTHE,false,1.4,true)
		draw_colored_polygon([Vector2(0,-14),Vector2(9,8),Vector2(0,4),Vector2(-9,8)],MENTHE)
		draw_set_transform(Vector2.ZERO)
