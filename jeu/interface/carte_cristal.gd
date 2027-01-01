extends RefCounted
## Coupe horizontale de la tour et repère vertical adossé au même axe 3D.
const CUIVRE=Color("f4c078")
const CRISTAL=Color("83e1fd")
const CALCAIRE=Color("bfd8de")
const OMBRE=Color("112637")
const NUIT=Color("081a29")
const NEF=Color("274156")
const TEXTES=[
	"Le portail monumental donne dans la nef. La première volée commence à droite des trois anneaux.",
	"La porte du rempart est au-dessus de la première volée. La longue passerelle traverse la nef.",
	"Le pont passe devant les piliers. La volée suivante épouse le mur de la tour.",
	"À la fin de la rampe, traverse le couloir gravé. La grande volée monte sous la salle ronde.",
	"Les dernières dalles du couloir débouchent au milieu du disque noir. Le colimaçon part trois mètres plus loin.",
	"Le petit palier au sommet du colimaçon est au-dessus de la chambre de cristal."
]

static func presenter(m:Control) -> void:
	var c:Control=m.carte
	var p:Dictionary=c.plan
	c.altitude=m.position_carte.y-p.centre[1]
	c.suivre(Vector2(m.position_carte.x,m.position_carte.z),m.angle_carte,2)
	m._label(m.panneau,"Tour du cristal noir",645,139,391,31,21,m.MENTHE,m.gras)
	m._label(m.panneau,"%.0f m de marche   ·   %d marches"%[p.longueur,p.marches],645,174,391,28,15,m.CLAIR)
	m.legende=m._label(m.panneau,"",645,449,391,78,15,m.CLAIR)
	m.legende.autowrap_mode=TextServer.AUTOWRAP_WORD_SMART
	var choix:=[]
	for i in p.stations.size():
		var a:Array=p.stations[i]
		var b:Button=m._bouton(m.panneau,("  %d    %s     ·     +%.1f m"%[i+1,a[0],a[3]]).replace(".",","),
				Rect2(644,209+i*39,395,36),func(): selection(m,i,choix),false,true)
		b.name="CoupeCristal%d"%i
		b.alignment=HORIZONTAL_ALIGNMENT_LEFT
		b.add_theme_font_size_override("font_size",15)
		b.toggle_mode=true
		choix.append(b)
	m._bouton(m.panneau,"Ma position",Rect2(359,28,140,42),func(): selection(m,-1,choix),false,true)
	m._label(m.panneau,"Voyager vers un accès extérieur",645,524,391,34,16,m.OR,m.gras)
	for j in 2:
		var id:int=618 if j==0 else 620
		var b:Button=m._bouton(m.panneau,"  Grande porte basse" if j==0 else "  Petite porte du chemin de ronde",
				Rect2(644,562+j*47,395,41),func():m.point.emit(id),false,true)
		b.alignment=HORIZONTAL_ALIGNMENT_LEFT
		m.reperes[id]=b
	selection(m,-1,choix)

static func selection(m:Control,id:int,choix:Array) -> void:
	var c:Control=m.carte
	c.accent=id
	for j in choix.size(): choix[j].set_pressed_no_signal(j==id)
	m.legende.text=TEXTES[id] if id>=0 else "La coupe suit tes pas. Choisis une hauteur pour voir les autres volées. Le point vert indique ta position."
	c.queue_redraw()

static func xy(c:Control,t:Array) -> Vector2:
	return c.localiser(Vector2(t[0],t[2]))

static func dessiner(c:Control) -> void:
	var d:Dictionary=c.plan
	var h:float=c.altitude if c.accent<0 else d.stations[c.accent][3]
	var centre:Vector2=c.localiser(Vector2.ZERO)
	var r:float=15.0/c.pas
	c.draw_circle(centre,r+4.,CALCAIRE,true,-1.,true)
	c.draw_circle(centre,r,NEF if h<.8 or (h>=76.1 and h<79.) else NUIT,true,-1.,true)
	for k in 24:
		var a:=Vector2.from_angle(k*PI/12.)
		c.draw_line(centre+a*(r-5.),centre+a*r,NUIT,2.,true)
	if h<38.4:
		for i in 4:
			c.draw_circle(centre+Vector2.from_angle(PI*(i*.5+.25))*7.112/c.pas,.784/c.pas,CALCAIRE)
	if h>73.9:
		for rr in [3.98,9.95,10.43,13.84]:
			c.draw_circle(centre,rr/c.pas,Color(CRISTAL,.39),false,1.3,true)
		c.draw_rect(Rect2(c.localiser(Vector2(-2.131,3.)),Vector2(4.262,5.786)/c.pas),NUIT)
		c.draw_circle(c.localiser(Vector2(0.,-3.18)),1.78/c.pas,CRISTAL)
	var troncons:Array=d.troncons.duplicate()
	troncons.append(["ronde",3.12,d.seconde])
	# Le gris distingue les volées voisines. Un seul tour de la spirale
	# reste au premier plan, même si les deux axes ont le même X et Z.
	for passe in 3:
		for t:Array in troncons:
			var chemin:Array=t[2]
			for i in range(1,chemin.size()):
				var a:Array=chemin[i-1]
				var b:Array=chemin[i]
				var dy:float=maxf(.0,maxf(a[1]-h,h-b[1]))
				var lointain:=dy>6.36
				if dy>13.83 or (lointain and passe>0) or (not lointain and passe==0): continue
				var x:=xy(c,a)
				var y:=xy(c,b)
				var lum:=1.-smoothstep(.0,7.,dy)
				if passe==2:
					if c.trace:
						var col:=CUIVRE if a[1]<72. else CRISTAL
						c.draw_line(x,y,Color(col,.18+.82*lum),2.6 if c.mini else 3.1,true)
					continue
				var w:float=t[1]/c.pas
				var ton:=Color("1a3040") if lointain else Color("385265").lerp(Color("61818d"),lum)
				c.draw_line(x,y,ton,w,true)
				c.draw_circle(x,w*.49,ton)
				c.draw_circle(y,w*.49,ton)
	for i in d.stations.size():
		var t:Array=d.stations[i]
		if absf(t[3]-h)>6.7 and c.accent!=i: continue
		var q:Vector2=c.localiser(Vector2(t[1],t[2]))
		c.draw_circle(q,6. if c.mini else 14.,CUIVRE,true,-1.,true)
		if not c.mini: c.draw_string(c.police,q+Vector2(-13.,5.),str(i+1),HORIZONTAL_ALIGNMENT_CENTER,26,15,NUIT)
	if not c.mini:
		var x:=35.
		var top:=49.
		var bas:float=c.size.y-50.
		c.draw_line(Vector2(x,top),Vector2(x,bas),CALCAIRE,1.8,true)
		for t:Array in d.stations:
			var y:=lerpf(bas,top,t[3]/91.44)
			c.draw_line(Vector2(x-8.,y),Vector2(x+8.,y),CUIVRE,1.8,true)
		for e in [[h,CUIVRE],[c.altitude,c.MENTHE]]:
			c.draw_circle(Vector2(x,lerpf(bas,top,clampf(e[0]/91.44,.0,1.))),6.,e[1])
		c.draw_string(c.police,Vector2(12.,24.),"91,4 m",HORIZONTAL_ALIGNMENT_LEFT,80,13,CALCAIRE)
		c.draw_string(c.police,Vector2(19.,bas+28.),"0 m",HORIZONTAL_ALIGNMENT_LEFT,80,13,CALCAIRE)
		c.draw_string(c.police,Vector2(488.,24.),("+%.1f m"%h).replace(".",","),HORIZONTAL_ALIGNMENT_RIGHT,78,15,CUIVRE)
		c.draw_string(c.police,Vector2(0.,24.),"N",HORIZONTAL_ALIGNMENT_CENTER,c.size.x,14,CALCAIRE)
	if c.accent<0 or absf(h-c.altitude)<3.15: c._visiteur()
