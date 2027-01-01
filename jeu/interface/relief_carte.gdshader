shader_type canvas_item;
render_mode unshaded;

// Les hauteurs interpolées sont celles des triangles du jeu.
// L'emprise seule ne suffit pas à décider de la présence d'eau.
uniform sampler2D sommets : filter_nearest, repeat_disable;
uniform float rayon;
uniform bool nappe=false;
uniform vec3 bords[4];
uniform float niveau;
varying vec2 xz;

void vertex() {
	vec3 p=texelFetch(sommets,ivec2(VERTEX_ID%256,VERTEX_ID/256),0).rgb;
	UV=vec2(p.y,VERTEX.y);
	xz=p.xz;
	VERTEX=xz;
}

float filet(float h, float intervalle, float empreinte) {
	float ecart=abs(fract(h/intervalle+.5)-.5)*intervalle;
	return (1.-smoothstep(.15,1.05,ecart/max(.0001,empreinte)))
		*smoothstep(.002,.012,empreinte)*(1.-smoothstep(.15,.43,empreinte/intervalle));
}

void fragment() {
	float h=UV.x;
	float ville=smoothstep(.02,.77,UV.y);
	float pas=max(length(dFdx(xz)),.001);
	vec2 pente=vec2(dFdx(h),dFdy(h))/pas;
	float dh=fwidth(h);
	float lumiere=dot(normalize(vec3(pente,1.)),normalize(vec3(.44,.55,.72)))-.715;
	float grain=fract(52.982*fract(dot(floor(xz*4.),vec2(.06711,.00584))))-.5;
	vec3 lande=mix(vec3(.415,.587,.466),vec3(.69,.75,.49),smoothstep(1.,23.,h));
	lande=mix(lande,vec3(.675,.709,.687),smoothstep(21.,64.,h));
	lande=mix(lande,vec3(.57,.61,.58),smoothstep(.38,1.32,length(pente)));
	float indicatrice=filet(h,10.,dh);
	float courbe=filet(h,2.,dh);
	vec3 sol=mix(lande,vec3(.79,.735,.594),ville);
	sol*=1.+.45*lumiere-.105*courbe-.12*indicatrice+.042*grain;
	if(nappe && h<niveau+.33) {
		vec3 q=vec3(xz,1.);
		float bord=min(min(dot(q,bords[0]),dot(q,bords[1])),min(dot(q,bords[2]),dot(q,bords[3])));
		if(bord>=0.) {
			float fond=niveau-h;
			vec3 eau=mix(vec3(.257,.683,.703),vec3(.069,.343,.468),smoothstep(0.,2.8,fond));
			eau+=vec3(.062,.092,.084)*filet(fond,.75,dh);
			sol=mix(sol,eau,smoothstep(-.01,.01,fond));
			sol=mix(sol,vec3(.88,.888,.73),.87*(1.-smoothstep(.008,.08+dh,abs(fond))));
		}
	}
	float r=length(xz);
	sol=mix(sol,vec3(.039,.133,.176),smoothstep(rayon-pas,rayon,r));
	COLOR=vec4(sol,1.);
}
