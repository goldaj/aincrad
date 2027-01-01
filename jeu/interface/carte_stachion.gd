extends RefCounted
## Le même cadre en mètres pour M et Tab, avec les rues visibles de près.
const Plan=preload("res://interface/carte_etage.gd")
const NOMBRE=12
const GROUPES={"Stachion":[0,1,2,3,7],"Suribus":[8,9,10,4,5],"Lande":[11],"Désert":[6]}
const NOMS={0:["Pavillon",-70,-8],1:["Stachion",-72,15],2:["Résidence",10,-9],3:["Auberge",9,14],4:["Cascade",11,15],5:["Pilier",11,-8],
	6:["Tour des dunes",9,-9],7:["Abris",10,-7],8:["Suribus",12,16],9:["Pont",-48,-6],10:["Balcons",10,-8],11:["Aralo",-49,-7]}
const NOTES={
	0:"Le sentier franchit la lisière au sud-ouest du pavillon. Suis les lacets sous les pins pour gagner la porte nord de Stachion.",
	1:"Dans le damier, les joints épais dessinent de petits carrés de neuf cases de côté. Les dalles s’interrompent au pied du portail bleu.",
	2:"Deux volées de pierre mènent à la galerie. Sous la rosace, la grande allée se prolonge vers la cour des fontaines.",
	3:"À l’est de la place, pousse la découverte jusqu’à la chambre d’angle. Les deux baies donnent sur les toits et la lisière.",
	4:"L’eau tombe par degrés. Un pont passe derrière la lame claire avant de rejoindre la rive ouest.",
	5:"Sous la voûte, les neuf gouttes de nacre signalent la traversée. Le pilier marque le nord du plateau.",
	6:"Les pistes des dunes se rejoignent près du parvis de la tour.",
	7:"Le carillon du grand pin domine la halte des tisserands. Le pont de bois monte de l’atelier vers sa couronne.",
	8:"Les deux rives se répondent par les passerelles. À l’ouest, deux escaliers mènent à un restaurant sans enseigne.",
	9:"Depuis la rive est, un escalier extérieur gagne les fenêtres du pont habité. Le passage se prolonge au-dessus de l’eau.",
	10:"L’auberge domine la rive gauche. Du salon bas au belvédère, ses terrasses s’ouvrent sur le couchant.",
	11:"Autour du puits, la toile se tend entre six pieds. Suis les étoffes jusqu’aux fours et gagne la terrasse derrière le grenier."
}

static func presenter(m:Control,dedans:bool) -> void:
	Plan.presenter(m,dedans,701,GROUPES,NOTES)

static func dessiner(c:Control) -> void:
	var p:Dictionary=c.plan
	var tout:bool=c.pas>5.
	var zone:=Rect2(c.centre-c.size*.5*c.pas,c.size*c.pas).grow(28.)
	var coin:Vector2=c.localiser(Vector2(-4800.,-4800.))
	if c.paysage.size()>0 and c.paysage[0]:
		c.draw_texture_rect(c.paysage[0],Rect2(coin,Vector2.ONE*9600./c.pas),false)
	if tout:
		c.draw_arc(c.localiser(Vector2.ZERO),4800./c.pas,0.,TAU,240,Plan.OR,1.29,true)
	else:
		for rue:Array in p.annexes:
			Plan.bandeaux(c,rue,maxf(1.2,3.5/c.pas),Color("cab794"))
		for t:Array in p.batiments:
			var q:=Vector2(t[1],t[2])
			if not zone.has_point(q): continue
			var centre:Vector2=c.localiser(q)
			var u:Vector2=Vector2.from_angle(t[5])*.5*t[3]/c.pas
			var v:Vector2=Vector2.from_angle(t[5]+PI*.5)*.5*t[4]/c.pas
			var coins:=PackedVector2Array([centre-u-v,centre+u-v,centre+u+v,centre-u-v])
			c.draw_colored_polygon(coins.slice(0,4),Color("644435") if t[0]=="toit" else Color("313957"))
			c.draw_polyline(coins,Color("d9d3bb"),1.,true)
	for i in p.voies.size():
		if tout and not c.trace: continue
		var couleur:=Color("d1addd") if p.modes[i]=="souterrain" else Color("d7c6a9")
		Plan.bandeaux(c,p.voies[i],1.22 if tout else maxf(1.65,p.largeurs[i]/c.pas),couleur)
	if c.trace: Plan.bandeaux(c,p.axe,2.38,Plan.OR)
	Plan.borner(c,NOMS)
