shader_type spatial;
render_mode diffuse_burley, specular_schlick_ggx;
// La ville et les chemins proviennent des deux masques du terrain de marche.
// Le disque du 006 reste le profil par défaut des scènes déjà enregistrées.
uniform float rayon_sol=4800.;
uniform int plateau=6;
#include "res://rendu/matiere.gdshaderinc"
#include "res://rendu/air.gdshaderinc"
uniform sampler2D bruit : repeat_enable, filter_linear_mipmap;
varying vec3 monde;
varying vec3 normale;

void vertex() {
	monde=VERTEX;
	normale=NORMAL;
}

void fragment() {
	vec2 p=monde.xz;
	if (dot(p,p)>rayon_sol*rayon_sol) discard;
	vec3 face=normalize(normale);
	vec2 pente=p+monde.y*vec2(.309,.476);
	float distance_oeil=length(monde-CAMERA_POSITION_WORLD);
	float large=texture(bruit,pente*.0037).r;
	float feuille=texture(bruit,pente*.063).r;
	float boue=texture(bruit,pente*.243).r;
	float grain=texture(bruit,pente*1.713).r;
	float poussiere=texture(bruit,pente*.957).r;
	float bord=UV.x+.432*grain+.39*feuille+.24*boue-.53;
	float voie=1.-smoothstep(-.43,.22,bord);
	float ralenti=smoothstep(.02,.71,UV.y);
	float pente_roche=smoothstep(.026,.248,1.-face.y+.055*(feuille-.54));
	float mixte=.33*large+.4*feuille+.27*boue;
	vec2 fond=pente*.289;
	vec2 chemin=p*.257;
	vec2 dx=dFdx(fond);
	vec2 dy=dFdy(fond);
	vec2 cx=dFdx(chemin);
	vec2 cy=dFdy(chemin);
	if(distance_oeil<15. && qualite>=2) {
		vec3 oeil=normalize(CAMERA_POSITION_WORLD-monde);
		vec2 regard=oeil.xz/max(.38,oeil.y);
		fond=creuser(12.,fond,dx,dy,regard,.012);
		chemin=creuser(9.,chemin,cx,cy,regard,.014);
	}
	Surface base=scan(12.,fond,dx,dy);
	Surface route=scan(9.,chemin,cx,cy);
	Surface banc=scan(7.,pente*.174,dx*.602,dy*.602);
	Surface sol=transition(base,banc,pente_roche);
	float angle=atan(p.y,p.x)+(large-.5)*.177;
	float ouest=1.-smoothstep(-.09,.153,p.x*.001);
	float marais=ouest*smoothstep(-.65,.85,p.y*.001);
	float sable=smoothstep(-.49,-.13,angle)*(1.-smoothstep(.75,1.14,angle));
	float lande=ouest*(1.-marais);
	float lisiere=1.-smoothstep(3.,16.,bord);
	vec3 couvert=mix(vec3(.036,.103,.057),vec3(.243,.363,.073),smoothstep(.29,.764,mixte));
	couvert=mix(couvert,vec3(.36,.389,.137),.49*large*lisiere);
	couvert=mix(couvert,vec3(.395,.224,.111),lande*.9);
	couvert=mix(couvert,vec3(.107,.164,.088),marais);
	couvert=mix(couvert,vec3(.639,.382,.18),sable);
	vec3 roche=mix(vec3(.22,.235,.259),vec3(.412,.224,.128),lande);
	if(plateau==7) {
		// Prairies couchées par le vent, grève claire au sud et lapiaz de l'ouest.
		vec2 unite=vec2(.694,.72);
		float strie=sin(dot(p,unite)*.473+large*5.+feuille*2.);
		float vent=smoothstep(.183,.79,mixte+strie*.028);
		float crete=1.-smoothstep(-3590.,-2090.,p.x+155.*large);
		float estran=smoothstep(3120.,3720.,p.y)*(1.-smoothstep(2.6,6.3,monde.y));
		float sel=smoothstep(2080.,2310.,p.x)*smoothstep(2690.,3390.,p.y);
		float vasiere=1.-smoothstep(.59,1.43,monde.y+.21*grain);
		sable=max(estran,sel);
		couvert=mix(vec3(.042,.126,.041),vec3(.377,.469,.118),vent);
		couvert=mix(couvert,vec3(.138,.266,.134),smoothstep(.41,.84,large)*.68);
		couvert=mix(couvert,mix(vec3(.209,.162,.13),vec3(.595,.536,.338),mixte),crete);
		couvert=mix(couvert,vec3(.182,.196,.083),vasiere);
		couvert=mix(couvert,mix(vec3(.753,.559,.279),vec3(.901,.892,.728),sel)*(.65+.35*(1.-vasiere)),sable);
		roche=mix(vec3(.227,.234,.205),vec3(.551,.491,.397),crete);
	}
	// Le lac annulaire sépare les charmes du domaine et les prés de Friben.
	if(plateau==8) {
		float ecorce=smoothstep(.22,.81,large*.34+mixte*.66);
		float herbage=smoothstep(3580.,4140.,p.y+large*181.)*(1.-smoothstep(-1430.,-840.,p.x));
		float humide=1.-smoothstep(.59,3.8,monde.y+grain*.42);
		float jardins=1.-smoothstep(1270.,2880.,length(p));
		couvert=mix(vec3(.029,.092,.057),vec3(.211,.38,.122),ecorce);
		couvert=mix(couvert,vec3(.108,.262,.111),.46*jardins);
		couvert=mix(couvert,mix(vec3(.184,.263,.052),vec3(.49,.53,.127),ecorce),herbage);
		couvert=mix(couvert,mix(vec3(.107,.124,.091),vec3(.325,.319,.189),mixte),humide);
		roche=mix(vec3(.149,.176,.208),vec3(.363,.423,.46),mixte);
		sable=0.;
	}
	vec3 terre=mix(couvert,roche,pente_roche)*(.452+sol.albedo*2.37);
	float flou=clamp(max(fwidth(p.x),fwidth(p.y)),.001,.4);
	vec2 dalle=p*2.5;
	vec2 grille=abs(fract(dalle)-.5);
	float joint=smoothstep(.449-flou*.95,.499,max(grille.x,grille.y))*(1.-smoothstep(.057,.357,flou));
	float teinte=fract(52.982*fract(dot(floor(dalle),vec2(.06711056,.00583715))));
	vec3 ville=mix(vec3(.157,.166,.201),vec3(.324,.338,.365),mixte);
	ville*=.79+teinte*.33*(1.-smoothstep(.064,.31,flou))-.298*joint;
	terre=mix(terre,ville*(.69+.99*route.albedo),ralenti*.92);
	vec3 pierrier=mix(vec3(.27,.172,.122),vec3(.577,.462,.269),mixte);
	if(plateau==7) {
		pierrier=mix(vec3(.369,.238,.132),vec3(.645,.506,.273),mixte);
		pierrier=mix(pierrier,terre,.26+.36*sable);
	}
	if(plateau==8) pierrier=mix(vec3(.177,.133,.079),vec3(.484,.402,.294),mixte);
	vec3 ruban=mix(pierrier,ville*1.12,ralenti);
	float rive=abs(UV.x+.27+.027*(grain-.5));
	float filet=1.-smoothstep(.052,.182+flou,rive);
	float cailloux=smoothstep(.35,.68,.621*poussiere+.379*grain);
	ruban*=.865+.241*cailloux+.166*(feuille-.5);
	ruban*=1.-.21*smoothstep(-1.25,-.13,bord);
	ruban+=filet*vec3(.164,.16,.118)*(.3+.59*boue)*(1.-sable);
	terre*=1.-.25*lisiere*(1.-voie);
	terre=mix(terre,ruban*(.55+route.albedo*1.523),voie);
	sol=transition(sol,route,max(voie,.64*ralenti));
	vec3 relief=vec3(sol.pente.x,0.,sol.pente.y)*.803;
	ALBEDO=terre;
	NORMAL=normalize(mat3(VIEW_MATRIX)*(face+relief-face*dot(face,relief)));
	ROUGHNESS=clamp(sol.rugosite+.091-.196*ralenti,.35,.974);
	AO=clamp(.24+.76*sol.cavite-.27*joint*ralenti,.16,1.);
	vec4 air=air_du_plateau(monde,CAMERA_POSITION_WORLD);
	float nappe=(1.-smoothstep(7.,38.,monde.y))*(1.-smoothstep(621.,814.,length(monde.xz)));
	if(plateau==7) nappe*=.27;
	if(plateau==8) nappe*=.43;
	nappe*=1.-smoothstep(42.,292.,CAMERA_POSITION_WORLD.y);
	nappe*=smoothstep(183.,855.,distance(CAMERA_POSITION_WORLD,monde));
	FOG=mix(air,vec4(mix(vec3(.695,.825,.858),vec3(.881,.499,.311),soir),.932),nappe);
}
