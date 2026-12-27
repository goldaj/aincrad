extends Control

var fonte: Font
var dico: Font
var info := {}
var courbe := PackedFloat32Array()
var technique := false
var boussole := false
var angle := 0.0
var actif := false
var afficher_visee := false
var texte := ""
var temps := 0.0
var nom := ""
var depuis := 0.0
var mode_libre := false
var distance := 0.0
var erreur := ""
const OR = Color("ffda8b")
const EAU = Color("8af3d4")
const ENCRE = Color("07212dee")

func _ready() -> void:
	mouse_filter = Control.MOUSE_FILTER_IGNORE

func avis(msg: String, duree := 4.5) -> void:
	texte = msg
	temps = duree

func lieu(titre: String) -> void:
	nom = titre
	depuis = 3.9

func _centre(s: String, f: Font, h: float, n: int, c: Color) -> void:
	var x := size.x*.5 - f.get_string_size(s,HORIZONTAL_ALIGNMENT_CENTER,-1,n).x*.5
	draw_string(f,Vector2(x+1,h+2),s,HORIZONTAL_ALIGNMENT_LEFT,-1,n,Color(.012,.039,.037,.71*c.a))
	draw_string(f,Vector2(x,h),s,HORIZONTAL_ALIGNMENT_LEFT,-1,n,c)

func _draw() -> void:
	if actif:
		if boussole:
			var x := size.x*.5
			draw_rect(Rect2(x-162,13,324,41),Color(ENCRE,.66))
			for j in range(24):
				var t := wrapf(angle+TAU*j/24,-PI,PI)
				if abs(t)>1.05: continue
				var xx := x+t*144.
				if j%3==0:
					var v: String = ["N","NE","E","SE","S","SO","O","NO"][int(j/3.0)]
					draw_string(fonte,Vector2(xx-12,40),v,HORIZONTAL_ALIGNMENT_CENTER,24,16,OR if j==0 else Color.WHITE)
				else:
					draw_line(Vector2(xx,30),Vector2(xx,36),Color.WHITE,1.2,true)
			draw_colored_polygon([Vector2(x-4,17),Vector2(x+4,17),Vector2(x,24)],OR)
		if afficher_visee:
			draw_circle(size*.5,2.9,Color(.07,.1,.1,.49),true,-1.,true)
			draw_circle(size*.5,1.6,Color(1,1,.96,.78),true,-1.,true)
		if depuis > 0.0 and not nom.is_empty():
			var a := minf(1.0,depuis*1.72)
			var n := dico.get_string_size(nom,HORIZONTAL_ALIGNMENT_CENTER,-1,44).x
			var h := 122. if boussole else 96.
			_centre(nom,dico,h,44,Color(1,.992,.905,a))
			draw_line(Vector2(size.x*.5-n*.37,h+14),Vector2(size.x*.5+n*.37,h+14),Color(OR,a),1.,true)
		if temps>0.0:
			var a := minf(1.0,temps*2.15)
			var n := fonte.get_string_size(texte,HORIZONTAL_ALIGNMENT_CENTER,-1,17).x+46.
			draw_rect(Rect2((size.x-n)*.5,size.y-84,n,46),Color(ENCRE,.83*a))
			_centre(texte,fonte,size.y-55,17,Color(1,.995,.934,a))
		if distance > 284.0 and not mode_libre:
			_centre("Limite de marche    ·    %.0f m"%maxf(0.,300.-distance),fonte,size.y-112,17,OR)
	if actif and technique and not info.is_empty():
		_graphique()
	if not erreur.is_empty():
		_centre(erreur,fonte,size.y-25,17,Color("ffba9a"))

func _graphique() -> void:
	var o := Vector2(size.x-402,22)
	draw_rect(Rect2(o,Vector2(380,335)),ENCRE)
	draw_rect(Rect2(o,Vector2(4,335)),EAU)
	var x := o+Vector2(19,31)
	var titre := "%.1f i/s   ·   %.1f ms   ·   cible %.0f"%[info.fps,info.p50_ms,info.cible]
	draw_string(fonte,x,titre,HORIZONTAL_ALIGNMENT_LEFT,-1,20,EAU)
	var y := o.y+111
	var limite := maxf(34.,info.budget_ms*1.81)
	draw_rect(Rect2(x.x,o.y+48,341,63),Color(.22,.41,.42,.24))
	for i in range(maxi(0,courbe.size()-170),courbe.size()):
		var h := clampf(courbe[i]/limite*62.,.6,62.)
		var u := x.x+340-2*(courbe.size()-i)
		var en_retard: bool = courbe[i]>(info.budget_ms*1.15)
		draw_line(Vector2(u,y),Vector2(u,y-h),Color("ff9c6c") if en_retard else EAU,1.62)
	var budget: float = y-info.budget_ms/limite*62.
	draw_line(Vector2(x.x,budget),Vector2(x.x+341,budget),OR,1.3)
	var textes := [
		"P95 %.1f   P99 %.1f   Bas 1 %% %.1f i/s"%[info.p95_ms,info.p99_ms,info.bas_1_pct],
		"Rendu   CPU %.2f   GPU %.2f ms"%[info.rendu_cpu_ms,info.rendu_gpu_ms],
		"%d appels    %d primitives"%[info.appels,info.primitives],
		"Vidéo %.0f Mio   Textures %.0f Mio"%[info.vram_mio,info.textures_mio],
		"%d secteurs (+%d)   %.1f Mio   %.2f ms"%[info.secteurs.actifs,info.secteurs.attente,info.secteurs.tampons_octets/1048576.,info.secteurs.cout_us*.001],
		"%s   ·   %.1f m/s   ·   %.0f m"%[info.mode,info.vitesse,info.distance_m],
		"X %+.2f    Y %.2f    Z %+.2f"%info.position,
		"%s   ·   %d %%   ·   %d m"%[info.profil,info.echelle,info.horizon]]
	for i in textes.size():
		draw_string(fonte,x+Vector2(0,105+25*i),textes[i],HORIZONTAL_ALIGNMENT_LEFT,-1,16,Color("eff5e9") if i!=7 else OR)
