shader_type canvas_item;
void fragment() {
	vec4 c = texture(TEXTURE,UV);
	vec3 base = vec3(.51,.664,.445);
	base = mix(base,vec3(.868,.662,.346),c.a);
	base = mix(base,vec3(.363,.513,.374),c.b*.5);
	base = mix(base,vec3(.927,.86,.608),smoothstep(.15,.83,c.r));
	COLOR = vec4(base,1.0);
}
