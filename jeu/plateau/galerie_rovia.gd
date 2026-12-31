extends RefCounted
## La surface et la galerie peuvent toutes deux porter une barque à y = 1.
## Seuls les deux tronçons communs autorisent un changement de couche.
var seuils:Array=[]
var dedans:=false
var au_sol:=false
var en_vol:=false
var recharger:=true
var couche:=0.
var soleil_dehors:=0.
var veille:=0.

func placer(interieur:bool) -> void:
	recharger=true
	au_sol=interieur
	dedans=interieur
	en_vol=false

func trancher(oeil:Vector3,pied:Vector3,vol:bool,ancienne_vue:Vector3) -> bool:
	var origine:=dedans
	if en_vol and not vol:
		# G se pose au droit de la caméra. F retrouve le marcheur.
		if Vector2(pied.x-ancienne_vue.x,pied.z-ancienne_vue.z).length()<=2.4:
			au_sol=dedans
		dedans=au_sol
	if not en_vol and vol: dedans=au_sol
	en_vol=vol
	var q:=oeil if vol else pied
	var profondeur_locale:=1. if dedans else .0
	for a:Array in seuils:
		var v:=Vector2(a[2],a[3])
		var plan:=Vector2(q.x-a[0],q.z-a[1])
		var axe:=plan.dot(v)
		var ecart:=absf(plan.cross(v))
		if ecart>10. or q.y>7.93 or axe< -91. or axe>131.: continue
		# L'écart transversal exclut les voies à l'air libre. On ne
		# traverse jamais le plafond en passant sur la crête.
		if ecart<4.2 and q.y<6.86 and absf(axe)<41.:
			if axe>1.: dedans=true
			elif axe< -1.: dedans=false
		var fin:=1.-smoothstep(3.77,8.6,ecart)
		profondeur_locale=smoothstep(-71.,-6.,axe)*fin
		if dedans: profondeur_locale=1.
	if not vol: au_sol=dedans
	couche=profondeur_locale
	var decalage:=recharger or origine!=dedans
	recharger=false
	return decalage

func lumiere(r:RefCounted) -> void:
	var env:Environment=r.climat
	if couche<.0001 and veille<.0001: return
	var jour:Environment=r.parent.monde.ambiance.environnement
	var p:=couche
	env.fog_light_color=env.fog_light_color.lerp(Color("2e7489"),p)
	env.fog_depth_curve=lerpf(env.fog_depth_curve,1.58,p)
	env.fog_depth_end=lerpf(env.fog_depth_end,minf(env.fog_depth_end,147.),p)
	env.fog_light_energy=lerpf(jour.fog_light_energy*.893,.53,p)
	env.fog_sky_affect=p
	env.ambient_light_color=jour.ambient_light_color.lerp(Color("c5e1fc"),.234).lerp(Color("71c5d4"),p)
	env.ambient_light_energy=jour.ambient_light_energy*lerpf(.947,.391,p)
	env.ambient_light_sky_contribution=jour.ambient_light_sky_contribution*(1.-p)
	r.soleil.light_energy=soleil_dehors*(1.-.971*p)
	r.veine.set_shader_parameter("profondeur",p)
	r.eau.set_shader_parameter("profondeur",p)
	veille=p

func utile(cle:String) -> bool:
	if cle.begins_with("pertuis_"): return true
	return dedans==cle.begins_with("sous_greve_")

func initialiser(soleil:DirectionalLight3D) -> void:
	soleil_dehors=soleil.light_energy
	veille=1.
