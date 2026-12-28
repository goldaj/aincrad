extends RefCounted
## Contrat commun aux menus, caméras, profils sauvegardés et secteurs 3D.
## La valeur « sans limite » dépasse le disque de 10 km et le volume de vol.
const SANS_LIMITE := 32768
const DERNIER_METRE := 12000
const SELON_PROFIL := 0
const JUSQU_AU_BOUT := -1
const MAXIMUM := 5
const INDEX_EXTERIEUR := 18500.

static func fin_visible(metres: float) -> float:
	# Dans Godot, zéro désactive la borne de fin de visibilité d’un groupe.
	return 0. if metres>=SANS_LIMITE else metres

static func portee_shader(metres: float) -> float:
	# Une borne ouverte dans les matières. Ne pas envoyer de valeur infinie
	# dans les interpolations ou les calculs des relais.
	return 1.0e15 if metres==SANS_LIMITE else metres

static func regard_des_secteurs(oeil: Vector3, centre: Vector2, portee: float) -> Vector3:
	if portee!=SANS_LIMITE: return oeil
	var horizontal:=Vector2(oeil.x,oeil.z)-centre
	if absf(oeil.y)<=INDEX_EXTERIEUR and horizontal.length_squared()<=INDEX_EXTERIEUR*INDEX_EXTERIEUR:
		return oeil
	# Seules les demandes de secteurs utilisent cette position. Le disque
	# reste entier dans 32 768 m et les seuils de détail finis ont tous été
	# dépassés. Séparer Y pour conserver le côté observé de la sous-face.
	var p:=centre+horizontal.limit_length(INDEX_EXTERIEUR)
	return Vector3(p.x,clampf(oeil.y,-INDEX_EXTERIEUR,INDEX_EXTERIEUR),p.y)

static func plan_lointain(oeil: Vector3, centre: Vector2, rayon: float) -> float:
	# La caméra libre peut dépasser le volume de vol usuel. La distance au
	# centre, le rayon et une réserve verticale englobent alors tout le disque.
	return maxf(SANS_LIMITE,oeil.distance_to(Vector3(centre.x,0.,centre.y))+rayon+2048.)

static func niveau(o: Dictionary) -> int:
	return clampi(o.qualite,0,4)

static func detail(o: Dictionary) -> float:
	var demande := int(o.get("detail", SELON_PROFIL))
	if demande == JUSQU_AU_BOUT:
		return float(o.horizon)
	return clampf(demande,0.,float(o.horizon))

static func etendre(nominale: float, o: Dictionary) -> float:
	return maxf(nominale,detail(o))

static func bilan(o: Dictionary) -> Dictionary:
	return {
		"visibilite_m":o.horizon,
		"sans_limite":o.horizon==SANS_LIMITE,
		"detail_demande_m":o.detail,
		"detail_effectif_m":roundi(detail(o)),
		"selon_profil":o.detail==SELON_PROFIL,
		"jusqu_horizon":o.detail==JUSQU_AU_BOUT
	}

# Les crans rapprochés gardent la finesse du réglage d’Horunka à pied.
# Au-delà de 1,8 km le curseur avance par 100 m pour couvrir le disque.
static func crans(plein: bool, casque := false) -> PackedInt32Array:
	var valeurs := PackedInt32Array()
	if plein: valeurs.append(SELON_PROFIL)
	if casque:
		if not plein: valeurs.append(120)
		valeurs.append_array(PackedInt32Array(range(50 if plein else 150,1801,50)))
		valeurs.append_array(PackedInt32Array(range(2000,DERNIER_METRE+1,250)))
	else:
		valeurs.append_array(PackedInt32Array(range(10 if plein else 120,1801,10)))
		valeurs.append_array(PackedInt32Array(range(1900,DERNIER_METRE+1,100)))
	valeurs.append(JUSQU_AU_BOUT if plein else SANS_LIMITE)
	return valeurs

static func cran_suivant(valeur: int, signe: int, plein: bool) -> int:
	# Le CV1 et le Quest peuvent commencer entre deux crans (450 et 420 m).
	var valeurs := crans(plein,true)
	var fin := valeurs.size()-1
	if valeur==valeurs[fin]: return valeurs[fin-1] if signe<0 else valeurs[fin]
	if signe>0:
		for i in fin:
			if valeurs[i]>valeur: return valeurs[i]
		return valeurs[fin]
	for i in range(fin-1,-1,-1):
		if valeurs[i]<valeur: return valeurs[i]
	return valeurs[0]

static func libelle(metres: int) -> String:
	if metres==SANS_LIMITE: return "Sans limite"
	if metres==JUSQU_AU_BOUT: return "Jusqu’à l’horizon"
	if metres==SELON_PROFIL: return "Selon le profil"
	if metres<1000: return "%d m"%metres
	var km := floori(metres*.001)
	if metres%1000==0: return "%d km"%km
	var decimals := ("%03d"%(metres%1000)).trim_suffix("0").trim_suffix("0")
	return "%d,%s km"%[km,decimals]

static func resume(o: Dictionary) -> String:
	# La valeur de garde choisie pour les recherches spatiales ne décrit
	# pas une distance de vision du joueur. Conserver les termes des menus.
	var demande:=indications(o) if o.detail>o.horizon else libelle(o.detail)
	return "Visibilité    %s    ·    Plein détail    %s"%[libelle(o.horizon),demande]

static func indications(o: Dictionary) -> String:
	if o.detail>o.horizon:
		return "%s demandés   ·   %s visibles"%[libelle(o.detail),libelle(o.horizon)]
	if o.detail==JUSQU_AU_BOUT:
		return "Tout le décor visible"
	return libelle(o.detail)
