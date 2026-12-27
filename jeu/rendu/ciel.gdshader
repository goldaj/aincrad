shader_type sky;

uniform sampler2D bruit : filter_linear_mipmap, repeat_enable;
uniform vec3 soleil = vec3(-0.41,0.73,0.51);
uniform float soir = 0.0;

float relief(vec2 st) {
	return texture(bruit, st).r;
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
		ciel = mix(ciel, nuage, bords*smoothstep(.01,.132,h)*0.91);
		float a = atan(d.z,d.x);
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
