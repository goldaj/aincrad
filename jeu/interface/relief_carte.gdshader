shader_type canvas_item;
render_mode unshaded;

// Les hauteurs interpolées sont celles des triangles du jeu.
// L'emprise seule ne suffit pas à décider de la présence d'eau.
uniform sampler2D sommets : filter_nearest, repeat_disable;
uniform int plateau;
uniform float rayon;
uniform bool nappe=false;
uniform vec3 bords[4];
uniform float niveau;
varying vec2 xz;

void vertex() {
	vec3 p=texelFetch(sommets,ivec2(VERTEX_ID%256,VERTEX_ID/256),0).rgb;
	UV=vec2(p.y,VERTEX.y);
	xz=p.xz;
	VERTEX=xz;
}

float filet(float h, float intervalle, float empreinte) {
	float ecart=abs(fract(h/intervalle+.5)-.5)*intervalle;
	return (1.-smoothstep(.15,1.05,ecart/max(.0001,empreinte)))
		*smoothstep(.002,.012,empreinte)*(1.-smoothstep(.15,.43,empreinte/intervalle));
}

void fragment() {
	float h=UV.x;
	float ville=smoothstep(.02,.77,UV.y);
	float pas=max(length(dFdx(xz)),.001);
	vec2 pente=vec2(dFdx(h),dFdy(h))/pas;
	float dh=fwidth(h);
	float lumiere=dot(normalize(vec3(pente,1.)),normalize(vec3(.44,.55,.72)))-.715;
	float grain=fract(52.982*fract(dot(floor(xz*4.),vec2(.06711,.00584))))-.5;
	vec3 lande=mix(vec3(.415,.587,.466),vec3(.69,.75,.49),smoothstep(1.,23.,h));
	lande=mix(lande,vec3(.675,.709,.687),smoothstep(21.,64.,h));
	// Limites du sol de marche (sol_stachion), sans le bruit des textures.
	if (plateau==5) {
		lande=mix(vec3(.48,.536,.55),vec3(.733,.70,.639),smoothstep(3.,68.,h));
		lande=mix(lande,vec3(.548,.56,.597),smoothstep(.24,1.37,length(pente)));
	} else if (plateau==6) {
		float angle=atan(xz.y,xz.x+.00001);
		float ouest=1.-smoothstep(-90.,153.,xz.x);
		float marais=ouest*smoothstep(-650.,850.,xz.y);
		float sable=smoothstep(-.49,-.13,angle)*(1.-smoothstep(.75,1.14,angle));
		lande=mix(lande,vec3(.726,.591,.439),.86*ouest);
		lande=mix(lande,vec3(.314,.542,.457),marais);
		lande=mix(lande,vec3(.832,.693,.463),sable);
	} else if (plateau==7) {
		float crete=1.-smoothstep(-3590.,-2090.,xz.x);
		float estran=smoothstep(3120.,3720.,xz.y)*(1.-smoothstep(2.6,6.3,h));
		float sel=smoothstep(2080.,2310.,xz.x)*smoothstep(2690.,3390.,xz.y);
		lande=mix(lande,vec3(.72,.708,.604),crete);
		lande=mix(lande,vec3(.871,.748,.546),estran);
		lande=mix(lande,vec3(.858,.85,.77),sel);
	}
	lande=mix(lande,vec3(.57,.61,.58),smoothstep(.38,1.32,length(pente)));
	float indicatrice=filet(h,10.,dh);
	float courbe=filet(h,2.,dh);
	vec3 sol=mix(lande,vec3(.79,.735,.594),ville);
	sol*=1.+.45*lumiere-.105*courbe-.12*indicatrice+.042*grain;
	if(nappe && h<niveau+.33) {
		vec3 q=vec3(xz,1.);
		float bord=min(min(dot(q,bords[0]),dot(q,bords[1])),min(dot(q,bords[2]),dot(q,bords[3])));
		if(bord>=0.) {
			float fond=niveau-h;
			// Le lit des lacs est en partie plan. Les reflets sont un figuré
			// cartographique fixe et ne représentent pas des sondes de profondeur.
			float ondes=.5+.24*sin(.058*xz.x+.04*xz.y)+.26*sin(.022*xz.x-.047*xz.y);
			vec3 eau=mix(vec3(.256,.687,.706),vec3(.049,.296,.448),smoothstep(0.,1.35,fond));
			eau+=vec3(.026,.079,.065)*(ondes-.5);
			vec2 vent=vec2(xz.x+.17*xz.y,xz.y+1.27*sin(xz.x*.093));
			vec2 maille=vec2(23.,10.);
			vec2 case_eau=floor(vent/maille);
			float rang=fract(dot(case_eau,vec2(.618,.379)));
			vec2 motif=fract(vent/maille)-vec2(.27+.46*rang,.78-.56*rang);
			float brin=motif.y-.023*cos(24.*motif.x);
			float filet_eau=(1.-smoothstep(.06,.172,abs(motif.x)))*(1.-smoothstep(.008,.045+pas*.05,abs(brin)));
			eau+=vec3(.24,.25,.226)*filet_eau*smoothstep(.22,.6,rang)*(1.-smoothstep(.46,1.72,pas));
			eau+=vec3(.062,.092,.084)*filet(fond,.75,dh);
			sol=mix(sol,eau,smoothstep(-.01,.01,fond));
			sol=mix(sol,vec3(.88,.888,.73),.87*(1.-smoothstep(.008,.08+dh,abs(fond))));
		}
	}
	float r=length(xz);
	sol=mix(sol,vec3(.039,.133,.176),smoothstep(rayon-pas,rayon,r));
	COLOR=vec4(sol,1.);
}
