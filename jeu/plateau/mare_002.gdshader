shader_type spatial;
render_mode cull_back, specular_schlick_ggx;

uniform sampler2D bruit : repeat_enable, filter_linear_mipmap;
uniform float soir=0.;
uniform float vent=1.;
varying vec2 site;

void vertex() {
	site=(MODEL_MATRIX*vec4(VERTEX,1.)).xz-vec2(2470.,3100.);
}

void fragment() {
	// Même bord découpé que le relief, y compris les lobes sous les racines.
	vec2 p=mat2(vec2(.987227,-.159318),vec2(.159318,.987227))*site/vec2(103.,71.);
	float a=atan(p.y,p.x+.00001);
	float fond=(1.+.07*sin(3.*a)+.06*cos(5.*a)+.038*sin(8.*a)-length(p))*79.;
	float secondes=TIME*(.27+.73*vent);
	vec2 uv=site*vec2(.024,.083);
	vec2 lent=vec2(texture(bruit,uv+vec2(.007,-.021)*secondes).r,texture(bruit,uv.yx-.012*secondes).r);
	vec2 rides=vec2(texture(bruit,uv.yx*vec2(2.4,1.9)+vec2(.019,.011)*secondes+lent*.089).r,texture(bruit,uv*.84+lent*.054-.02*secondes).r);
	float vague=sin(site.x*1.28+3.1*site.y+secondes*1.39+lent.r*5.);
	float marge=1.-smoothstep(.0,7.,fond+lent.r-.5);
	vec2 pente=(lent.rg-.5)*.24+(rides-.5)*.137+vec2(.011,.026)*vague;
	vec3 n=normalize(vec3(pente.x,1.,pente.y));
	NORMAL=normalize(mat3(VIEW_MATRIX)*n);
	vec3 direction=normalize(mat3(INV_VIEW_MATRIX)*VIEW);
	vec3 ref=reflect(-direction,n);
	float incidence=clamp(dot(n,direction),0.,1.);
	float fresnel=pow(1.-incidence,3.);
	// Des branches sombres se découpent sur le reflet clair du ciel.
	float nuance=texture(bruit,ref.xz*.31+site*.0025).r;
	float ciel=smoothstep(.04,.44,ref.y+.73*(nuance-.5));
	vec3 reflet=mix(vec3(.029,.086,.061),vec3(.39,.714,.821),ciel);
	vec3 sable=mix(vec3(.049,.278,.276),vec3(.347,.457,.209),marge);
	float tache=texture(bruit,site*.046+lent.xy*.046).r;
	vec3 eau=mix(sable,vec3(.008,.128,.177),smoothstep(6.,39.,fond))*(.58+.67*tache);
	eau+=vec3(.72,.93,.87)*marge*.28*smoothstep(.81,.977,vague+.24*(lent.r-.5));
	eau*=1.-.53*marge*smoothstep(.37,.79,tache);
	float voile=.044+.42*fresnel;
	float facettes=smoothstep(.78,.97,.52+.61*vague+.44*(rides.y-.5));
	eau*=.84+.37*rides.r;
	ALBEDO=mix(eau,reflet*.41,voile);
	EMISSION=(reflet*voile*(.235+.22*facettes)+eau*.076)*mix(vec3(1.),vec3(.082,.14,.27),soir);
	ROUGHNESS=.158+.13*lent.r;
	SPECULAR=.61;
}
