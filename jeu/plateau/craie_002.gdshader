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
		// L'axe V longe le courant du seuil haut vers le jardin.
		float talus=abs(2.*UV.x-1.);
		float s=UV.y-.53*TIME;
		vec2 ruban=vec2(UV.x*.38,s*.18);
		float reflets=texture(bruit,ruban+vec2(0.,.17*talus)).r;
		float remous=texture(bruit,vec2(.857*UV.x,s*.441-.042*TIME)+.19*reflets).r;
		eau=mix(vec3(.012,.087,.126),vec3(.148,.59,.56),.27*talus+.41*reflets+.22*remous);
		mousse=smoothstep(.57,.788,.49*reflets+.37*remous+.185*smoothstep(.72,.993,talus));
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
