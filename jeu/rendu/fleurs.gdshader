shader_type spatial;
render_mode cull_disabled, world_vertex_coords, specular_disabled;
#include "res://rendu/vent.gdshaderinc"
uniform float vent = 1.;
uniform float soir = 0.;
varying float petale;
varying float sommet;
void vertex() {
	// Un pied et sa couleur restent liés. Les attaches des roses grimpantes bougent à peine.
	vec3 axe = VERTEX - MODEL_MATRIX[3].xyz;
	sommet = smoothstep(.0, .66, axe.y);
	petale = step(.5,UV2.x);
	COLOR.rgb *= mix(vec3(1.), INSTANCE_CUSTOM.rgb, petale);
	float vent_local = sommet*(.037 + .071*INSTANCE_CUSTOM.w);
	VERTEX.xz += oscillation(VERTEX,vent_local,vent,TIME);
}
void fragment() {
	vec3 haut = mat3(VIEW_MATRIX)*vec3(.0,1.,.0);
	NORMAL = normalize(haut*.62+NORMAL*(FRONT_FACING ? .693 : -.693));
	vec3 ton=COLOR.rgb * mix(.554,1.,max(sommet,petale));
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
