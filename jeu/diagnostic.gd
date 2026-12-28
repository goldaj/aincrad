extends RefCounted

const DOSSIER = "user://journaux/"
const MAX_OCTETS = 16*1024*1024
const RETENUS = 12
const SERIE = 300

var chemin := ""
var id := ""
var fichier: FileAccess
var dernier := {}
var serie := PackedFloat32Array()
var total_images := 0
var depassements := 0
var lente := 0.0
var debut := 0
var precedent := 0
var fenetre := 0
var lot := 0
var mesure_cpu := -1.0
var mesure_gpu := -1.0
var cible := 60.0
var trace := true
var vue: RID
var en_tete := {}
var dossier := DOSSIER
var valeurs: Array[float] = []
var segment := 0
var etat_erreur := ""
var cumul_ms := 0.0
var retards := 0

func ouvrir(ecran: Viewport, test: bool) -> void:
	debut = Time.get_ticks_usec()
	id = Time.get_datetime_string_from_system(true).replace(":","-")+"Z_"+str(OS.get_process_id())
	if test:
		dossier = "user://controle/"
	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path(dossier))
	vue = ecran.get_viewport_rid()
	RenderingServer.viewport_set_measure_render_time(vue,true)
	en_tete = {
		"version":ProjectSettings.get_setting("application/config/version"),"format":1,
		"moteur":Engine.get_version_info().string,"mode":OS.get_name(),"test":test,
		"processeur":OS.get_processor_name(),"processeurs_logiques":OS.get_processor_count(),
		"gpu":RenderingServer.get_video_adapter_name(),"api":RenderingServer.get_video_adapter_api_version(),
		"rendu":RenderingServer.get_current_rendering_method(),"pilote":RenderingServer.get_current_rendering_driver_name(),
		"fenetre":[DisplayServer.window_get_size().x,DisplayServer.window_get_size().y],
		"hz_ecran":DisplayServer.screen_get_refresh_rate(),"physique_hz":Engine.physics_ticks_per_second,
	}
	_nouveau()
	print("Aincrad · Journal local ", chemin)

func _nouveau() -> void:
	if fichier != null:
		fichier.flush()
		fichier.close()
	segment += 1
	chemin = dossier+"aincrad_"+id+"_%03d.jsonl"%segment
	fichier = FileAccess.open(chemin,FileAccess.WRITE)
	if fichier == null:
		etat_erreur = error_string(FileAccess.get_open_error())
		push_error("Écriture du diagnostic indisponible · "+etat_erreur)
		return
	var candidats := []
	for entree in DirAccess.get_files_at(dossier):
		if (entree.begins_with("aincrad_") or entree.begins_with("horunka_")) and entree.ends_with(".jsonl"):
			candidats.append(entree)
	# Les deux préfixes ont huit caractères. Conserver l’ordre chronologique.
	candidats.sort_custom(func(a:String,b:String) -> bool: return a.substr(8)<b.substr(8))
	while candidats.size() > RETENUS:
		var ancien: String = candidats.pop_front()
		if ancien != chemin.get_file():
			DirAccess.remove_absolute(ProjectSettings.globalize_path(dossier+ancien))
	ecrire("session",en_tete,true)

func ecrire(type: String, data: Dictionary={}, vider: bool=false) -> void:
	if fichier==null or not fichier.is_open():
		return
	if fichier.get_position() >= MAX_OCTETS:
		_nouveau()
		if fichier == null:
			return
	var element := {"utc":Time.get_datetime_string_from_system(true)+"Z",
		"ms":int((Time.get_ticks_usec()-debut)/1000.0), "event":type,"session":id,"data":data}
	fichier.store_line(JSON.stringify(element,"",false))
	if vider:
		fichier.flush()
	if fichier.get_error() != OK:
		etat_erreur = error_string(fichier.get_error())

func reprendre() -> void:
	precedent = Time.get_ticks_usec()
	fenetre = precedent
	valeurs.clear()
	lot = 0

func _pct(table: Array[float], f: float) -> float:
	return table[clampi(ceili(table.size()*f)-1,0,table.size()-1)]

func image(etat: Callable) -> bool:
	var t := Time.get_ticks_usec()
	if precedent == 0:
		reprendre()
		return false
	var dt := (t-precedent)*.001
	precedent = t
	# Le fond et les menus ont leur propre limite. Ne pas traiter chacune de
	# leurs images comme une longue pause du jeu.
	var limite := Engine.max_fps
	var effective := minf(cible,limite) if limite>0 else cible
	var seuil := 1000.0/maxf(1.0,effective)
	valeurs.append(snappedf(dt,.01))
	serie.append(dt)
	if serie.size() > SERIE:
		serie.remove_at(0)
	total_images += 1
	cumul_ms += dt
	lente = maxf(lente,dt)
	if dt > seuil+.25:
		depassements += 1
		lot += 1
	if dt > 1.5*seuil:
		retards += 1
	if dt > maxf(2.4*seuil,45.0):
		ecrire("pic",{"dt_ms":snappedf(dt,.01),"cible":effective,"image":total_images,"position":etat.call().get("position",[])})
	if t-fenetre < 1000000:
		return false
	var classe := valeurs.duplicate()
	classe.sort()
	var n := classe.size()
	var plus_lentes := maxi(1,ceili(n*.01))
	var somme := 0.0
	for k in plus_lentes:
		somme += classe[n-k-1]
	var duree := (t-fenetre)*.001
	mesure_cpu = RenderingServer.viewport_get_measured_render_time_cpu(vue)
	mesure_gpu = RenderingServer.viewport_get_measured_render_time_gpu(vue)
	dernier = {
		"images":n, "total":total_images,"fps":snappedf(n*1000.0/duree,.1),
		"cible":effective, "cible_jeu":cible, "budget_ms":snappedf(seuil,.01),"tolerance_ms":.25,
		"p50_ms":_pct(classe,.5),"p95_ms":_pct(classe,.95),"p99_ms":_pct(classe,.99),
		"max_ms":classe.back(),"bas_1_pct":snappedf(1000.0*plus_lentes/maxf(.001,somme),.1),
		"hors_budget":lot, "rendu_cpu_ms":snappedf(mesure_cpu,.01),"rendu_gpu_ms":snappedf(mesure_gpu,.01),
		"process_ms":snappedf(Performance.get_monitor(Performance.TIME_PROCESS)*1000.0,.01),
		"physique_ms":snappedf(Performance.get_monitor(Performance.TIME_PHYSICS_PROCESS)*1000.0,.01),
		"appels":int(Performance.get_monitor(Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME)),
		"primitives":int(Performance.get_monitor(Performance.RENDER_TOTAL_PRIMITIVES_IN_FRAME)),
		"objets":int(Performance.get_monitor(Performance.RENDER_TOTAL_OBJECTS_IN_FRAME)),
		"vram_mio":snappedf(Performance.get_monitor(Performance.RENDER_VIDEO_MEM_USED)/1048576.0,.1),
		"textures_mio":snappedf(Performance.get_monitor(Performance.RENDER_TEXTURE_MEM_USED)/1048576.0,.1),
		"tampons_mio":snappedf(Performance.get_monitor(Performance.RENDER_BUFFER_MEM_USED)/1048576.0,.1),
		"memoire_statique_mio":snappedf(Performance.get_monitor(Performance.MEMORY_STATIC)/1048576.0,.1),
		"noeuds":int(Performance.get_monitor(Performance.OBJECT_NODE_COUNT)),
		"ressources":int(Performance.get_monitor(Performance.OBJECT_RESOURCE_COUNT)),
		"paires":int(Performance.get_monitor(Performance.PHYSICS_3D_COLLISION_PAIRS)),
		"corps":int(Performance.get_monitor(Performance.PHYSICS_3D_ACTIVE_OBJECTS)),
		"latence_son_ms":snappedf(Performance.get_monitor(Performance.AUDIO_OUTPUT_LATENCY)*1000,.1),
		"taille":[DisplayServer.window_get_size().x,DisplayServer.window_get_size().y],
	}
	dernier.merge(etat.call(),true)
	if trace:
		dernier["images_ms"] = valeurs.duplicate()
	ecrire("mesure",dernier,true)
	fenetre = t
	lot = 0
	valeurs.clear()
	return true

func fermer() -> void:
	if fichier == null or not fichier.is_open():
		return
	if trace and not valeurs.is_empty():
		ecrire("fin_fenetre",{"images_ms":valeurs})
	ecrire("sortie",{"images":total_images,"hors_budget":depassements,"retards":retards,
		"max_ms":snappedf(lente,.01),"duree_images_ms":snappedf(cumul_ms,.01),
		"fps":snappedf(total_images*1000.0/maxf(cumul_ms,.001),.1)},true)
	fichier.close()
