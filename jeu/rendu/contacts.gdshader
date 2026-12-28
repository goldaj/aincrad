shader_type spatial;
render_mode cull_disabled, depth_draw_never, shadows_disabled, unshaded;

void fragment() {
	vec2 debut = clamp(COLOR.gb, vec2(.01), vec2(.998));
	vec2 bord = smoothstep(debut,vec2(1.),abs(UV*2.-1.));
	ALBEDO = vec3(.022,.008,.006);
	ALPHA = COLOR.r*(1.-bord.x)*(1.-bord.y);
}
