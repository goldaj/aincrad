shader_type spatial;
render_mode cull_back, world_vertex_coords, specular_disabled;
#include "res://rendu/vent.gdshaderinc"
uniform float vent = 1.;
uniform float soir = 0.;
varying flat float petale;
varying flat float feuille;
varying float sommet;
void vertex() {
	// Un pied et sa couleur restent liés. Les attaches des roses grimpantes bougent à peine.
	vec3 axe = VERTEX - MODEL_MATRIX[3].xyz;
	sommet = smoothstep(.0, .66, axe.y);
	petale = step(46.5,UV2.x);
	feuille = step(45.5,UV2.x);
	COLOR.rgb *= mix(vec3(1.), INSTANCE_CUSTOM.rgb, petale);
	float vent_local = sommet*(.037 + .071*INSTANCE_CUSTOM.w);
	VERTEX.xz += oscillation(VERTEX,vent_local,vent,TIME);
}
void fragment() {
	vec3 haut = mat3(VIEW_MATRIX)*vec3(.0,1.,.0);
	NORMAL = normalize(haut*.62+NORMAL*(FRONT_FACING ? .693 : -.693));
	vec3 ton=COLOR.rgb * mix(.554,1.,max(sommet,petale));
	if (feuille>.5) {
		float x=abs(2.*UV.x-1.);
		float y=UV.y;
		float veinule=abs(fract(y*6.41-.738*x+.081*sin(9.*y))-.5);
		float creux=1.-smoothstep(.0,.13,veinule);
		float axe=1.-smoothstep(.014,.081,x);
		float gradient=smoothstep(.04,.986,y);
		ton*=.855+.152*gradient+.149*x;
		if(petale>.5) {
			ton*=.95+.154*sin(19.*x+1.847*y)+.147*axe+.062*creux;
			ton=mix(ton,vec3(.895,.317,.057),.642*(1.-smoothstep(.093,.333,y)));
		} else ton*=.942+.394*axe+.263*creux;
	}
	ALBEDO=ton;
	EMISSION=ton*(.143+.128*petale)*(1.-.783*soir);
	ROUGHNESS=.78;
}
void light() {
	float diffus=.25+.813*max(.0,dot(NORMAL,LIGHT));
	float voile=pow(max(.0,dot(-LIGHT,VIEW)),3.);
	diffus+=.521*voile;
	DIFFUSE_LIGHT+=LIGHT_COLOR*(diffus*ATTENUATION/PI);
}
