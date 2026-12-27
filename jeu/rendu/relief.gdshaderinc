// Même découpe triangulaire que la collision, quelle que soit la pente.
uniform sampler2D hauteurs : filter_nearest, repeat_disable;
uniform float pas=10.;
uniform sampler2D terroir : filter_nearest, repeat_disable;
uniform float intervalle=.3125;
float triangle_sol(vec2 st, sampler2D terrain, float maille) {
	float n=float(textureSize(terrain,0).x);
	vec2 uv=st/maille+(n-1.)*.5;
	vec2 f=fract(uv);
	ivec2 a=ivec2(clamp(floor(uv),vec2(0.),vec2(n-2.)));
	float b = texelFetch(terrain,a+ivec2(1,0),0).r;
	float c = texelFetch(terrain,a+ivec2(0,1),0).r;
	if (f.x+f.y<1.) {
		float h = texelFetch(terrain,a,0).r;
		return h+(b-h)*f.x+(c-h)*f.y;
	}
	float h = texelFetch(terrain,a+ivec2(1,1),0).r;
	return h+(c-h)*(1.-f.x)+(b-h)*(1.-f.y);
}


float relief(vec2 st) {
	float demi=intervalle*float(textureSize(terroir,0).x-1)*.5;
	if(max(abs(st.x),abs(st.y))<demi) return triangle_sol(st,terroir,intervalle);
	return triangle_sol(st,hauteurs,pas);
}
