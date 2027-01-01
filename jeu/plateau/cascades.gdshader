shader_type spatial;
render_mode unshaded, cull_disabled, depth_draw_never;
// Les fils extérieurs tombent avec le ruban mais le bord se dissout
// progressivement. Le remous des galets conserve une pulsation indépendante.
uniform sampler2D bruit : repeat_enable,filter_linear_mipmap;
uniform float soir;
uniform float vent=1.;
uniform bool bassin=false;
varying vec3 monde;
varying float hauteur;
void vertex() {
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	hauteur=length(MODEL_MATRIX[1].xyz);
	if(!bassin) {
		VERTEX.xz+=.027*vent*vec2(sin(TIME*1.65+monde.y*.52),cos(monde.y*.43-TIME*1.308));
	}
}
void fragment() {
	float t=TIME;
	float y=UV.y*hauteur;
	float x=UV.x;
	float alpha;
	vec3 couleur;
	if(!bassin) {
		float angle=(x-.5)*2.;
		float deroulement=sqrt(max(.0,y)+.276)*1.63-t*2.39;
		vec2 st=vec2(x*1.21,deroulement*.167);
		float a=texture(bruit,st*vec2(1.12,.54)).r;
		float b=texture(bruit,st*vec2(4.5,2.73)+.028*t).r;
		float c=texture(bruit,st*vec2(2.62,.26)+vec2(.012*t,.0)).r;
		float filet=texture(bruit,st*vec2(11.9,.406)+vec2(.007*t,.031*t)).r;
		float tresse=texture(bruit,st*vec2(7.21,1.34)+vec2(.038*c,-.051*t)).r;
		float eclair=smoothstep(.594,.797,filet*.62+.48*tresse);
		float intensite=smoothstep(.253,.823,.273*a+.376*b+.295*c+.14*filet)+eclair*.36;
		couleur=mix(vec3(.176,.448,.671),vec3(.873,1.064,1.181),intensite);
		alpha=(.153+.673*intensite+.207*eclair)*(.65+.35*smoothstep(3.,11.,length(VERTEX)))*(1.-smoothstep(.424,1.12,abs(angle)+.406*(.5-c)+.294*(.5-b)+.34*(.5-filet)));
	} else {
		// Les remous adhèrent au dessus du plan d'eau. Sous les vasques
		// en surplomb, seule la brumisation passe devant la chute aval.
		if(CAMERA_POSITION_WORLD.y<monde.y-.072) discard;
		vec2 p=UV*2.-1.;
		float d=length(p);
		float a=texture(bruit,p*.656-t*.068).r;
		float b=texture(bruit,p*3.478+d*.36-t*.32).r;
		float vagues=sin(d*34.-t*3.+a*6.37);
		float f=smoothstep(.312,.717,.58*a+.57*b+vagues*.097);
		couleur=mix(vec3(.134,.632,.779),vec3(.87,1.,1.087),.66*f+.344);
		alpha=(1.-smoothstep(.184,.96,d+.46*(.5-b)))*(.245+.744*f)*(.47+.51*abs(vagues));
	}
	ALBEDO=couleur*(1.-.654*soir);
	ALPHA=clamp(alpha,.0,1.);
}
