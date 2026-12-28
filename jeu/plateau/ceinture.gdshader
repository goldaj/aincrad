shader_type spatial;
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;
#include "res://rendu/air.gdshaderinc"
#include "res://rendu/matiere.gdshaderinc"
uniform float plein_detail = 0.;
uniform sampler2D plateau : filter_nearest, repeat_disable;
uniform sampler2D bruit : repeat_enable, filter_linear_mipmap;
varying vec3 monde;
varying vec2 coord;
varying float bras;
const vec2 ORIGINE=vec2(2834.,-218.);

float sommet(vec2 p) {
	vec2 u=(p+vec2(2240.,5280.))*.4;
	ivec2 i=ivec2(floor(u));
	vec2 f=fract(u);
	float h=texelFetch(plateau,i,0).r;
	float e=texelFetch(plateau,i+ivec2(1,0),0).r;
	float s=texelFetch(plateau,i+ivec2(0,1),0).r;
	float q=texelFetch(plateau,i+ivec2(1,1),0).r;
	return f.x+f.y<=1. ? h+f.x*(e-h)+f.y*(s-h) : q+(1.-f.x)*(s-q)+(1.-f.y)*(e-q);
}

void vertex(){
	vec2 direction=normalize((MODEL_MATRIX * vec4(VERTEX.x,0.,VERTEX.z,0.)).xz);
	float u=atan(direction.y,direction.x)/TAU;
	float r=length(VERTEX.xz);
	bool aiguille=UV.y>1.2;
	float h=sommet(ORIGINE+direction*5000.);
	// Arcs, consoles en saillie et pans de roche sont de véritables profils.
	// L’amplitude est nulle à la lèvre, dont l’arête suit le sol du marcheur.
	float t=UV.y;
	float onde=1.-smoothstep(.007,.097,abs(fract(u*112.+.5)-.5));
	float epine=1.-smoothstep(.0,.032,abs(fract(u*112.+.5)-.5));
	float roche=textureLod(bruit,direction*15.22,0.).r-.43;
	float masse=textureLod(bruit,direction*3.1,0.).r-.49;
	bras=onde;
	float pan=smoothstep(.33,.638,t);
	float agrafe=smoothstep(.013,.18,t)*(1.-smoothstep(.63,.889,t));
	float y=VERTEX.y+h*(1.-smoothstep(.041,.28,t));
	y-=pan*(1.-smoothstep(.762,.924,t))*(114.*masse+74.*roche+107.*epine);
	r+=pan*(1.-smoothstep(.713,.88,t))*(58.*roche+34.*masse)+agrafe*(onde*33.+epine*18.);
	if (aiguille) {
		// Tous les sommets d’une retombée partagent le même coefficient.
		vec2 axe=(MODEL_MATRIX*vec4(cos(UV.x),0.,sin(UV.x),0.)).xz;
		float taille=textureLod(bruit,axe*38.1,0.).r;
		float biais=textureLod(bruit,axe*21.6,0.).r;
		y-=155.*(taille-.29)*(t-1.5);
		r+=81.*(biais-.51)*(t-1.5);
		t=.572+.38*(t-1.5);
		bras=0.;
	}
	VERTEX.xz=normalize(VERTEX.xz)*r;
	VERTEX.y=y;
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	coord=vec2(UV.x*5000.,t);
}


// Chaque tronçon couvre un nombre entier de panneaux. Le repère tangent
// reste continu sur les faces, y compris au passage de l'axe ouest.
float bande(float x, float rayon, float pas) {
	float delta=max(.000001,pas*.59);
	float etendue=max(delta,rayon);
	return (1.-smoothstep(etendue-delta,etendue+delta,abs(x)))*(rayon/etendue);
}

float symetrie(float p) {
	return abs(fract(p+.5)-.5);
}

void fragment() {
	vec3 v=monde-CAMERA_POSITION_WORLD;
	if (limite<12001. && length(v.xz)>limite+74.) discard;
	vec3 normal=normalize(cross(dFdx(VERTEX),dFdy(VERTEX)));
	NORMAL=dot(normal,VIEW)<.0 ? -normal : normal;
	vec3 n=mat3(INV_VIEW_MATRIX)*NORMAL;
	float s=coord.y;
	float m=coord.x;
	float loin=length(v);
	float distance_detail=max(.0,loin-plein_detail);
	float flou=max(.000001,fwidth(s));
	float largeur=max(.0001,fwidth(m));
	float pres=1.-smoothstep(42.,166.,distance_detail);
	float roc=smoothstep(.327,.427,s);
	vec3 poids=n*n;
	poids*=poids*poids;
	poids/=max(.001,poids.x+poids.y+poids.z);
	vec2 axes=monde.xz+monde.y*vec2(.337,-.739);
	float grain=texture(bruit,axes*.013).r;
	float relief=texture(bruit,axes*.061).r;
	float patine=texture(bruit,axes*.298).r;
	float tache=texture(bruit,axes*.94).r;
	float moucheture=.444*grain+.372*relief+.221*patine;
	float trace=smoothstep(.54,.795,moucheture+.227*tache);
	vec3 laiton=mix(vec3(.454,.242,.085),vec3(.254,.127,.057),.24+.54*trace);
	laiton=mix(laiton,vec3(.076,.223,.181),smoothstep(.644,.981,moucheture+.25*patine));
	vec3 acier=mix(vec3(.036,.054,.084),vec3(.264,.291,.294),moucheture);
	vec3 b=acier;
	float dore=.0;
	float empreinte=.0;
	float eclat=.0;
	float rehaut=.0;
	float usure=.0;
	if (s<.427) {
		// 24 claveaux par panneau, trois claveaux dans chaque baie.
		float division=m*2688./(TAU*5000.);
		float pas=largeur*2688./(TAU*5000.);
		float joint=symetrie(division);
		float arc=symetrie(division/3.);
		float coupe=bande(joint,.006,pas)*smoothstep(.007,.03,s);
		float dos=bande(joint-.009,.0036,pas)*smoothstep(.007,.03,s);
		float retombe=bande(arc,.032,pas*.333);
		float niche=bande(s-.167,.048,flou);
		float nervure=bande(s-.084,.003,flou)+bande(s-.286,.005,flou);
		float chanfrein=bande(s-.073,.0014,flou)+bande(s-.099,.001,flou)+bande(s-.271,.0015,flou);
		float ombre=bande(s-.111,.003,flou)+bande(s-.22,.0028,flou)+bande(s-.314,.006,flou);
		b*=mix(1.,.616,niche);
		b*=mix(1.,1.32,bras);
		empreinte=.723*coupe+.559*ombre;
		rehaut=.512*dos+.194*chanfrein;
		dore=max(nervure,chanfrein*.697);
		if (s>.107 && s<.232) {
			// Écoinçons ajourés autour d'une rosace à quatre pointes.
			float carre=abs(s-.168)*19.7;
			// Le médaillon tient sur la face presque verticale .164 à .225.
			// La frise, elle, se prolonge sur le chanfrein supérieur.
			float fente=abs(s-.184)*21.6;
			float pan=abs(arc-.5)*2.37;
			float fronton=carre+pan*.462;
			float cercle=length(vec2(fente,pan));
			float px=max(.00001,flou*19.7+pas*.79);
			float filet=max(bande(fronton-.86,.022,px),bande(arc-.092,.006,pas*.333));
			float oeil=bande(cercle-.283,.017,px);
			float pointe=pow(sqrt(fente)+sqrt(pan),2.);
			float fleur=bande(pointe,.311,px*1.94);
			b*=mix(1.,.422,bande(fronton,.79,px)*niche);
			b=mix(b,vec3(.018,.083,.086)*(.462+.836*relief),bande(cercle,.251,px));
			empreinte+=.55*bande(cercle-.313,.012,px);
			rehaut+=.928*bande(fronton-.811,.011,px)*niche;
			empreinte+=.68*bande(fronton-.925,.048,px)*niche;
			dore=max(dore,niche*max(max(retombe,filet),max(oeil,fleur)));
			eclat+=.81*fleur*niche;
		}
		if (s<.058) {
			// À hauteur d'œil, les agrafes sont espacées de 1,95 m.
			// La lèvre fait 29 cm de large. La patine s'arrête aux arêtes.
			float chaine=symetrie(division*6.);
			float module=5000.*TAU/(2688.*6.);
			float x=chaine*module;
			float y=(s-.00554)*99.;
			float dy=flou*99.;
			float px=max(largeur,dy);
			float tete=bande(length(vec2(x-.107,y)),.042,px);
			float assise=bande(length(vec2(x-.107,y)),.063,px);
			float bord=bande(y-.118,.014,dy)+bande(y+.112,.01,dy);
			float motif=abs(y)*1.46+abs(x-.487)*.386;
			float losange=bande(motif-.104,.012,px);
			float top=1.-smoothstep(.007,.009,s);
			float jointure=bande(x,.012,largeur);
			float ligne=bande(x-.023,.0068,largeur);
			float pont=bande(x,.027,largeur)*bande(s-.028,.017,flou);
			float plinthe=bande(s-.016,.00174,flou)+bande(s-.045,.0019,flou);
			b=mix(b,mix(vec3(.038,.061,.099),vec3(.147,.148,.144),moucheture),top);
			dore=max(dore,max(.844*plinthe,max(tete,max(bord,losange))*top));
			b=mix(b,vec3(.02,.173,.154),bande(motif,.061,px)*top);
			empreinte=max(empreinte,.83*max(pont,max(assise-tete,jointure)*top));
			rehaut+=.74*top*ligne+.271*bande(s-.004,.00032,flou);
			eclat+=.842*tete;
			usure=max(bord,ligne)*top;
		}
		b=mix(b,laiton,clamp(dore,0.,1.));
		b*=.841+.296*tache;
		b*=1.-min(.917,empreinte)+rehaut;
	}
	if (s>.327) {
		// Les couches suivent le décrochement de la roche. Les trois faces
		// de projection distinctes évitent d'étirer l'image sous une pointe.
		float strate=monde.y+.058*monde.x-.129*monde.z+9.13*grain+1.243*relief;
		float cote=sin(strate*.481)+sin(strate*.178)*.346;
		float strie=smoothstep(.593,1.128,cote+patine*.275);
		float ton=clamp(.65*grain+.38*relief+.333*patine+.156*tache-.331+.191*cote,0.,1.);
		vec3 pierre=mix(vec3(.013,.021,.058),vec3(.183,.136,.11),ton)*(1.-.375*strie);
		pierre*=.76+.553*clamp(n.y*.457+.641,0.,1.);
		b=mix(b,pierre,roc);
	}
	float facteur=s>.37 ? .273 : .97;
	vec3 uvw=monde*facteur;
	vec3 dx=dFdx(monde)*facteur;
	vec3 dy=dFdy(monde)*facteur;
	float ao=1.;
	float brillant=clamp(dore+.64*eclat+.57*usure,0.,1.);
	float rugueux=mix(.642+.136*tache,.422+.169*tache,brillant);
	if (distance_detail<166.) {
		float couche=7.;
		Surface a=scan(couche,uvw.yz,dx.yz,dy.yz);
		Surface c=scan(couche,uvw.zx,dx.zx,dy.zx);
		Surface e=scan(couche,uvw.xy,dx.xy,dy.xy);
		vec3 mat=poids.x*a.albedo+poids.y*c.albedo+poids.z*e.albedo;
		float creux=dot(poids,vec3(a.cavite,c.cavite,e.cavite));
		vec3 pente=poids.x*vec3(0.,a.pente)+poids.y*vec3(c.pente.y,0.,c.pente.x)+poids.z*vec3(e.pente,0.);
		pente-=n*dot(n,pente);
		NORMAL=normalize(NORMAL+mat3(VIEW_MATRIX)*pente*(pres*mix(.383,1.31,roc)));
		b*=mix(vec3(1.),.51+mat*mix(2.26,3.81,roc),pres*(1.-brillant*.42));
		ao=mix(1.,.471+.529*creux,pres);
	}
	ALBEDO=b*ao;
	AO=ao;
	METALLIC=(.369+.366*brillant)*(1.-roc);
	ROUGHNESS=mix(rugueux,.894,roc);
	EMISSION=b*(.127+.083*brillant+.215*eclat);
	vec4 air=air_du_plateau(monde,CAMERA_POSITION_WORLD);
	float voile=limite>12000. ? 0. : smoothstep(limite*.68,limite+40.,length(v.xz));
	air.a*=mix(.67,1.,voile);
	FOG=air;
}
