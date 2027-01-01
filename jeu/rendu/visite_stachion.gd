extends "res://rendu/visite_plateaux.gd"

const ST=preload("res://plateau/stachion.gd")

func verifier(c:Node) -> void:
	await _banc(c,6,"Stachion","talpha",ST,"006.stachion")

func _cadres(id:int,r:RefCounted) -> void:
	if id==ST.SEUIL:
		var point:=Vector3(3132.69283,7.,-3495.70675)
		joueur.placer(point,0.,.0,true)
		r.suivre(point,point,true)
		_regard(ST.PORTE-point,.1138)
		await _attendre(26)
		_ok(joueur.is_on_floor() and joueur.position.distance_to(point)<.19,"contrechamp")
		await controle._photo("pavillon")
		jeu._repere(id)
		await _attendre(18)

func _vol_vertical(id:int,attendu:Vector3) -> void:
	if id in passages.plan.sous_roche:
		_ok(passages.plan.sous_voute,"plan_galerie")
		await _poser_vol(attendu,2.1,"vol_sous_voute")
		return
	if id==711:
		# La verticale du salon traverse quatre étages et vient au belvédère.
		var terrasse:Vector3=passages.appui(joueur.position+Vector3.UP*18.)
		print(ident," · toit de l’auberge ",terrasse)
		_ok(terrasse.is_finite() and absf(terrasse.y-attendu.y-16.48)<.15,"belvedere")
		await _poser_vol(attendu,2.4,"sous_balcons")
		await _poser_vol(terrasse,18.,"vol_terrasse")
		jeu._repere(id)
		await _attendre(18)
		return
	if id in [715,732]:
		# La galerie de la porte et l'affût ont une vraie couverture.
		var haut:Vector3=passages.appui(joueur.position+Vector3.UP*18.)
		print(ident," · toit sur axe ",haut," depuis ",joueur.position)
		_ok(haut.is_finite() and haut.y>attendu.y+2.6 and haut.y<attendu.y+18.,"toiture")
		await _poser_vol(attendu,2.4,"sous_abri")
		if haut.is_finite(): await _poser_vol(haut,18.,"sur_abri")
		jeu._repere(id)
		await _attendre(18)
		return
	if id!=ST.SEUIL:
		await super._vol_vertical(id,attendu)
		return
	# Depuis le ciel, le lanternon intercepte le rayon. Vérifier le toit
	# indépendamment de la pose sous l'auvent et du vol en plein air.
	var dessus:Vector3=passages.appui(joueur.position+Vector3.UP*18.)
	print(ident," · couverture ",dessus)
	_ok(dessus.is_finite() and dessus.y>attendu.y+3. and dessus.y<attendu.y+10.,"couverture")
	await _poser_vol(attendu,2.4,"sous_auvent")
	var point:=Vector3(3132.69283,7.,-3495.70675)
	joueur.placer(point,0.,.0,true)
	passages.talpha.suivre(point,point,true)
	await _attendre(16)
	await _poser_vol(point,18.,"vol_pose")
	jeu._repere(id)
	await _attendre(16)

func _altitude_sonde(nom:String) -> float:
	if nom.begins_with("gos_"): return -34.85
	if nom in ["fours","grenier","kiosque","teinturerie","etals"]: return 16.2
	if nom=="auberge": return 16.
	if nom=="cascade": return 9.
	if nom=="residence": return 25.
	if nom in ["logis","balcons","restaurant"]: return 3.2
	if nom=="tisserands": return 12.4
	return 26. if nom.begins_with("rue_") else 125.

func _repere_initial(nom:String) -> int:
	return ST.SEUIL if nom in ["lisiere","0"] else -1

func _terminus(nom:String) -> int:
	return ST.PARVIS if nom=="6" else -1

func _trajets() -> Dictionary:
	var d:Dictionary=passages.plan
	var chemins:Dictionary={"lisiere":d.axe.duplicate(true)}
	chemins.lisiere[0]=[d.poses[0][0],d.poses[0][2]]
	chemins["residence"]=[[2200.,-2661.],[2200.,-2697.92],[2175.,-2697.92],[2175.,-2696.75],[2169.,-2696.75],[2169.,-2700.1]]
	chemins["auberge"]=[[2436.,-2438.],[2432.,-2438.],[2425.,-2438.],[2409.3,-2438.],
		[2409.3,-2435.6],[2410.6,-2435.6],[2421.8,-2435.6],[2424.8,-2435.6],
		[2429.6,-2435.6],[2429.6,-2433.64],[2429.6,-2432.08]]
	chemins["cascade"]=[[582.61,-4341.93],[570.29,-4341.75],[540.01,-4348.36],
		[539.43,-4345.72],[540.01,-4348.36],[506.79,-4355.60]]
	chemins["gos_sud"]=[[31.912,3243.029],[28.936,3255.587],[28.501,3257.420]]
	chemins["gos_nord"]=[[39.58,3217.418],[43.994,3205.29],[44.638,3203.519]]
	chemins["gos_meule"]=[[60.203,3189.074],[68.597,3175.446]]
	chemins["gos_loge"]=[[55.379,3181.383],[59.329,3174.970],[59.871,3174.089],[61.899,3175.338],[61.242,3176.554]]
	chemins["gos_four"]=[[36.171,3280.152],[36.509,3294.668]]
	chemins["gos_serre"]=[[13.295,3059.596],[11.505,3045.544]]
	chemins["teinturerie"]=[[-1438.358,-2653.331],[-1429.762,-2646.709]]
	chemins["fours"]=[[-1487.751,-2666.097],[-1496.089,-2664.923]]
	chemins["kiosque"]=[[-1403.372,-2602.925],[-1397.708,-2596.216]]
	chemins["grenier"]=[[-1545.315,-2622.764],[-1549.416,-2631.226],[-1549.657,-2631.722],[-1542.318,-2635.279]]
	chemins["etals"]=[[2225.,-2420.],[2442.,-2420.],[2442.,-2438.],[2432.50,-2438.]]
	chemins["restaurant"]=[[683.353,-2734.991],[678.604,-2734.929],[670.89,-2734.828],
		[670.867,-2736.559],[679.539,-2736.672],[679.501,-2739.565],[674.667,-2739.502],[674.628,-2742.481]]
	chemins["logis"]=[[719.981,-2776.843],[720.893,-2762.593],[721.001,-2760.896],
		[716.69,-2760.62],[716.834,-2758.375],[696.166,-2757.052]]
	var balcons:=[[791.65,-2879.58],[797.91,-2879.58],[797.91,-2887.55]]
	for i in 4:
		var est:=i%2==0
		var z:float=-2887.55 if est else -2884.83
		var sens:float=1. if est else -1.
		if i>0: balcons.append([805.-7.09*sens,z])
		for x in [-5.85,5.85,7.09]: balcons.append([805.+x*sens,z])
	balcons.append_array([[797.91,-2872.134],[792.987,-2872.134]])
	chemins["balcons"]=balcons
	chemins["tisserands"]=[[3390.,-1440.],[3388.,-1440.],[3381.,-1440.],[3378.,-1440.],
		[3378.,-1432.],[3378.,-1421.],[3378.,-1417.5],[3385.,-1417.5],[3394.,-1417.5],
		[3398.,-1417.5],[3398.,-1421.],[3398.,-1429.],[3398.,-1437.],[3390.,-1440.]]
	return chemins
