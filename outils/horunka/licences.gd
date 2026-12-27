extends SceneTree

## Récupère les avis depuis la version exacte du moteur qui sert à l'export.
func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	if args.size() != 1:
		quit(2)
		return
	var f := FileAccess.open(args[0], FileAccess.WRITE)
	if not f:
		quit(1)
		return
	f.store_line("Godot Engine " + Engine.get_version_info().string + "\nhttps://godotengine.org/license/\n")
	f.store_line(Engine.get_license_text())
	f.store_line("\nThird-party notices\n")
	for composant in Engine.get_copyright_info():
		f.store_line("\n" + composant.name)
		for partie in composant.parts:
			f.store_line("Files: " + ", ".join(partie.files))
			f.store_line("Copyright: " + "\n".join(partie.copyright))
			f.store_line("License: " + partie.license)
	var textes := Engine.get_license_info()
	for licence in textes:
		f.store_line("\n" + licence + "\n" + textes[licence])
	f.close()
	quit()
