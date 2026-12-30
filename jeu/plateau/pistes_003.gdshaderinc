uniform sampler2D chemins : filter_linear,repeat_disable;
uniform sampler2D adresses : filter_nearest,repeat_disable;
uniform vec4 emprise;
uniform float pas_tuile;

float voie(vec2 p) {
	vec2 pixel=(p-emprise.xy)*2.;
	if(any(lessThan(pixel,vec2(0.))) || any(greaterThanEqual(pixel,emprise.zw*2.))) return 4.;
	vec2 bloc=floor(pixel/pas_tuile);
	vec2 origine=floor(texelFetch(adresses,ivec2(bloc),0).rg*255.+.5);
	if(origine.x+origine.y<.5) return 4.;
	vec2 local=origine*(pas_tuile+2.)+(pixel-bloc*pas_tuile)+1.;
	return textureLod(chemins,local/vec2(textureSize(chemins,0)),0.).r*3.984375;
}
