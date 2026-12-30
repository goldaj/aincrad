shader_type spatial;
render_mode diffuse_burley, specular_schlick_ggx;
#include "res://rendu/matiere.gdshaderinc"
uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
#include "res://plateau/pistes_003.gdshaderinc"
uniform float soir;
varying vec3 monde;

void vertex() {
	monde = (MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
}

void fragment() {
	vec2 p=monde.xz;
	if(dot(p,p)>4920.*4920.) discard;
	vec3 n=normalize(mat3(INV_VIEW_MATRIX)*NORMAL);
	vec2 dx=dFdx(p),dy=dFdy(p);
	float distance_oeil=length(VERTEX);
	float veine=texture(bruit,p*.014).r;
	float ep=texture(bruit,p*.068).r;
	float sable=texture(bruit,p*.677).r;
	float mousse=texture(bruit,p*.31+ep*.14).r;
	float foret=smoothstep(-1350.,1400.,p.y);
	float talus=1.-smoothstep(.72,.961,n.y+.18*(ep-.5));
	float pas=max(length(dx),length(dy));
	float proche=1.-smoothstep(.046,.45,pas);
	float a=voie(p)+.193*(mousse-.5)+.19*(ep-.5);
	float bord=1.-smoothstep(.86,1.1+min(.42,pas),a);
	float rive=1.-smoothstep(1.71,3.54,monde.y+.65*(veine-.5));
	float rayon=length(p-vec2(780.,1840.));
	float ville=1.-smoothstep(61.,77.,rayon);
	float bourg=1.-smoothstep(116.,168.,length(p-vec2(-1420.,-3020.)));
	float village=1.-smoothstep(76.,107.,length(p-vec2(-2580.,1160.)));
	float halle=1.-smoothstep(13.,24.,length(p-vec2(2096.,2920.)));
	float dessus=1.-smoothstep(129.,136.,length(p-vec2(-1080.,-4140.)));
	float marche=1.-smoothstep(14.,21.,length(p-vec2(-2580.,1160.))+2.7*(mousse-.5));
	float seuil=1.-smoothstep(25.,33.,length(p-vec2(-1420.,-3020.))+1.9*(veine-.5));
	float dalle=max(max(max(marche,seuil),halle),dessus);
	float place=max(ville,dalle);
	float pierre=max(smoothstep(3290.,3900.,p.y)*foret,max(bourg,village));
	float piste=max(bord,place);
	Surface sol=scan(13.,p*.272,dx*.272,dy*.272);
	Surface argile=scan(11.,p*.245,dx*.245,dy*.245);
	Surface herbe=scan(12.,p*.343,dx*.343,dy*.343);
	float sec=smoothstep(.22,.74,.36*veine+.59*ep+.17*sable-.083*foret);
	vec3 feuillage=mix(vec3(.151,.257,.076),vec3(.362,.44,.121),sec);
	feuillage*=mix(vec3(1.12,1.,1.1),vec3(.79,1.,.817),foret);
	vec3 humus=sol.albedo*vec3(.85,.89,.73)+vec3(.036,.054,.031);
	float litiere=smoothstep(.52,.837,.4*veine+.34*mousse+.32*sable+.066*foret);
	vec3 ton=mix(feuillage*(.49+2.55*dot(herbe.albedo,vec3(.23,.61,.16))),humus,litiere);
	vec2 pente=mix(herbe.pente,sol.pente,litiere);
	float ao=mix(herbe.cavite,sol.cavite,litiere);
	if(talus+rive>.001) {
		vec2 uv=abs(n.x)>abs(n.z)?monde.zy:monde.xy;
		if(rive>.52) uv=p;
		Surface roche=scan(7.,uv*.116,dFdx(uv)*.116,dFdy(uv)*.116);
		float k=max(rive,talus);
		vec3 gres=mix(vec3(.204,.202,.171),vec3(.458,.396,.319),rive);
		ton=mix(ton,gres*(.291+2.94*roche.albedo)*(.71+.51*ep),k);
		pente=mix(pente,roche.pente,k);
	}
	if(piste>.001) {
		float usure=smoothstep(.267,.716,abs(a-.55)*1.87+.34*ep);
		vec3 route=mix(vec3(.518,.367,.221),vec3(.354,.234,.131),.67*usure+.21*veine);
		route*=.53+1.79*argile.albedo+.23*sable;
		float pave=max(pierre*bord,dalle*(1.-halle));
		if(pave>.001) {
			vec2 joint=p/vec2(1.13,.685);
			joint.x+=.5*mod(floor(joint.y),2.);
			vec2 d=(.5-abs(fract(joint)-.5))*vec2(1.13,.685);
			float fissure=min(d.x,d.y);
			float filet=smoothstep(.012,.049,fissure+.052*(mousse-.5));
			float teinte=fract(sin(dot(floor(joint),vec2(2.49,8.35)))*732.28);
			vec3 pierre_ton=mix(vec3(.31,.329,.285),vec3(.575,.533,.427),teinte);
			pierre_ton*=mix(.96,(.41+.64*filet),proche)*(.68+.62*mousse);
			route=mix(route,pierre_ton,pave);
			argile.pente+=proche*(1.-filet)*sign(fract(joint)-.5)*.331;
		}
		if(ville>.01) {
			// Les lattes suivent le parcours central et les cernes du portail.
			vec2 bois=p-vec2(780.,1840.);
			float j=bois.y/.304;
			float k=floor(j);
			float couture=1.-smoothstep(.006,.026,min(fract(j),1.-fract(j)));
			float fil=texture(bruit,bois*vec2(.036,1.8)).r;
			float planche=fract(sin(k*79.42)*39.385);
			vec3 miel=vec3(.49,.252,.108)*(.524+.518*fil+.367*planche);
			miel*=1.-.739*couture*proche;
			miel=mix(miel,vec3(.143,.267,.209),1.-smoothstep(.026,.13,abs(rayon-8.8)));
			route=mix(route,miel,ville);
		}
		ton=mix(ton,route,piste);
		pente=mix(pente,argile.pente,piste);
		ao=mix(ao,argile.cavite,piste);
	}
	// Taches de lumière en sous-bois. Les vraies ombres sont portées par les cimes.
	float sous_bois=smoothstep(.37,.79,.59*veine+.46*ep);
	ton*=mix(vec3(.641,.807,.788),vec3(1.199,1.1,.863),sous_bois*foret);
	ALBEDO=ton;
	NORMAL=normalize(NORMAL+mat3(VIEW_MATRIX)*vec3(pente.x,0.,pente.y)*.531);
	ROUGHNESS=mix(.886,.414,max(ville,rive*.76));
	AO=.47+.53*ao;
}
