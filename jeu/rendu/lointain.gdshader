shader_type spatial;
render_mode unshaded, cull_disabled, fog_disabled;
uniform float soir = 0.0;
varying vec3 monde;
void vertex() {
	monde = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
}
void fragment() {
	float brume = 0.116 + 0.77*smoothstep(806.0,2000.0,distance(CAMERA_POSITION_WORLD,monde));
	vec3 teint = mix(COLOR.rgb, COLOR.rgb*vec3(1.18,0.71,0.535),soir);
	ALBEDO = mix(teint,mix(vec3(.54,.845,.87),vec3(.883,.435,.249),soir),brume);
}
