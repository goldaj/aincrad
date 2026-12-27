shader_type sky;

uniform sampler2D bruit : filter_linear_mipmap, repeat_enable;
uniform sampler2D cumuls : source_color, filter_linear_mipmap, repeat_disable;
uniform vec3 soleil = vec3(-0.41,0.73,0.51);
uniform float soir = 0.0;

float relief(vec2 st) {
	return texture(bruit, st).r;
}

// Projection sphérique. Les masses peintes restent à l'infini pour les deux yeux.
vec4 banc(vec3 d, float hauteur, float tour, float leger) {
	float cadran = fract(tour) * 5.;
	float cote = floor(cadran);
	bool bas = cote == 1. || cote == 4. || leger > .5;
	bool est = cote == 2. || cote == 4. || leger > .5;
	vec2 origine = vec2(est ? .5 : .0,bas ? .567 : .0);
	float amplitude = bas ? .31 : (cote == 0. ? .762 : .583);
	float u = fract(cadran);
	if (cote == 3. || cote == 1.) u = 1.-u;
	float v = 1.-(hauteur-.046)/amplitude;
	if (leger > .5) v = 1.-(hauteur-.40-.16*cos(cote*7.))/.45;
	vec2 uv = vec2(u,v);
	vec2 taille = vec2(.5,bas ? .416 : .565);
	vec2 bord = smoothstep(vec2(.0),vec2(.047),min(uv,vec2(1.)-uv));
	vec4 pigment = textureLod(cumuls,origine+clamp(uv,vec2(.0),vec2(1.))*taille,.19);
	float lumiere = dot(pigment.rgb,vec3(.517,.337,.146));
	vec3 ombre = mix(vec3(.217,.444,.759),vec3(.397,.103,.155),soir);
	vec3 lin = mix(vec3(1.243,1.215,1.16),vec3(1.536,.807,.417),soir);
	vec3 teinte = mix(ombre,lin,smoothstep(.145,.931,lumiere));
	teinte *= .908+.142*pigment.rgb;
	return vec4(teinte,pigment.a*bord.x*bord.y);
}

void sky() {
	vec3 d = normalize(EYEDIR);
	float h = max(0.0, d.y);
	vec3 horizon = mix(vec3(0.611,0.901,0.93),vec3(1.033,0.516,0.198),soir);
	vec3 azur = mix(vec3(0.065,0.324,0.638),vec3(0.146,0.154,0.337),soir);
	float angle = max(0.0,dot(d,soleil));
	vec3 ciel = mix(horizon, azur, smoothstep(0.0,0.81,pow(h,0.68)));
	ciel += 0.22*pow(angle,7.0)*vec3(1.0,0.813,0.574);
	if (!AT_CUBEMAP_PASS && d.y > -0.02) {
		vec2 plan = d.xz/(max(d.y,0.0)+0.114);
		vec2 derive = vec2(TIME*0.0021, TIME*0.00051);
		vec2 uv = plan*0.127 + vec2(0.712,-0.068)+derive;
		float forme = relief(uv)*0.78 + relief(uv*2.39+derive*0.66)*0.22;
		float masse = forme + 0.105*(relief(uv*4.68)-0.5);
		float bords = smoothstep(0.508,0.579,masse);
		float lumiere = clamp((masse-relief(uv+vec2(0.002,0.01)))*3.5 + 0.47, 0.0, 1.0);
		vec3 ombre = mix(vec3(0.506,0.734,0.874),vec3(0.595,0.246,0.26),soir);
		vec3 lin = mix(vec3(1.103,1.116,1.1),vec3(1.297,0.754,0.434),soir);
		vec3 nuage = mix(ombre, lin, smoothstep(0.14,0.74,lumiere));
		nuage += (1.0 - smoothstep(.521,.604,masse))*0.16;
		ciel = mix(ciel, nuage, bords*smoothstep(.045,.87,h)*.343);
		float a = atan(d.z,d.x);
		float tour = a/TAU+.319+TIME*.000116;
		vec4 fil = banc(d,h,tour+.087+TIME*.000057,1.);
		ciel = mix(ciel,fil.rgb,fil.a*.374);
		vec4 cumul = banc(d,h,tour,.0);
		ciel = mix(ciel,cumul.rgb,cumul.a*.978);
		for (int i=0;i<3;i++) {
			float k = float(i);
			vec2 t = d.xz*(0.187 + k*.102)+k*0.19;
			float y = 0.103 - k*.026 + (relief(t)-0.5)*.127
				+ .011*sin(9.0*a+k) + .019*(relief(t*3.13)-.43);
			vec3 tons = mix(vec3(.475,.711,.746),vec3(.21,.446,.423),k*.49);
			float pente = smoothstep(.367,.755,relief(t*3.23-vec2(.02,.0))+.152*sin(13.*a+k));
			tons *= vec3(.79,.877,.937)+vec3(.353,.219,.144)*pente;
			tons = mix(tons, vec3(.678,.313,.187)-k*vec3(.145,.065,.016),soir);
			ciel = mix(ciel, tons, (1.0-smoothstep(y-.0017,y+.0028,d.y))*.88);
		}
		ciel = mix(horizon, ciel, smoothstep(-.007,.054,d.y));
	}
	float aureole = pow(angle,124.0)*0.78 + smoothstep(0.99964,0.99982,angle)*3.6;
	ciel += vec3(.585,.253,.061)*pow(angle,12.)*soir;
	COLOR = ciel + vec3(1.0,0.849,0.488)*aureole;
}
