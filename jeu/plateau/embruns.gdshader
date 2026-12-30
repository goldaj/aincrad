shader_type spatial;
render_mode unshaded, cull_disabled, depth_draw_never;
// Volutes fixes dans la scène et visibles de biais. L'atténuation au contact
// adoucit l'intersection entre les embruns et la paroi.
uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
uniform sampler2D profondeur : hint_depth_texture,filter_nearest,repeat_disable;
uniform float soir;
varying vec3 monde;
varying float largeur;
void vertex() {
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	largeur=length(MODEL_MATRIX[0].xyz);
}
void fragment() {
	float t=TIME;
	vec2 p=2.*(UV-.5);
	vec2 vol=(monde.xz+monde.y*vec2(.611,.416))/max(largeur,.1);
	float a=texture(bruit,vol*.612+vec2(.019,.032)*t).r;
	float b=texture(bruit,vol*1.61+vec2(-.047,.063)*t).r;
	float sommet=smoothstep(8.,13.,largeur);
	float densite=1.-smoothstep(.113,1.01,length(p)+.21*(.71-b)+.38*(.41-a));
	float z=textureLod(profondeur,SCREEN_UV,.0).x;
	vec4 q=INV_PROJECTION_MATRIX*vec4(2.*SCREEN_UV-1.,z,1.);
	float ecart=VERTEX.z-q.z/q.w;
	densite*=smoothstep(.0,largeur*.33,ecart)*smoothstep(.0,1.3,-VERTEX.z);
	ALBEDO=mix(vec3(.676,.861,.969),vec3(.616,.497,.611),soir);
	float drap=1.-smoothstep(8.,23.,length(VERTEX));
	float voile=1.-.53*drap;
	ALPHA=densite*(.059+.145*a+.219*b)*(.819-.155*sommet)*voile;
}
