shader_type spatial;
render_mode unshaded, cull_back, blend_mix, depth_draw_never, fog_disabled;

uniform sampler2D bruit:filter_linear_mipmap,repeat_enable;
uniform int famille=0;
uniform float vent=1.;
uniform float soir=0.;
uniform float densite=1.;
varying float hauteur;
varying float graine;
varying vec3 pli;
varying float elan;

void vertex() {
	vec4 germe=INSTANCE_CUSTOM;
	graine=germe.x;
	float temps=TIME*(.758+.549*germe.z)+germe.x*93.317;
	pli=VERTEX;
	elan=1.;
	hauteur=0.;
	if (famille==0){
		float h=VERTEX.y+.5;
		float amplitude=.79+.19*sin(temps*8.-h*4.1)+.14*sin(9.3*temps+germe.y*83.);
		float vie=sin(temps*7.1-h*6.);
		float r=(.203+.137*germe.z)*(1.-h*.879)*amplitude;
		float sommet=clamp(.65-.697*germe.w+.074*vie,.197,.67);
		VERTEX.xz*=r;
		VERTEX.xz+=(h*h)*vec2(.064*sin(temps*6.01-h*7.2),.093*cos(temps*4.16-h*4.5));
		VERTEX.y=h*sommet*clamp(amplitude+.27*h,.36,1.052);
		hauteur=h;
		elan=amplitude;
	} else if(famille==1){
		float t=fract(temps*(.61+.818*germe.y));
		float r=.0038+germe.z*.005;
		VERTEX*=r*vec3(1.,2.74,1.);
		VERTEX.x+=.143*t*sin(11.*t+germe.x*9.);
		VERTEX.z-=(.274+2.35*germe.w)*t;
		VERTEX.y+=t*(1.807+.379*germe.y)-1.671*t*t;
		hauteur=t;
	} else {
		float t=fract(TIME*(.132+.072*germe.y)+germe.x*6.185);
		float rayon=.32+t*(1.683+.47*germe.z);
		VERTEX*=rayon;
		VERTEX.x+=t*t*(3.+.617*germe.x)*vent+t*.182*sin(14.*t+germe.z*6.551);
		VERTEX.y+=t*(3.52+1.061*germe.z);
		VERTEX.z+=.617*t*t*vent+.28*sin(7.*t+germe.x*6.)*t;
		hauteur=t;
	}
}

void fragment(){
	float h=hauteur;
	float bord=clamp(dot(NORMAL,VIEW),0.,1.);
	if (famille==0) {
		vec2 motif=pli.xz*.617+vec2(h*.379+graine,h*.461-TIME*.857);
		float n=texture(bruit,motif).r;
		float chaleur=clamp(1.11-h+.77*(n-.519)+.106*elan,.0,1.);
		vec3 rouge=vec3(2.14,.129,.006);
		vec3 or_feu=vec3(3.476,.778,.024);
		vec3 braise=mix(rouge,or_feu,smoothstep(.03,.81,chaleur));
		ALBEDO=mix(braise,vec3(3.959,2.573,.569),smoothstep(.704,1.,chaleur));
		ALPHA=clamp((.839-h*.593)*(.314+bord*.953)*smoothstep(.036,.391,chaleur)*densite,0.,.917);
	} else if (famille==1){
		ALBEDO=mix(vec3(5.,2.2,.378),vec3(2.62,.212,.018),h);
		ALPHA=smoothstep(.047,.124,h)*(1.-smoothstep(.572,.981,h));
	} else {
		float n=texture(bruit,pli.xy*.68+pli.zz*.434+vec2(graine,TIME*.034)).r;
		vec3 teinte=mix(vec3(.132,.129,.15),vec3(.785,.777,.727),smoothstep(.428,.738,n));
		ALBEDO=teinte*(.943-.461*soir);
		ALPHA=smoothstep(.053,.277,h)*(1.-smoothstep(.324,.988,h))*(.149+.22*n)*bord*bord*densite;
	}
}
