shader_type spatial;
// Opt-in local rigid decoration only. No global shader changes, no screen access.
render_mode blend_mix, depth_draw_opaque, cull_back;
uniform vec4 tint : source_color = vec4(0.78, 0.88, 0.95, 1.0);
uniform float alpha_face : hint_range(0.0,1.0) = 0.18;
uniform float alpha_edge : hint_range(0.0,1.0) = 0.72;
void fragment() {
    float fresnel = pow(1.0 - clamp(abs(dot(normalize(NORMAL), normalize(VIEW))), 0.0, 1.0), 5.0);
    ALBEDO = COLOR.rgb * tint.rgb;
    ROUGHNESS = 0.2;
    METALLIC = 0.0;
    ALPHA = mix(alpha_face, alpha_edge, fresnel);
}
