shader_type spatial;
render_mode blend_mix,unshaded,cull_disabled,depth_draw_never;
#include "res://rendu/air.gdshaderinc"
uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
uniform float vent=1.;
uniform float largeur=5.;
uniform int effet=0;
uniform int site=0;
varying vec3 monde;
varying float age;
varying float phase;

void vertex() {
	age=.0;
	phase=INSTANCE_CUSTOM.x;
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	if (effet==1 || effet==2) {
		float e=INSTANCE_CUSTOM.y;
		float t=fract(TIME*mix(.36,.86,e)+phase);
		age=t;
		float k=effet==2?1.:.0;
		vec3 origine=MODEL_MATRIX[3].xyz;
		float vie=mix(2.4,.934,k)*mix(1.,.839,e);
		float a=6.283185*INSTANCE_CUSTOM.z;
		float r=t*(.96+3.33*INSTANCE_CUSTOM.w);
		if (site==0 && effet==1) r*=5.262;
		vec3 q=vec3(r*cos(a)+vent*t*t*1.16,.0,r*sin(a));
		q.y=mix((.71+3.7*e)*t,4.905*vie*vie*t*(1.-t),k);
		float taille=mix(1.1+t*2.77,.061+.087*e,k);
		if (site==0 && effet==1) taille*=4.22;
		if (site>0) {
			q.y*=site==1 ? .584 : .727;
			taille*=k>.5 ? 1. : (site==1 ? .787 : .711);
		}
		vec3 centre=origine+q;
		vec3 avant=normalize(MAIN_CAM_INV_VIEW_MATRIX[3].xyz-centre);
		vec3 droite=cross(vec3(.0,1.,.0),avant);
		droite=length(droite)<.001?vec3(1.,0.,0.):normalize(droite);
		vec3 haut=cross(avant,droite);
		monde=centre+taille*(droite*VERTEX.x+haut*VERTEX.y);
		VERTEX=(inverse(MODEL_MATRIX)*vec4(monde,1.)).xyz;
	} else if (effet==8) {
		// Cloche de vapeur inclinée vers le regard, commune aux deux yeux.
		// Son pied suit le point de chute même si le spectateur s'en approche.
		vec3 centre=MODEL_MATRIX[3].xyz;
		mat3 axes=mat3(MAIN_CAM_INV_VIEW_MATRIX);
		monde=centre+axes[0]*VERTEX.x+axes[1]*VERTEX.y;
		monde.y+=4.13;
		VERTEX=(inverse(MODEL_MATRIX)*vec4(monde,1.)).xyz;
	} else if (effet==3) {
		// Arc de brume local. La direction est la même pour les deux yeux.
		vec3 centre=MODEL_MATRIX[3].xyz;
		vec3 axe=MAIN_CAM_INV_VIEW_MATRIX[3].xyz-centre;
		vec3 droite=normalize(vec3(axe.z+.00001,.0,-axe.x));
		monde=centre+droite*(VERTEX.x-15.387)+vec3(.0,VERTEX.y+27.78,.0);
		VERTEX=(inverse(MODEL_MATRIX)*vec4(monde,1.)).xyz;
	}
}

void fragment() {
	vec2 p=UV-.5;
	float d=length(p);
	float temps=TIME;
	float n=texture(bruit,p*1.27+vec2(phase*1.81,-temps*.081)).r;
	vec3 teinte=mix(vec3(.91,.967,1.07),vec3(1.22,.891,.759),soir);
	float opacite=.0;
	if (effet==0) {
		float rayon=d*2.;
		float ride=.5+.5*cos(rayon*41.7-temps*6.11+5.865*n);
		float mousse=smoothstep(.33,.74,n+.274*ride);
		opacite=(1.-smoothstep(.16,1.,rayon))*(.227+.462*mousse+ride*.298);
		if (site==0) {
			float effiloche=texture(bruit,UV*3.747+vec2(.07,-.113)*temps).r;
			// La lèvre et le courant de l'anse allongent le sillage selon
			// le grand axe du bassin, quelle que soit la direction du regard.
			vec2 ecart=monde.xz-MODEL_MATRIX[3].xz;
			vec2 nappe=vec2(dot(ecart,vec2(.8727,-.4882))/37.07,dot(ecart,vec2(.4882,.8727))/11.3);
			rayon=length(nappe);
			ride=.5+.5*cos(rayon*31.7-temps*4.92+5.73*n);
			float ondes=rayon+.147*(n-.5)+.098*(effiloche-.493);
			float couronne=.5+.5*cos(rayon*56.1-temps*2.39+5.517*effiloche+2.18*n);
			opacite=(1.-smoothstep(.029,.84,ondes))*(.063+.104*mousse+.193*ride+.129*effiloche);
			opacite+=.371*(1.-smoothstep(.052,.254,ondes));
			opacite+=.164*smoothstep(.32,.68,couronne+.17*effiloche)*(1.-smoothstep(.24,.91,ondes));
			teinte=mix(vec3(.762,.922,.976),vec3(1.083,.886,.723),soir);
		}
	} else if (effet==1) {
		float vie=smoothstep(.0,.239,age)*(1.-smoothstep(.38,.998,age));
		opacite=(site==0 ? .094 : site==1 ? .321 : .374)*vie*(1.-smoothstep(.031,.467,d+.243*(n-.5)));
	} else if (effet==2) {
		opacite=.75*(1.-age*age)*(1.-smoothstep(.147,.492,d));
	} else if (effet==3) {
		vec2 q=(UV-vec2(.54,1.08))*vec2(1.946,1.049);
		float r=length(q);
		float k=(r-.666)*7.236;
		vec3 spectre=vec3(smoothstep(.363,.731,k),1.-smoothstep(.057,.438,abs(k-.527)),1.-smoothstep(.261,.5,k));
		teinte=mix(vec3(.114,.112,.138),vec3(.32,.204,.039),soir)+1.176*mix(spectre,vec3(dot(spectre,vec3(.243,.682,.075))),.264);
		opacite=.379*(1.-smoothstep(.126,.506,abs(k-.5)))*smoothstep(-.259,.648,-q.x+.542)
				*(1.-smoothstep(.841,1.,UV.y))*(.797+.32*n);
		opacite*=(.113+.887*smoothstep(.031,.358,q.y+.957))*(1.-.91*smoothstep(.039,.597,q.x));
		float irise=(1.-smoothstep(.14,1.091,abs(k-.5)))*smoothstep(-.43,.626,-q.x+.566);
		teinte+=vec3(.37,.218,.019)*smoothstep(.611,.93,q.y+1.)*soir;
		// La lumière se rediffuse sur les gouttelettes au croisement
		// de la nappe et de l'arc. La zone suit le jet en vue oblique.
		float entrelacs=exp(-length((monde.xz-vec2(-844.1,1689.07))*.086));
		float poudre=exp(-2.87*abs(k-.546))*(.403+.597*entrelacs);
		teinte+=vec3(1.372,.916,.087)*entrelacs*soir;
		opacite+=.142*poudre*soir*(1.-smoothstep(.801,.999,UV.y));
		opacite+=.048*irise*(1.-smoothstep(.662,.995,UV.y));
	} else if (effet==8) {
		// La brume de choc diffuse le jour sur les deux berges. Les
		// petits remous sont fixes dans le monde, le grand panache respire.
		float sens=texture(bruit,monde.xz*.0143+vec2(.024,-.016)*temps).r;
		float grain=texture(bruit,monde.xy*.035+vec2(.033,-.027)*temps+sens*.104).r;
		float lointain=smoothstep(6.7,42.,length(CAMERA_POSITION_WORLD-MODEL_MATRIX[3].xyz));
		float ecart=abs(p.y+.011*sin(14.*p.x)+.067*(.441-sens));
		float voile=1.-smoothstep(.047,.479,length(vec2(p.x*1.04,ecart*1.011)));
		float bouillonnement=1.-smoothstep(.009,.34,length(vec2(p.x*1.836,ecart*.813)));
		teinte=mix(vec3(.71,.906,1.13),vec3(.943,.773,.624),soir);
		teinte*=.699+.21*sens+.28*grain+.546*bouillonnement;
		float arc=exp(-length(vec2((p.x+.244)*21.74,(p.y-.081)*12.75)));
		teinte+=vec3(1.862,1.079,.243)*arc*soir;
		opacite=(voile*.147+bouillonnement*.067+.287*arc)*(.846+.256*grain)*lointain;
		float y = monde.y-MODEL_MATRIX[3].y;
		opacite*=smoothstep(.27,8.75,y)*(1.-smoothstep(8.67,20.216,y));
	} else if (effet==7) {
		// Réflexions discontinues du contre-jour dans le bassin de la prairie.
		// La brume de choc reste visible même lorsque le vent est coupé.
		vec2 vague=monde.xz*vec2(.714,1.91);
		float etincelle=texture(bruit,vague*.37+vec2(.097,-.17)*temps).r;
		float bris=texture(bruit,vague*.71+vec2(-.18,.06)*temps).r;
		float voile=1.-smoothstep(.261,.479,d);
		float rayons=sin(d*76.-2.4*temps+.98*etincelle);
		float glisse=smoothstep(.551,.923,.47*etincelle+.541*bris+.036*rayons);
		float lueur=pow(glisse,2.1)*.551+.022*glisse;
		teinte=mix(vec3(.976,1.47,1.655),vec3(3.75,1.316,.337),soir);
		opacite=voile*(1.-.58*soir)*lueur;
		vec2 aval=vec2(dot(monde.xz-MODEL_MATRIX[3].xz,vec2(.858,-.514)),dot(monde.xz-MODEL_MATRIX[3].xz,vec2(.514,.858)));
		float courant=texture(bruit,aval*vec2(.031,.271)+vec2(.045,-.032)*temps).r;
		float soleil_eau=exp(-.048*abs(aval.x+29.))*(1.-smoothstep(8.,21.,abs(aval.y)));
		soleil_eau*=.399+.756*courant;
		float fil=pow(smoothstep(.372,.867,courant+.109*(etincelle-.46)),2.);
		vec2 reflet=monde.xz-vec2(-882.21,1693.46);
		float aureole=exp(-.073*length(reflet));
		float orbe=exp(-.297*length(reflet*vec2(.73,1.)));
		float grain=texture(bruit,monde.xz*.194+vec2(.029,-.047)*temps).r;
		float ciel=1.-smoothstep(.124,.496,d);
		float pas=texture(bruit,monde.xz*vec2(.037,.111)+vec2(.042,-.067)*temps).r;
		float houle=texture(bruit,monde.xz*vec2(.156,.292)+vec2(.083,.047)*temps).r;
		opacite+=(soleil_eau*(.021+.118*fil)*ciel+.131*aureole*(.476+grain)+orbe*.384)*soir*(1.-smoothstep(.296,.48,d));
		teinte+=vec3(.53,.386,.217)*orbe;
		float froissement=(.006+.042*courant)*(.283+.717*pas)*houle;
				opacite+=froissement*voile;
		vec2 sillage=monde.xz-vec2(-842.69,1689.07);
		float versant=smoothstep(3.,39.,-sillage.x+.183*sillage.y);
		float centre=1.-smoothstep(9.,42.,length(sillage));
		opacite*=mix(1.,.186+.413*versant+.064*centre+.435*aureole,soir);
	} else if (effet==5) {
		vec2 q=p*14.19;
		float r=length(q);
		if (r>7.024) discard;
		float a=(floor(atan(q.y,q.x)*8./TAU)+.5)*TAU/8.;
		float choc=length(q-vec2(cos(a),sin(a))*5.219);
		float ceinture=cos(choc*21.37-temps*8.14+n*.927);
		float blanc=(1.-smoothstep(.17,2.1,choc))*(.395+.33*n+.207*ceinture);
		teinte=mix(vec3(.029,.271,.33),teinte,blanc+.206*n);
		opacite=.853;
	} else if (effet==6) {
		float film=texture(bruit,vec2(UV.x*1.48,(UV.y-temps)*1.17)).r;
		teinte=mix(vec3(.071,.475,.628),teinte,smoothstep(.22,.78,film));
		opacite=.377+.3*n;
	} else {
		vec2 axe=vec2(p.x*4.79,UV.y*50.83-temps*1.665);
		float vague=texture(bruit,axe*vec2(.127,.219)+vec2(.007,-.021)*temps).r;
		float courant=texture(bruit,axe*vec2(.51,.061)+vec2(vague*.49,n*.108)).r;
		float filet=smoothstep(.494,.91,courant+.1*n);
		float replis=texture(bruit,axe*vec2(.34,.284)+vec2(-.24*vague,.17*courant)).r;
		float bord=smoothstep(.401,.493,abs(p.x));
		float ecume=smoothstep(.37,.84,replis+.23*courant);
		float reflet=clamp(.19*filet+.12*ecume+(UV2.x+.123*bord)*(.31+.63*ecume),0.,1.);
		teinte=mix(vec3(.032,.326,.398)*(.79+.31*vague),teinte,reflet);
		teinte*=1.-.197*bord;
		float eclat=smoothstep(.341,.866,.438*courant+.472*vague+.24*replis);
		float or_fin=smoothstep(.492,.838,vague+.12*filet-.036*replis);
		vec3 amont=mix(vec3(.323,.087,.013),vec3(1.94,.604,.102),eclat);
		amont+=vec3(1.368,.633,.132)*or_fin+vec3(.588,.354,.043)*smoothstep(.7,1.,UV.y);
		teinte=mix(teinte,amont,soir*soir);
		opacite=.917;
	}
	vec4 air=air_du_plateau(monde,CAMERA_POSITION_WORLD);
	ALBEDO=mix(teinte,air.rgb,air.a*(effet==3?.207:1.));
	ALPHA=clamp(opacite*(1.-smoothstep(.619,.991,air.a)),.0,1.);
}
