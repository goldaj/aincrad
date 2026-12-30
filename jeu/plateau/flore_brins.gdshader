shader_type spatial;
render_mode cull_disabled, specular_disabled;
#include "res://plateau/flore_relief.gdshaderinc"
#include "res://plateau/parvis.gdshaderinc"
#include "res://plateau/usure.gdshaderinc"
#include "res://plateau/empreintes.gdshaderinc"
#include "res://plateau/flore_vent.gdshaderinc"
#include "res://plateau/flore_pays.gdshaderinc"
#include "res://plateau/flore_racines.gdshaderinc"
uniform sampler2D gazon_libre : filter_linear,repeat_disable;
uniform vec3 marcheur=vec3(0.);
uniform int famille=0;
uniform float herbes=15.;
uniform bool brin_fin=true;
varying vec3 teinte;
varying float eclat;

void vertex() {
	// Le motif de points partagé n'impose ni la variété, ni l'orientation,
	// ni les ondulations au carreau suivant.
	vec3 origine=MODEL_MATRIX[3].xyz;
	float germe=choix_flore(origine.xz);
	float energie=choix_flore(origine.zx+.238);
	vec2 decalage=(vec2(germe,energie)-.5)*.527;
	vec2 pied=origine.xz+decalage;
	// Le pied de toute la motte porte le même test de distance. Écarter
	// une motte hors rayon avant les lectures d'altitude et de couvert.
	vec2 regard=MAIN_CAM_INV_VIEW_MATRIX[3].xz-pied;
	float bord=relais.y+.05;
	float pente=.0;
	float base=.0;
	float d=relais.y;
	if (dot(regard,regard)<=bord*bord) {
		base=pied_pente_flore(pied,pente);
		d=length(MAIN_CAM_INV_VIEW_MATRIX[3].xyz-vec3(pied.x,base+1.49,pied.y));
	}
	monde=origine;
	teinte=vec3(.0);
	eclat=.0;
	if (d<relais.x || d>=relais.y) {
		VERTEX=vec3(.0);
	} else {
		vec2 territoire=pied+vec2(-2834.,218.);
		vec4 place=textureLod(regions,(pied+vec2(2240.,5280.))/10240.,0.);
		float longevite=mix(.731,1.,energie);
		float enveloppe=herbes>.0?1.-smoothstep(plein_detail+.397*herbes,plein_detail+longevite*herbes,d):1.;
		float lisiere=smoothstep(322.,335.,length(pied));
		float libre=1.-smoothstep(.061,.423,max(max(place.r,place.g),place.a*1.72));
		if (place.r>.063 && place.g<.08 && place.a<.05 && (famille==0 || famille==1)) {
			vec2 piste=usure_piste(pied);
			float l=abs(axe_piste(pied,piste))+.33*(germe-.5);
			float rocaille=smoothstep(.15,.83,piste.y)*max(.332*(1.-smoothstep(.26,.425,l)),.704*smoothstep(1.19,2.1,l));
			float sente=smoothstep(.15,.74,-piste.y)*smoothstep(.7,1.97,l);
			libre=max(libre,max(rocaille,sente)*smoothstep(.27,.75,energie));
		}
		libre*=1.-smoothstep(4996.8,4999.,length(territoire));
		libre*=1.-pente_rezeru(pied);
		// Réserver le bord des graduations. Les brins du pré reviennent
		// progressivement à leur hauteur de part et d'autre des pierres.
		vec2 cadran=pied-vec2(1071.,1225.);
		if (dot(cadran,cadran)<64.) libre*=smoothstep(.97,1.71,abs(length(cadran)-5.91));
		libre*=1.-smoothstep(.064,.63,fond_abri(pied).x);
		libre*=1.-smoothstep(.26,.873,entree_jetee(pied));
		if (abs(pied.x-3956.)<36. && abs(pied.y-3404.)<38.) libre*=1.-smoothstep(.19,.62,terre_arriere(pied));
		libre*=1.-smoothstep(.48,.95,pente);
		libre*=1.-smoothstep(.05,.21,sol_parvis(pied));
		libre*=smoothstep(.421,.921,textureLod(gazon_libre,(pied+vec2(2240.,5280.))/10240.,0.).r);
		float prairie=1.-smoothstep(.35,.871,place.b);
		vec3 pre=prairie_flore(pied);
		// Des nappes d'herbes souples et de petites laîches prennent le relais en forêt.
		// Laisser les trouées ouvertes et les axes dégagés dans les deux sens.
		float nappe=sin(dot(pied,vec2(.127,.528)))+.72*sin(dot(pied,vec2(1.19,-.726)));
		float trouee=smoothstep(.15,.927,.642*pre.x+.407*pre.y+.286*nappe+.183*energie);
		float clairiere=frange_flore(pied);
		float taillis=(1.-prairie)*(1.-smoothstep(.102,.483,max(place.r,place.g)));
		float strate=.267+.733*prairie+taillis*(.142+.521*trouee);
		strate+=clairiere*(.157+.171*trouee);
		float densite=strate*libre*enveloppe*lisiere;
		densite*=smoothstep(-.171,.33,.183+.43*pre.x+.261*energie-.2*place.b+.047*nappe);
		if (famille==3) {
			float poches=(1.-place.b)+taillis*smoothstep(.643,.947,pre.z+.208*nappe)*.674;
			// Les houppes des sous-bois prennent le pas sur les fleurs de pré.
			poches*=smoothstep(6.7,14.4,length(pied-vec2(2864.67,-3915.81)));
			densite*=smoothstep(.48,.83,.8*pre.z+.45*energie)*poches;
		}
		if (famille==4) {
			densite*=smoothstep(relais.x,relais.x+9.84,d);
			if (round(UV2.x)==47. && .809*pre.z+.393*energie<.674) densite=.0;
		}
		if (densite<.023) {
			VERTEX=vec3(.0);
		} else {
			vec4 biome=milieux_flore(pied);
			vec4 pres=pres_flore(pied);
			float angle=6.283*germe;
			mat2 tour=mat2(vec2(cos(angle),sin(angle)),vec2(-sin(angle),cos(angle)));
			vec2 local=tour*VERTEX.xz;
			float h=VERTEX.y;
			float avance=clamp(h*(famille==0?3.9:1.75),.0,1.);
			float poussant=.572+.512*energie+.431*pre.x+.071*nappe;
			// Dans les taillis et près des deux trouées, donner un peu de
			// largeur au limbe souple. Le pied et la pointe gardent leur axe.
			float sous_couvert=max(taillis,clairiere);
			if (famille==0) poussant*=1.+sous_couvert*(.173+.175*trouee);
			if (brin_fin && (famille==0 || famille==2) && round(UV2.x)==46.) {
				float etoffe=(.009+.014*trouee)*sous_couvert;
				etoffe*=1.-smoothstep(.573*relais.y,relais.y,d);
				local+=vec2(local.y,-local.x)*etoffe*(UV.x-.5);
			}
			if (famille==1) poussant*=.263+.857*pre.y+.872*biome.z+.489*place.b-.461*taillis;
			if (famille==2) poussant*=.122+1.147*biome.y+.276*place.a+sous_couvert*(.406+.35*trouee);
			if (famille==3) poussant*=.649+.351*pre.z;
			if (famille==4) poussant*=.614+.79*pre.y-.217*taillis;
			poussant*=1.-taillis*(.137*biome.x+.198*biome.y);
			float fauche=smoothstep(3.28,4.18,distance(territoire,vec2(25.,-4058.)));
			// Les fétuques et la luzerne occupent les creux. Les grandes
			// hampes communes reprennent leur hauteur en bord de champ.
			vec2 clair=pied-vec2(-203.6,1695.3);
			if (dot(clair,clair)<625.) {
				float bassin=length(vec2((clair.x+clair.y*.081)*.317,clair.y*.101));
				float libre_pre=smoothstep(.417,1.42,bassin+.076*nappe);
				float fleurs=1.-smoothstep(8.,21.,length(clair));
				poussant*=mix(1.,mix(.128,.642,libre_pre),fleurs);
				if (famille==3) poussant*=mix(1.,.107+.71*libre_pre,fleurs);
			}
			vec2 epis=pied-vec2(-132.79,1846.633);
			if(dot(epis,epis)<441.) poussant*=mix(.248,1.,smoothstep(8.7,20.74,length(epis)));
			float hauteur=h*poussant*densite*(.371+.629*fauche);
			float pas=1.-smoothstep(.071,.621,distance(marcheur.xz,pied));
			pas*=1.-smoothstep(.02,1.349,abs(base-marcheur.y));
			vec2 biais=oscillation(vec3(pied.x,base,pied.y),.106,vent,TIME);
			float houle=houle_prairie(pied,TIME);
			biais+=vec2(.069,.023)*vent*houle*(.517+.791*pre.y);
			biais+=pas*.236*(pied-marcheur.xz);
			biais*=avance*avance*densite;
			local*=min(1.,densite*2.7);
			float appui=pied_flore(pied+local);
			VERTEX.xz=decalage+local+biais;
			VERTEX.y=appui-origine.y+hauteur-.017-min(.26*hauteur,length(biais)*.293);
			monde=origine+VERTEX;
			vec2 n=tour*NORMAL.xz;
			NORMAL=normalize(vec3(n.x*.344,.951,n.y*.344));
			vec3 gamme=mix(vec3(.559,.766,.917),vec3(1.231,1.135,.732),energie);
			gamme+=biome.x*vec3(.356,.079,-.198)+biome.y*vec3(-.174,-.154,.349);
			gamme+=biome.z*vec3(-.11,-.053,.066)+biome.w*vec3(-.11,-.08,.214);
			gamme+=tons_flore(pres,pre)*(.37+.634*prairie);
			vec2 sous_bois=(pied-vec2(2854.,-3918.))/vec2(98.,212.);
			float ronce=1.-smoothstep(.057,.989,dot(sous_bois,sous_bois));
			gamme*=mix(vec3(1.),mix(vec3(.43,.841,1.414),vec3(.614,1.387,1.537),trouee),ronce);
			eclat+=.085*ronce*trouee*avance;
			gamme*=mix(vec3(1.),mix(vec3(.559,.853,1.237),vec3(.959,1.063,.814),trouee),max(taillis,.78*clairiere));
			if (famille==0) gamme*=mix(vec3(1.),vec3(.817,.937,.984),sous_couvert);
			if (famille==1 && round(UV2.x)==10.) gamme*=1.-.482*sous_couvert;
			teinte=COLOR.rgb*gamme*(.498+.651*avance)*(.813+.358*germe);
			teinte*=vec3(1.+.117*houle*vent,1.+.051*houle*vent,1.);
			teinte=couchant_prairie(pied,teinte,soir,prairie*(.272+.448*avance+.479*pre.y));
			if (famille>=3 && round(UV2.x)==47.) {
				vec3 petale=teinte_petales(pied,germe,pres,biome);
				vec3 clair=mix(vec3(.334,.532,.938),vec3(.994,.983,.878),smoothstep(.415,.772,pre.y+.217*energie));
				clair=mix(clair,vec3(1.,.865,.537),.763*biome.x);
				teinte=COLOR.rgb*mix(petale,clair,taillis)*(.946+.217*energie);
				eclat=.117;
			}
		}
	}
}

void fragment() {
	NORMAL*=FRONT_FACING?1.:-1.;
	float nervure=brin_fin?(1.-smoothstep(.0,.121,abs(UV.x-.5))):.0;
	ALBEDO=teinte*mix(vec3(1.),vec3(1.194,.953,.783),soir)*(.985+.187*nervure);
	EMISSION=teinte*eclat;
	BACKLIGHT=teinte*.338;
	ROUGHNESS=.929;
	FOG=air_du_plateau(monde,CAMERA_POSITION_WORLD);
}
