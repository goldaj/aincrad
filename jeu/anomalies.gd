extends Logger
## Les rendus de contrôle doivent échouer si le moteur substitue le
## matériau par défaut à un shader en erreur. Le rappel peut venir du
## fil de rendu. On n'y conserve aucun texte, chemin ou trace d'appel.
var verrou:=Mutex.new()
var shaders:=0
var scripts:=0

func _log_error(_fonction: String, _fichier: String, _ligne: int, _code: String,
		_raison: String, _signaler: bool, type: int, _trace: Array[ScriptBacktrace]) -> void:
	if type!=ERROR_TYPE_SHADER and type!=ERROR_TYPE_SCRIPT: return
	verrou.lock()
	if type==ERROR_TYPE_SHADER: shaders+=1
	else: scripts+=1
	verrou.unlock()

func bilan() -> Dictionary:
	verrou.lock()
	var etat:={"shaders":shaders,"scripts":scripts}
	verrou.unlock()
	return etat
