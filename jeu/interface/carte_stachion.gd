extends RefCounted
## Le même cadre en mètres pour M et Tab, avec les rues visibles de près.
const Plan=preload("res://interface/carte_etage.gd")
const NOMBRE=37
const GROUPES={"Stachion":[0,1,2,3], "Damier":[26,27,7],"Suribus":[8,9,10,4,5],"Lande":[12,11,18,19,36],"Galey":[13,14,15,16,17],
	"Marais":[30,31],"Cavernes":[20,21,22,25],"Talpha":[29,28,23],"Désert":[34,35,24],"Relais":[32,33,6]}
const NOMS={0:["Pavillon",-70,-8],1:["Stachion",-72,15],2:["Résidence",10,-9],3:["Auberge",9,14],4:["Cascade",11,15],5:["Pilier",11,-8],
	6:["Tour des dunes",9,-9],7:["Abris",10,-7],8:["Suribus",12,16],9:["Pont",-48,-6],10:["Balcons",10,-8],11:["Aralo",-49,-7],
	12:["Galerie",-52,6],15:["Galey",-48,6],18:["Cactus",9,6],19:["Galerie",9,6],
	20:["Cavernes",-70,-10],21:["Goskai",10,-7],23:["Grève",9,-9],24:["Sables",9,6],25:["Vasques",10,8],
	26:["Auberge blanche",10,8],27:["Paliers",-52,6],28:["Grève blanche",-90,-8],29:["Talpha",12,8],
	30:["Marais",-56,5],31:["Hérons",10,8],32:["Relais",10,8],33:["Oasis",-40,-10],
	34:["Dunes",10,-7],35:["Gypse",-47,-6],36:["Strates",10,8]}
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
	11:"Autour du puits, la toile se tend entre six pieds. Suis les étoffes jusqu’aux fours et gagne la terrasse derrière le grenier.",
	12:"Les pierres de la galerie séparent les bois de la lande. La sortie ouest donne sur la route d’Aralo.",
	13:"Du sud, le pont de pierre surplombe la gorge sèche. De l’autre côté du ravin, la porte est dans l’axe.",
	14:"Sous l’oriel, le passage débouche au pied des ailes de Galey. Prends à gauche pour gagner la crête.",
	15:"Dans la cour, passe à gauche de l’arbre pour les bains. La salle de banquet se trouve de l’autre côté.",
	16:"L’eau affleure au cœur de la cuvette. Lève les yeux vers les cinq pignons d’émail.",
	17:"Un escalier descend de la crête à l’évent. Le chemin de ronde revient vers le pont.",
	18:"La piste traverse des bouquets de cierges, raquettes et joubarbes. Les pentes s’adoucissent près du lac.",
	19:"Cette galerie sous la crête occidentale redescend vers le marais.",
	20:"La levée quitte le marais. Le long chemin des cavernes plonge sous la montagne.",
	21:"Les deux volées de la tribune s’enroulent autour de la place. Au nord, cherche la meulerie et ses disques de verre.",
	22:"L’embranchement de la grande caverne relie la galerie de la grève à la route de Goskai.",
	23:"En bas de la roche, les marches de pierre font place à la galerie sous le plateau.",
	24:"Dos à la voûte, suis l’horizon dégagé. La tour du désert marque la fin de la piste.",
	25:"L’eau reflète la lumière du puits de jour. Reviens par les reflets jusqu’au carrefour des cavernes.",
	26:"Au nord de la grande place, le soleil accroche les hautes fenêtres de l’auberge. La façade blanche regarde le sud.",
	27:"Le long de l’axe sud, retrouve les petits blocs de bois au pied des rues en pente.",
	28:"Les falaises se rapprochent. Devant le sable clair, la rive fait une dernière pointe vers l’eau libre.",
	29:"Les cinq crêtes partagent le lac. Cherche les sentiers des rives pour changer de secteur.",
	30:"Depuis la levée, guette les piquets de saule au bord des mares. Au nord, un pont conduit à la barque et aux nasses.",
	31:"Sous l’affût, le passage bas rase les roseaux. De l’autre côté du tablier, les marches gagnent le poste haut.",
	32:"Les loggias ouvertes donnent sur les trois étals sous le dais. L’ombre des palmes indique le chemin du bassin.",
	33:"Au milieu des palmiers et des cycas, le bassin renvoie la lumière vers les coupoles.",
	34:"Le vent a dessiné une suite de crêtes. Des abris se nichent entre les langues de sable roux.",
	35:"Entre sous les grandes arches pâles. La dernière dévoile une rose d’aiguilles dans le gypse.",
	36:"Quitte la faille par le flanc et traverse la neuvième dalle. La descente ramène sous les conques de pierre."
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
		for i in p.annexes.size():
			if (i>=61 and i<=71)!=p.get("sous_voute",false): continue
			Plan.bandeaux(c,p.annexes[i],maxf(1.2,3.5/c.pas),Color("cab794"))
		for t:Array in p.batiments:
			var q:=Vector2(t[1],t[2])
			if not zone.has_point(q): continue
			if (q.distance_to(Vector2(35.,3230.))<274.)!=p.get("sous_voute",false): continue
			var centre:Vector2=c.localiser(q)
			var u:Vector2=Vector2.from_angle(t[5])*.5*t[3]/c.pas
			var v:Vector2=Vector2.from_angle(t[5]+PI*.5)*.5*t[4]/c.pas
			var coins:=PackedVector2Array([centre-u-v,centre+u-v,centre+u+v,centre-u-v])
			c.draw_colored_polygon(coins.slice(0,4),Color("644435") if t[0]=="toit" else Color("313957"))
			c.draw_polyline(coins,Color("d9d3bb"),1.,true)
	for i in p.voies.size():
		if tout and not c.trace: continue
		var couleur:=Color("d1addd") if p.modes[i]=="souterrain" else Color("d7c6a9")
		Plan.bandeaux(c,Plan.chemin(p,i),1.22 if tout else maxf(1.65,p.largeurs[i]/c.pas),couleur)
	if c.trace: Plan.bandeaux(c,p.axe,2.38,Plan.OR)
	Plan.borner(c,NOMS)
