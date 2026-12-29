shader_type spatial;
render_mode cull_disabled, specular_schlick_ggx;

// Le temps de chute est inscrit dans le maillage. Le vent n'en change
// pas la vitesse. Les rides du gour, elles, suivent les rafales.
uniform sampler2D bruit : repeat_enable, filter_linear_mipmap;
uniform int mode_eau=0;
uniform float soir=0.;
uniform float vent=1.;
varying vec3 site;

void vertex() {
	site=VERTEX;
	if (mode_eau==2) {
		float vague=sin(TIME*4.3+VERTEX.x*8.+VERTEX.z*.77);
		VERTEX.y+=vague*.068;
		VERTEX.z+=.048*sin(3.1*TIME+VERTEX.x*2.7);
	}
}

void fragment() {
	vec3 eau;
	float mousse;
	if (mode_eau==0) {
		vec2 p=site.xz;
		float t=TIME*(.27+.73*vent);
		float bord=smoothstep(.72,.993,UV.x+.007*UV.y);
		float lent=texture(bruit,p*.069+vec2(.022,-.016)*t).r;
		vec2 rides=vec2(texture(bruit,p*.137+vec2(.039,.011)*t+.12*lent).r,
			texture(bruit,p.yx*.181+vec2(.021,-.08)*t-.09*lent).r);
		vec3 n=normalize(vec3((rides.x-.5)*.37,1.,(rides.y-.5)*.27));
		NORMAL=normalize(mat3(VIEW_MATRIX)*n);
		vec3 dir=normalize(mat3(INV_VIEW_MATRIX)*VIEW);
		float reflet=pow(1.-clamp(dot(n,dir),0.,1.),3.);
		float veines=sin(21.*rides.x+15.*rides.y+12.*lent);
		vec3 fond=mix(vec3(.004,.085,.139),vec3(.027,.332,.261),lent);
		fond+=vec3(.038,.145,.12)*smoothstep(.75,1.,veines)*(1.-reflet);
		eau=mix(fond,vec3(.339,.682,.556),bord*.87);
		eau=mix(eau,vec3(.33,.664,.746),.041+.276*reflet);
		float bouillon=1.-smoothstep(.5,3.8,abs(site.z-6109.7)+max(0.,abs(site.x-3886.)-8.));
		mousse=max(bord*.38,bouillon)*smoothstep(.28,.65,rides.y+.14*veines);
	} else if (mode_eau==1) {
		// L’atelier compense déjà l’inversion glTF. Le premier sommet
		// porte t=0 et l’abscisse temporelle croît vers le bassin.
		float delta=UV.y-TIME;
		vec2 filet=vec2(site.x*.41+UV.x*.073,delta*.45);
		float ruban=texture(bruit,filet).r;
		float reflet=texture(bruit,vec2(filet.x*2.17,delta*.83)+ruban*.26).r;
		float lisere=1.-smoothstep(.015,.23,min(UV.x,1.-UV.x));
		mousse=smoothstep(.535,.888,.51*ruban+.56*reflet+.23*lisere);
		eau=mix(vec3(.026,.201,.259),vec3(.372,.781,.74),ruban);
	} else if (mode_eau==3) {
		// 0,4 unité de V par mètre, de la grotte vers le jardin.
		// Le gravier reste fixe quand le courant accélère.
		vec2 rive=site.xz;
		float limon=texture(bruit,rive*.169).r;
		float galets=texture(bruit,rive*.76).r;
		float roche=texture(bruit,rive*1.63).r;
		float t=UV.x*2.-1.;
		float coude=abs(t+.17*(limon-.5)+.055*sin(2.83*UV.y));
		float eau_basse=smoothstep(.57,1.08,coude+.39*(galets-.5));
		float sec=smoothstep(.85,1.04,coude+.44*(limon-.43)+.237*(galets-.5));
		// Deux trains décalés d'une demi-période. Le fil s'étire
		// au centre et contourne les galets avant de se reformer.
		float phase=fract(.59*TIME+.48*limon);
		float phase_b=fract(phase+.5);
		vec2 flux=vec2(.093*(galets-.5),.227+.64*(1.-eau_basse));
		vec2 coord=vec2(UV.x*1.37,UV.y*.596)+vec2(.174*limon,.054*galets);
		vec2 a=coord-flux*phase;
		vec2 b=coord-flux*phase_b+vec2(.37,.191);
		float k=abs(2.*phase-1.);
		float remous=mix(texture(bruit,a).r,texture(bruit,b).r,k);
		float fins=mix(texture(bruit,a*vec2(2.13,3.8)).r,texture(bruit,b*vec2(2.13,3.8)).r,k);
		float filet=sin((UV.x+.143*remous+.102*limon)*57.+.7*fins);
		float veine=smoothstep(.802,.989,filet)*smoothstep(.392,.717,remous);
		float ride=smoothstep(.433,.759,.47*remous+.53*fins);
		vec3 azur=mix(vec3(.006,.045,.073),vec3(.012,.263,.236),smoothstep(.21,.72,limon+.31*(galets-.5)));
		azur=mix(azur,vec3(.128,.509,.352),.64*eau_basse);
		vec3 gris=mix(vec3(.018,.034,.039),vec3(.139,.19,.143),galets)*(.56+.76*roche);
		vec3 n=normalize(mat3(INV_VIEW_MATRIX)*NORMAL);
		vec3 vers_oeil=normalize(mat3(INV_VIEW_MATRIX)*VIEW);
		n.xz+=vec2(.296*(fins-.5),.329*(remous-.5)+.034*filet)*(1.-sec);
		n=normalize(n);
		NORMAL=normalize(mat3(VIEW_MATRIX)*n);
		float reflet=pow(1.-clamp(dot(n,vers_oeil),0.,1.),3.);
		eau=mix(azur,vec3(.347,.738,.744),.039+.47*reflet+.14*ride);
		eau=mix(eau,gris,sec);
		float ecume=smoothstep(.49,.81,.41*galets+.48*fins+.13*eau_basse);
		mousse=clamp(.24*veine+.61*ecume+.31*ride*eau_basse+.27*smoothstep(.91,1.,ride),0.,1.)*(1.-sec);
	} else {
		mousse=.58+.31*texture(bruit,site.xy*.6-vec2(.13,.74)*TIME).r;
		eau=vec3(.23,.61,.58);
	}
	vec3 teinte=mix(eau,vec3(.663,.838,.862),mousse);
	ALBEDO=teinte;
	ROUGHNESS=mix(.19,.62,mousse);
	SPECULAR=.204;
	EMISSION=teinte*(.094+.097*mousse)*(1.-.56*soir);
}
