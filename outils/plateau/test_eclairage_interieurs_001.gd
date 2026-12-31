extends SceneTree
# Témoin synthétique et plan optionnel, sans rendu ni modification des données.
const Interieurs = preload("res://plateau/interieurs_001.gd")
var checks:int=0
var failed:int=0
func check(ok:bool,caption:String)->void:
	checks+=1
	if not ok:
		failed+=1
		printerr("FAIL "+caption)
func _initialize()->void:
	var fallback:=Color("11223344")
	for s:String in ["112233","11223344","#aabbcc","#f0a","000000","ffffff"]:
		if Color.html_is_valid(s):
			check(Interieurs.couleur_eclairage(s,fallback)==Color(s),"legacy valid string "+s)
	for bad:Variant in [null,true,42,0.5,{},[],[0.2,0.3],[0.2,0.3,0.4,0.5,0.6],[0.2,true,0.4],[0.2,"0.3",0.4],[-0.001,0.3,0.4],[0.2,1.001,0.4],[0.2,INF,0.4],[0.2,NAN,0.4],"not a color",[0.,0.,0.,-0.1]]:
		check(Interieurs.couleur_eclairage(bad,fallback)==fallback,"invalid fallback "+str(bad))
	for hex:String in ["e7d8ba","dfd5c2","e8d9ba","f0dfc0","000000","ffffff","123456"]:
		var original:=Color(hex)
		var linear:Array=[pow(original.r,2.2),pow(original.g,2.2),pow(original.b,2.2)]
		check(Interieurs.couleur_eclairage(linear,fallback)==original,"roundtrip "+hex)
	var a:=Color("e7d8ba")
	check(Interieurs.couleur_eclairage([pow(a.r,2.2)*.82,pow(a.g,2.2)*.82,pow(a.b,2.2)*.82],fallback)==Color("d3c5aa"),"generator first exact")
	var b:=Color("dfd5c2")
	check(Interieurs.couleur_eclairage([pow(b.r,2.2)*.82,pow(b.g,2.2)*.82,pow(b.b,2.2)*.82],fallback)==Color("ccc3b1"),"generator second exact")
	check(Interieurs.couleur_eclairage([0,1,0,0.5],fallback)==Color8(0,255,0,128),"RGBA alpha linear and integer bounds")
	var baseline:Environment=Interieurs.ambiance({"ambiance":"boutique"})
	var invalid:Environment=Interieurs.ambiance({"ambiance":"boutique","eclairage":{"fond":[0,INF,0],"ambiant":false,"brume":null}})
	check(invalid.background_color==baseline.background_color and invalid.ambient_light_color==baseline.ambient_light_color and invalid.fog_light_color==baseline.fog_light_color,"invalid fields preserve local defaults")
	var invalid_dict:Environment=Interieurs.ambiance({"ambiance":"boutique","eclairage":[]})
	check(invalid_dict.background_color==baseline.background_color,"invalid optional dictionary fallback")
	var args:=OS.get_cmdline_user_args()
	if not args.is_empty():
		if args.size()!=2 or not Color.html_is_valid(args[1]) or not FileAccess.file_exists(args[0]):
			check(false,"expected optional args: exact plan path, expected HTML fond")
		else:
			var plan:Variant=JSON.parse_string(FileAccess.get_file_as_string(args[0]))
			if typeof(plan)!=TYPE_DICTIONARY:
				check(false,"invalid plan JSON")
			else:
				var env:Environment=Interieurs.ambiance(plan)
				check(env!=null and env.background_color==Color(args[1]),"optional exact plan background")
	print("ECLAIRAGE TEST ",checks," checks, ",failed," failed; synthetic environment only")
	quit(0 if failed==0 else 1)
