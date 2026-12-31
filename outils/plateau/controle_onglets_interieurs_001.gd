extends SceneTree

const Carte = preload("res://interface/carte_interieurs_001.gd")
var checks:=0
var errors:=0
func check(ok:bool,what:String) -> void:
	checks+=1
	if not ok:
		errors+=1
		printerr("ECART "+what)

func _initialize() -> void:
	call_deferred("run")

# Mirror the plan button shape/theme only in this isolated control fixture.
func make_button(parent:Control,font:Font,name:String,rect:Rect2) -> Button:
	var tab:=Button.new()
	tab.text=name
	tab.position=rect.position
	tab.size=rect.size
	tab.add_theme_font_override("font",font)
	tab.add_theme_font_size_override("font_size",16)
	for etat in ["normal","hover","pressed","focus"]:
		var style:=StyleBoxFlat.new()
		style.content_margin_top=3
		style.content_margin_bottom=3
		style.content_margin_left=6
		style.content_margin_right=6
		tab.add_theme_stylebox_override(etat,style)
	parent.add_child(tab)
	return tab

func run() -> void:
	var font_file:=FontFile.new()
	check(font_file.load_dynamic_font(ProjectSettings.globalize_path("res://interface/polices/Manrope.ttf"))==OK,"font Manrope")
	var font:=FontVariation.new()
	font.base_font=font_file
	font.variation_opentype={TextServerManager.get_primary_interface().name_to_tag("wght"):700}
	var panel:=Control.new()
	panel.size=Vector2(1080,720)
	root.add_child(panel)
	var names:=["Foyer partagé","Guilde du méridien","Maison des coffrets de mémoire","Fournil des trois croûtes"]
	var tab:Button=make_button(panel,font,names[2],Rect2(87+228.5*2,83,222.5,40))
	await process_frame
	print("BASELINE width="+str(tab.size.x)+" min="+str(tab.get_minimum_size().x)+" cell=222.5")
	check(tab.size.x>222.5,"reproduit overflow baseline")
	tab.queue_free()
	await process_frame
	for labels in [names,["A","Brique","Nom extrêmement long des archives et ateliers de la cité du départ, pièce de démonstration immense","D"]]:
		var buttons:Array[Button]=[]
		for i in range(labels.size()):
			var rect:=Rect2(87+228.5*i,83,222.5,40)
			var b:=make_button(panel,font,labels[i],rect)
			Carte.ajuster_onglet(b,rect,labels[i])
			buttons.append(b)
		await process_frame
		await process_frame
		for i in range(buttons.size()):
			var b:Button=buttons[i]
			check(absf(b.size.x-222.5)<.01,"width %s"%labels[i])
			check(absf(b.position.x-(87+228.5*i))<.01,"position %s"%labels[i])
			check(b.text==labels[i] and b.tooltip_text==labels[i],"full text/tooltip %s"%labels[i])
			check(b.text_overrun_behavior==TextServer.OVERRUN_TRIM_ELLIPSIS,"overrun policy")
			check(b.get_theme_font_size("font_size")>=12,"minimum readability")
			if labels==names:
				check(font.get_string_size(b.text,HORIZONTAL_ALIGNMENT_LEFT,-1.,b.get_theme_font_size("font_size")).x<=208.5,"complete original caption fits")
				if i!=2: check(b.get_theme_font_size("font_size")==16,"unchanged short caption")
			if i<3: check(buttons[i+1].position.x-(b.position.x+b.size.x)>=5.99,"gutter 6")
			print("FIXED "+labels[i]+" width="+str(b.size.x)+" font="+str(b.get_theme_font_size("font_size")))
		for b in buttons: b.queue_free()
		await process_frame
	print("LAYOUT "+str(checks-errors)+"/"+str(checks)+" checks")
	quit(0 if errors==0 else 1)
