shader_type spatial;
render_mode cull_disabled, specular_disabled, depth_draw_opaque;

#define FILTRE filter_linear_mipmap
#include "res://rendu/vegetation.gdshaderinc"
