extends RefCounted

const Portees = preload("res://rendu/portees.gd")
const FICHIER = "user://preferences-plateau.cfg"
const HORUNKA = "user://preferences-0.2.cfg"
const SUIVI = "user://rendu-pc.cfg"
const ANCIEN = "user://preferences.cfg"
const RENDU = ["qualite","horizon","detail","echelle","auto_echelle","ombres","vegetation","aa","vent"]
const ECHELLES = [70,90,100,100,120]
const PIXELS = [921600,1555200,2304000,3686400,8294400]
const VEGETATION = ["Économie","Léger","Équilibré","Élevé","Ultra"]
const NOMS = VEGETATION + ["Max"]
const PROFILS = ["pc", "cv1", "quest", "vr"]
const LIBELLES = ["Écran PC","Rift CV1","Quest 1 · PC VR","OpenXR"]
const AA = ["Sans","MSAA 2×","MSAA 4×","MSAA 8×"]
const LIMITES = [30,45,60,72,90,120,144,165,240,0]
const ANGLES = [15,30,45,60,90]
const BASE = {
	"qualite":2, "horizon":750, "detail":Portees.SELON_PROFIL, "echelle":100, "ombres":2, "vegetation":2, "aa":1,
	"auto_echelle":false, "vent":1.0, "soir":0.0, "fov":68, "sensibilite":1.0, "inverse":false,
	"vol":8.0, "limite":60, "vsync":true, "plein_ecran":false, "son":0.56,
	"fluidite":false, "angle":30, "vitesse_vr":1.4, "trace":true, "repere":true,
	"distance_vr":9.0, "infos":false, "boussole":false, "main_gauche":false,
}
const BORNES = {
	"qualite":[0,Portees.MAXIMUM], "horizon":[120,Portees.SANS_LIMITE],
	"detail":[Portees.JUSQU_AU_BOUT,Portees.DERNIER_METRE], "echelle":[55,160], "ombres":[0,4],
	"vegetation":[0,4], "aa":[0,3], "vent":[0.,1.5], "soir":[0.,1.],
	"fov":[55,110], "sensibilite":[.12,3.8], "vol":[.5,160.0], "son":[0.,1.],
	"vitesse_vr":[.5,2.4], "distance_vr":[3.,15.]
}

var donnees := {}
var profil := "pc"
var configuration := ConfigFile.new()
var lecture := OK
var provisoire := false
var migre := false
var profil_vr := "cv1"
var suivi := SUIVI
var marque := false

func _init(test := false) -> void:
	provisoire = test
	if test: suivi = ""
	if not test:
		var premier := not FileAccess.file_exists(FICHIER)
		var entree := FICHIER
		if premier:
			entree = HORUNKA if FileAccess.file_exists(HORUNKA) else ANCIEN
		if FileAccess.file_exists(entree):
			lecture = configuration.load(entree)
			if lecture != OK:
				configuration.clear()
			elif entree == ANCIEN:
				_reprendre_commandes()
		var nom = configuration.get_value("commun","profil_vr","cv1")
		if nom in PROFILS and nom != "pc":
			profil_vr = nom
	charger("pc")

# Le nouvel Ultra a un tout autre coût. Conserver les commandes, les réglages
# de confort et les profils casque sans toucher au fichier de la 0.1.
func _reprendre_commandes() -> void:
	for cle in ["qualite","horizon","echelle","auto_echelle","ombres","vegetation","aa","vent","soir"]:
		if configuration.has_section_key("pc",cle):
			configuration.erase_section_key("pc",cle)
	migre = true

func charger(nom: String, rendu_par_defaut := false) -> void:
	profil = nom if nom in PROFILS else "pc"
	if profil != "pc":
		profil_vr = profil
	defaut()
	for k in BASE:
		if rendu_par_defaut and k in RENDU: continue
		var valeur = configuration.get_value(profil,k,donnees[k])
		if typeof(valeur) != typeof(BASE[k]):
			continue
		if BORNES.has(k):
			if not is_finite(float(valeur)) or valeur < BORNES[k][0] or valeur > BORNES[k][1]:
				continue
		if k=="horizon" and valeur>Portees.DERNIER_METRE and valeur!=Portees.SANS_LIMITE:
			continue
		if (k=="limite" and valeur not in LIMITES) or (k=="angle" and valeur not in ANGLES):
			continue
		donnees[k] = valeur

func defaut() -> void:
	donnees = BASE.duplicate()
	match profil:
		"pc":
			qualite(2)
		"cv1":
			qualite(1)
			donnees.horizon = 450
			donnees.echelle = 90
		"quest":
			qualite(1)
			donnees.horizon = 420
			donnees.echelle = 85
		_:
			qualite(2)
	if profil != "pc":
		donnees.vsync = false
		donnees.limite = 0

static func _prereglage(i: int, pc: bool) -> Dictionary:
	var choix:=clampi(i,0,Portees.MAXIMUM)
	var complet:=choix==Portees.MAXIMUM
	var niveau:=Portees.niveau({"qualite":choix})
	return {
		"qualite":choix,
		"horizon":Portees.SANS_LIMITE if complet else [290,480,750,1140,1800][niveau],
		"detail":Portees.JUSQU_AU_BOUT if complet else Portees.SELON_PROFIL,
		"echelle":ECHELLES[niveau], "auto_echelle":pc and niveau<=2,
		"ombres":niveau, "vegetation":niveau, "aa":[0,1,1,2,2][niveau],
		"vent":[0.0,0.65,1.0,1.0,1.0][niveau]
	}

func qualite(i: int) -> void:
	donnees.merge(_prereglage(i,profil=="pc"),true)

static func nom_qualite(o: Dictionary, pc: bool) -> String:
	var reference:=_prereglage(o.qualite,pc)
	var nom:=str(NOMS[o.qualite])
	for cle in reference:
		# La résolution automatique suit aussi la taille de la fenêtre.
		if cle=="echelle" and o.auto_echelle: continue
		if o[cle]!=reference[cle]: return nom+" · ajusté"
	return nom

func sauver(section := "") -> Error:
	var nom := profil if section.is_empty() else section
	for k in BASE:
		configuration.set_value(nom,k,donnees[k])
	configuration.set_value("commun","profil_vr",profil_vr)
	if provisoire:
		return OK
	return configuration.save(FICHIER)

func cible() -> float:
	if profil == "cv1":
		return 90.0
	if profil == "quest":
		return 72.0
	if profil == "pc":
		if donnees.limite == 0:
			return maxf(60.0, DisplayServer.screen_get_refresh_rate())
		return float(donnees.limite)
	return 90.0

# Budget de pixels recalculé seulement quand la taille ou le profil change.
# Le curseur manuel et les dimensions natives du casque restent prioritaires.
func echelle_pour(taille: Vector2i) -> int:
	if profil != "pc" or not donnees.auto_echelle or taille.x <= 0 or taille.y <= 0:
		return donnees.echelle
	var q := Portees.niveau(donnees)
	var facteur := sqrt(float(PIXELS[q]) / (float(taille.x)*taille.y))
	return clampi(5 * roundi(20.0*facteur), 55, ECHELLES[q])

# Aucune de ces estimations n'altère la cible de rendu. La taille exacte peut
# encore varier d'un pixel ou si la fenêtre change au moment de la validation.
func dimensions(taille: Vector2i) -> Vector2i:
	return Vector2i((Vector2(taille)*(.01*echelle_pour(taille))).round())

func echantillons(taille: Vector2i) -> int:
	var d := dimensions(taille)
	return d.x*d.y*(1 << int(donnees.aa))

func charge_elevee() -> bool:
	return donnees.horizon>1800 or donnees.detail!=0 or donnees.qualite>2 or donnees.vegetation>2 or donnees.ombres>2 or donnees.aa>1 or donnees.echelle>100

# Témoin réservé au PC. Ne pas confondre une autre instance encore ouverte
# avec une sortie anormale. Le profil de commandes et les casques restent intacts.
func _proprietaire() -> int:
	if suivi.is_empty() or not FileAccess.file_exists(suivi): return 0
	var f := ConfigFile.new()
	if f.load(suivi)!=OK: return -1
	var pid = f.get_value("session","processus",-1)
	return pid if typeof(pid)==TYPE_INT and pid>0 else -1

func reprendre_rendu() -> bool:
	if profil!="pc": return false
	var autre := _proprietaire()
	if autre==0: return false
	if autre>0 and OS.is_process_running(autre):
		if autre!=OS.get_process_id(): suivi=""
		return false
	marque = true
	# Une fermeture pendant l'application peut laisser les anciennes
	# préférences légères sur disque avec le témoin du nouvel essai.
	if not charge_elevee():
		fin_rendu()
		return false
	var avant:=donnees.duplicate()
	qualite(mini(avant.qualite,2))
	for cle in ["horizon","ombres","vegetation","aa","vent"]:
		donnees[cle]=min(avant[cle],donnees[cle])
	if not avant.auto_echelle and avant.echelle<=donnees.echelle:
		donnees.auto_echelle=false
		donnees.echelle=avant.echelle
	return true

func marquer_rendu() -> Error:
	if suivi.is_empty() or profil!="pc": return OK
	if not charge_elevee():
		if not marque: return OK
		# Une seconde interruption ne doit pas rappeler le rendu lourd
		# encore sur disque. Désarmer seulement après l'enregistrement.
		return fin_rendu(sauver())
	if marque: return OK
	var f := ConfigFile.new()
	f.set_value("session","processus",OS.get_process_id())
	var code := f.save(suivi)
	marque = code==OK
	return code

func fin_rendu(enregistrement: Error = OK) -> Error:
	# Le fichier peut encore contenir le rendu lourd de la session précédente.
	# Garder le témoin même en cas de fermeture normale si l'écriture a échoué.
	if enregistrement!=OK: return enregistrement
	if not marque: return OK
	var autre := _proprietaire()
	if autre>0 and autre!=OS.get_process_id() and OS.is_process_running(autre): return OK
	var code:=DirAccess.remove_absolute(ProjectSettings.globalize_path(suivi)) if autre!=0 else OK
	if code==OK: marque=false
	return code

func resolution(vue: Viewport, xr: bool) -> void:
	if not xr:
		donnees.echelle = echelle_pour(vue.get_window().size)
	var filtrer: bool = not xr and donnees.echelle < 95 and donnees.qualite > 0 and RenderingServer.get_current_rendering_method() == "forward_plus"
	# Enlever le FSR avant de suréchantillonner, l'activer après réduction.
	if not filtrer and vue.scaling_3d_mode!=Viewport.SCALING_3D_MODE_BILINEAR:
		vue.scaling_3d_mode = Viewport.SCALING_3D_MODE_BILINEAR
	var facteur: float = donnees.echelle*.01
	if not is_equal_approx(vue.scaling_3d_scale,facteur):
		vue.scaling_3d_scale = facteur
	if filtrer and vue.scaling_3d_mode!=Viewport.SCALING_3D_MODE_FSR:
		vue.scaling_3d_mode = Viewport.SCALING_3D_MODE_FSR

func appliquer(vue: Viewport, xr: bool, test: bool) -> void:
	# Réduire les échantillons avant une hausse de résolution. Attendre la
	# baisse de résolution avant d'ajouter des échantillons.
	if vue.msaa_3d>donnees.aa: vue.msaa_3d=donnees.aa
	var sync: bool = donnees.vsync and not xr and not test
	if DisplayServer.get_name() != "headless":
		var mode := DisplayServer.VSYNC_ENABLED if sync else DisplayServer.VSYNC_DISABLED
		if DisplayServer.window_get_vsync_mode()!=mode:
			DisplayServer.window_set_vsync_mode(mode)
		if not test and not xr:
			var plein := DisplayServer.window_get_mode() in [DisplayServer.WINDOW_MODE_FULLSCREEN, DisplayServer.WINDOW_MODE_EXCLUSIVE_FULLSCREEN]
			if plein != donnees.plein_ecran:
				DisplayServer.window_set_mode(DisplayServer.WINDOW_MODE_FULLSCREEN if donnees.plein_ecran else DisplayServer.WINDOW_MODE_WINDOWED)
	resolution(vue,xr)
	if vue.msaa_3d<donnees.aa: vue.msaa_3d=donnees.aa
	Engine.max_fps = 30 if test else (0 if xr else int(donnees.limite))
