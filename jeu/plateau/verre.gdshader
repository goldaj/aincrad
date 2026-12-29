shader_type spatial;
render_mode cull_disabled, unshaded, shadows_disabled, fog_disabled;
#include "res://plateau/iris.gdshaderinc"
uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
varying vec3 cote;
varying vec3 axe;

void vertex() {
	cote=VERTEX;
	axe=MODEL_NORMAL_MATRIX*NORMAL;
}

vec2 germe(vec2 id) {
	vec2 cle=vec2(dot(id,vec2(23.41,31.43)),dot(id,vec2(17.37,63.81)));
	return .12+.76*fract(sin(cle)*6578.847);
}

// Plombs irréguliers. Entre deux cellules, la lumière rase la lèvre
// arrondie du cristal avant de laisser place à la ligne métallique.
float resille(vec2 uv) {
	vec2 p=uv*vec2(.24,.336);
	p+=vec2(.314*sin(p.y*.982+sin(.747*p.x)),.202*cos(p.x*1.231-.983*p.y));
	p+=.192*vec2(sin(p.y*1.954+p.x*.72),cos(1.71*p.x+sin(1.258*p.y)));
	vec2 c=floor(p);
	vec2 f=fract(p);
	float proche=8.;
	float second=8.;
	for(int i=-1;i<2;++i){
		for(int j=-1;j<2;++j){
			vec2 w=vec2(float(i),float(j));
			vec2 d=w+germe(c+w)-f;
			float k=dot(d,d);
			if(k<proche){second=proche; proche=k;}
			else if(k<second){second=k;}
		}
	}
	return (sqrt(second)-sqrt(proche))*.813;
}

float capsule(vec2 p,vec2 r,float n){
	vec2 t=abs(p)/r;
	float a=pow(pow(t.x,n)+pow(t.y,n),1./n);
	return (1.-a)/max(.001,length(pow(t/max(a,.001),vec2(n-1.))/r));
}

float plombs(vec2 uv,bool horizontal){
	float ordinaire=resille(uv);
	if(horizontal && abs(uv.x)<10.3 && uv.y> -19.5 && uv.y< -1.6){
		vec2 q=uv+vec2(.151*sin(uv.y*1.773),.211*sin(.415*uv.x+.14*uv.y));
		float panneau=capsule(q-vec2(-.261,-9.443),vec2(6.362,2.489),4.013);
		panneau=max(panneau,capsule(q-vec2(-1.348,-3.39),vec2(8.933,3.073),5.113));
		panneau=max(panneau,capsule(q-vec2(7.041,-8.163),vec2(.718,1.694),3.12));
		panneau=max(panneau,capsule(q-vec2(9.184,-8.626),vec2(1.165,1.364),2.689));
		panneau=max(panneau,capsule(q-vec2(-8.339,-8.183),vec2(1.395,1.768),2.176));
		panneau=max(panneau,capsule(q-vec2(-3.122,-14.217),vec2(4.679,1.968),2.35));
		panneau=max(panneau,capsule(q-vec2(4.535,-14.992),vec2(2.547,2.513),3.42));
		float region=smoothstep(-19.42,-16.46,uv.y)*(1.-smoothstep(-3.41,-1.7,uv.y));
		ordinaire=mix(ordinaire,panneau,region);
	}
	return ordinaire;
}

void fragment(){
	vec3 p=cote;
	vec3 oeil=CAMERA_POSITION_WORLD-vec3(2751.,87.42,-4501.);
	vec2 etat=jour_nef(oeil);
	bool plafond=abs(axe.y)>.75;
	vec2 uv=plafond?p.xz:vec2(sign(p.x)*(10.+12.148-p.y),p.z);
	float d=length(VERTEX);
	float veine=texture(bruit,.086*uv).r;
	vec2 flot=vec2(cos(.51*uv.y+.753*uv.x),sin(.8*uv.x-.738*uv.y));
	vec2 eau=vec2(.367,.245)*flot+.271*veine;
	float plomb=plombs(uv+eau*.367,plafond);
	float adouci=clamp(.015+fwidth(plomb)*.661,.021,.167);
	float piece=smoothstep(.012-adouci-.056,.192+adouci,plomb);
	vec2 trait=uv+flot*.827+eau*.342;
	float feuille=texture(bruit,trait*vec2(.141,.547)).r;
	float filet=texture(bruit,trait*vec2(.372,2.316)+vec2(.13,.41)*feuille).r;
	float t=.221+.209*veine+.236*feuille+.122*filet;
	vec3 verre=palette_nef(uv+eau*2.631,t);
	if(plafond){
		vec2 v=uv-vec2(-.15,-9.42);
		float plume=exp(-dot(v*vec2(.124,.312),v*vec2(.124,.312)));
		float s=.5+.5*cos(v.y*1.17-.418*v.x+.729*flot.x+t*3.86);
		float houle=v.y+1.312*sin(.511*v.x-.113*v.y+1.95)+.462*eau.x;
		float grain=texture(bruit,vec2(.073*v.x,.96*houle)).r;
		float filon=smoothstep(.621,.821,.508*grain+.286*veine+.251*feuille);
		float plumeau=.5+.5*cos(houle*1.35+.471*grain);
		vec3 chair=mix(vec3(.391,.917,1.13),vec3(1.213,.245,.242),s*.25+.75*plumeau);
		chair+=vec3(.31,.09,.047)*filon;
		chair*=.754+.404*grain;
		chair=mix(chair,vec3(.967,1.103,.526),smoothstep(.0,.73,sin(v.y*.927-v.x*.563-.271))*.577);
		verre=mix(verre,chair,plume*.753);
	}
	float travers=smoothstep(-33.,-10.63,p.z);
	float bande=.042+.136*smoothstep(.292,.632,t);
	vec3 couleur=mix(verre,vec3(1.369,1.239,.836),bande*(.66+.466*travers));
	couleur=pow(couleur,vec3(1.71));
	couleur*=.646+.189*t+.127*filet+.114*feuille;
	if(!plafond){
		float nappe=1.-smoothstep(8.42,11.21,p.y);
		float lueur=smoothstep(.91,4.291,veine*1.1+3.12*smoothstep(-22.,-7.,uv.y));
		float flanc=smoothstep(-1.,1.,uv.x);
		vec3 bord=mix(vec3(.937,.013,.314),vec3(.064,.528,.993),flanc);
		couleur=mix(couleur,bord,.658*lueur*(.821+.27*nappe));
		couleur+=vec3(.222,.048,.104)*.682*nappe;
	}else{
		vec3 opale=mix(vec3(.51,1.21,.38),vec3(.974,.815,1.23),smoothstep(-2.,.0,uv.x));
		couleur=mix(couleur,opale,.374*smoothstep(-21.,-15.,uv.y)*(1.-smoothstep(-14.6,-11.22,uv.y)));
	}
	float eclat=plafond?(.482+.735*travers):(.329+.306*smoothstep(4.,11.3,p.y));
	vec3 ligne=vec3(.012,.009,.023)+vec3(.048,.026,.041)*veine;
	ligne+=vec3(.036,.056,.012)*travers*(plafond?1.:.09);
	vec3 irise=mix(ligne,couleur*eclat,piece);
	irise+=.019*couleur*smoothstep(-.28,.01,plomb)*(1.-piece);
	irise*=1.-.888*smoothstep(15.,51.,d);
	vec3 endormi=vec3(.103,.102,.177)*(.85+.252*veine);
	if(!plafond){
		float joint=abs(fract(.1006*(p.z-38.2)+.5)-.5);
		endormi*=.548+.452*smoothstep(.001,.007,joint);
		endormi*=.618+.431*smoothstep(1.,9.,p.y);
		endormi*=.773+.403*smoothstep(-12.,14.,p.z);
	}else{
		endormi=mix(endormi,irise,.086);
	}
	vec3 surface=mix(endormi,irise,etat.y*smoothstep(1.158,3.187,p.y));
	float obscurite=etat.x*(1.-smoothstep(41.8,44.7,p.z));
	surface=mix(surface,mix(vec3(.024,.022,.028),vec3(.00663,.00625,.00521),smoothstep(14.,42.,d)),obscurite);
	ALBEDO=surface;
}
