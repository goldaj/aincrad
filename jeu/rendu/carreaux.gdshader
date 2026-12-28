shader_type spatial;
render_mode cull_disabled, depth_draw_never, shadows_disabled, unshaded;

// Seule la pellicule de verre est translucide. Les deux côtés des
// petits-bois laissent voir la pièce ou la rue qui est vraiment derrière.
void fragment() {
	float biais = 1. - abs(dot(VIEW, NORMAL));
	float reflet = pow(clamp(biais,0.,1.), 3.);
	ALBEDO = vec3(.32,.54,.67);
	ALPHA = .059 + .335 * reflet;
}
