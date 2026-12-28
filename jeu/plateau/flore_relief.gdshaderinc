// Marche et semis suivent les mêmes deux triangles, y compris au pied des racines.
uniform sampler2D plateau : filter_nearest, repeat_disable;
float pied_pente_flore(vec2 pos, out float gradient) {
	vec2 grille=clamp((pos+vec2(2240.,5280.))*.4,vec2(0.),vec2(4095.999));
	ivec2 case0=ivec2(grille);
	vec2 t=fract(grille);
	float ne=texelFetch(plateau,case0+ivec2(1,0),0).r;
	float so=texelFetch(plateau,case0+ivec2(0,1),0).r;
	if (t.x+t.y<=1.) {
		float no=texelFetch(plateau,case0,0).r;
		gradient=length(vec2(ne-no,so-no))*.4;
		return no+(ne-no)*t.x+(so-no)*t.y;
	}
	float se=texelFetch(plateau,case0+ivec2(1,1),0).r;
	gradient=length(vec2(ne-se,so-se))*.4;
	return se+(so-se)*(1.-t.x)+(ne-se)*(1.-t.y);
}

float pied_flore(vec2 pos) {
	float gradient;
	return pied_pente_flore(pos,gradient);
}
