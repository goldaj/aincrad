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

// Le verre forme une seule feuille dépliée sur les trois pans de la nef.
// Les grands anneaux traversent les angles sans rupture dans le dessin.
// Les cotes sont en mètres dans l'atelier des verrières du niveau 20.
float plombs(vec2 uv){
	float ordinaire=resille(uv*vec2(.73,.67))-.022;
	if(uv.y< -26. || uv.y> -3.) return ordinaire;
	vec2 q=uv+vec2(.114*sin(uv.y*1.533+.136*uv.x),.135*cos(.573*uv.x+.156*uv.y));
	float x=q.x;
	float y=q.y;
	float panneau=-5.;
	if(y> -14.6){
		// Grande amande et goutte de rubis, puis deux petits soufflets.
		vec2 clef=vec2(x+.88+.135*(y+9.),y+9.638+.074*x);
		panneau=capsule(clef,vec2(6.488,2.533),3.84);
		panneau=max(panneau,capsule(vec2(x+.74,y+3.46+.085*x),vec2(8.344,3.374),5.24));
		panneau=max(panneau,capsule(vec2(x-6.913+.33*(y+8.53),y+8.57-.158*(x-6.91)),vec2(1.233,1.966),2.6));
		panneau=max(panneau,capsule(vec2(x-10.86+.265*(y+7.019),y+6.92+.113*(x-10.8)),vec2(2.694,2.252),2.59));
		panneau=max(panneau,capsule(vec2(x-10.01,y+11.09-.186*(x-9.83)),vec2(3.393,1.301),3.74));
		panneau=max(panneau,capsule(vec2(x+9.76,y+6.06+.371*(x+9.57)),vec2(2.246,1.34),2.89));
		panneau=max(panneau,capsule(vec2(x+10.918+.591*(y+10.02),y+9.878+.431*(x+10.26)),vec2(3.058,2.16),2.64));
	}
	if(y< -9.){
		// Retombées des deux grandes ailes, prises dans la même traverse.
		panneau=max(panneau,capsule(vec2(x+6.118+.127*(y+16.58),y+16.882-.126*(x+6.)),vec2(5.43,3.078),2.436));
		panneau=max(panneau,capsule(vec2(x-5.307,y+17.973-.141*(x-5.3)),vec2(6.63,3.089),3.16));
		panneau=max(panneau,capsule(vec2(x-.71,y+13.11+.073*x),vec2(2.557,1.201),2.373));
		panneau=max(panneau,capsule(vec2(x-6.23,y+13.156+.106*(x-6.35)),vec2(3.223,1.338),3.577));
		panneau=max(panneau,capsule(vec2(x+5.25,y+12.88-.04*(x+5.)),vec2(3.959,.799),2.78));
		if(x< -9.4){
			panneau=max(panneau,capsule(vec2(x+12.55+.365*(y+13.416),y+13.239-.355*(x+12.55)),vec2(1.484,2.661),2.59));
			panneau=max(panneau,capsule(vec2(x+15.488+.188*(y+14.1),y+14.428-.478*(x+15.132)),vec2(1.265,2.974),3.15));
			panneau=max(panneau,capsule(vec2(x+17.212+.338*(y+17.9),y+17.633+.47*(x+17.21)),vec2(1.806,3.92),2.44));
		}
		if(x>9.23){
			panneau=max(panneau,capsule(vec2(x-13.793+.211*(y+13.639),y+13.842+.617*(x-13.7)),vec2(1.514,2.551),2.6));
			panneau=max(panneau,capsule(vec2(x-16.889+.179*(y+11.644),y+11.693-.64*(x-16.53)),vec2(1.787,2.504),2.16));
			panneau=max(panneau,capsule(vec2(x-16.198+.196*(y+16.269),y+16.224-.586*(x-16.2)),vec2(.939,2.352),2.767));
		}
	}
	float au_bord=1.-smoothstep(16.79,18.994,abs(x));
	float region=smoothstep(-25.,-19.71,y)*(1.-smoothstep(-6.067,-3.,y));
	return mix(ordinaire,clamp(panneau,-.63,.93),au_bord*region);
}

void fragment(){
	vec3 p=cote;
	vec3 oeil=CAMERA_POSITION_WORLD-vec3(2751.,87.42,-4501.);
	vec2 etat=jour_nef(oeil);
	bool plafond=abs(axe.y)>.75;
	vec2 uv=plafond?p.xz:vec2(sign(p.x)*(9.91+12.148-p.y),p.z);
	float d=length(VERTEX);
	float veine=texture(bruit,.086*uv).r;
	vec2 flot=vec2(cos(.51*uv.y+.753*uv.x),sin(.8*uv.x-.738*uv.y));
	vec2 eau=vec2(.367,.245)*flot+.271*veine;
	float plomb=plombs(uv+eau*.178);
	float adouci=clamp(.015+fwidth(plomb)*.661,.021,.167);
	float piece=smoothstep(-.119-adouci,.267+adouci,plomb);
	vec2 trait=uv+flot*.827+eau*.342;
	float feuille=texture(bruit,trait*vec2(.141,.547)).r;
	float filet=texture(bruit,trait*vec2(.372,2.316)+vec2(.13,.41)*feuille).r;
	float t=.221+.209*veine+.236*feuille+.122*filet;
	vec3 verre=palette_nef(uv+eau*2.631,t);
	// Des fils de verre coloré suivent les volutes du verre soufflé.
	// Ils restent ancrés à la matière quand on se déplace dans la salle.
	vec2 v=uv-vec2(-.15,-9.41);
	vec2 amande=(v-vec2(-3.71,-2.61))*vec2(.237,.329);
	float courbe=length(amande);
	float mer=.644*sin(v.x*1.126+v.y*.722+.32*flot.x);
	float houle=1.387*courbe+.276*mer+.109*v.x+.148*(veine-.5)+.57*sin(v.x*.381+v.y*.43);
	float peigne=texture(bruit,vec2(.106*v.x,houle*2.849)).r;
	float grain=texture(bruit,vec2(.091*v.x,houle*.596)).r;
	float onde=houle+.074*peigne+.151*(grain-.5);
	float filon=smoothstep(.531,.766,.538*peigne+.353*veine+.291*feuille);
	float ecole=.5+.5*cos(onde*2.968+.264);
	vec3 rose=mix(vec3(.337,.927,1.215),vec3(1.233,.193,.196),ecole);
	rose=mix(rose,vec3(1.224,.558,.089),.791*smoothstep(.63,.98,.5+.5*cos(onde*3.7-1.11)));
	rose=mix(rose,vec3(.288,.823,.104),.724*smoothstep(.455,.94,cos(onde*2.881+1.311)));
	rose+=vec3(.416,.176,.059)*filon;
	rose*=.631+.535*grain;
	vec3 buee=mix(vec3(.497,1.22,.373),vec3(.39,.823,1.19),smoothstep(-2.,-.3,v.x));
	float reflet=cos(v.y*1.35+.63*sin(v.x*.777)+grain*.536);
	rose=mix(rose,buee,.625*smoothstep(.331,.838,reflet)*smoothstep(-6.3,-4.32,v.x));
	rose=mix(rose,vec3(1.34,.363,.426),.743*(1.-smoothstep(.17,1.33,abs(v.y+1.246-.322*sin(.847*v.x)+.431*(veine-.5))))*smoothstep(-2.,.334,v.x));
	float plume=1.-smoothstep(.723,1.337,length(v*vec2(.116,.308)));
	verre=mix(verre,rose,plume*.831);
	float travers=smoothstep(-36.,-11.63,p.z);
	float milieu=smoothstep(-23.,-17.35,uv.y)*(1.-smoothstep(-15.27,-12.646,uv.y));
	vec3 opale=mix(vec3(.105,1.27,.33),vec3(.918,.742,1.21),smoothstep(-2.,.0,uv.x));
	verre=mix(verre,opale,.459*milieu*(1.-smoothstep(8.,13.1,abs(uv.x))));
	float lueur=smoothstep(-29.,-13.,uv.y)*(1.-smoothstep(-11.,-6.,uv.y));
	float second=smoothstep(-39.,-29.,uv.y)*(1.-smoothstep(-20.,-14.4,uv.y));
	vec3 lait=mix(vec3(1.276,.369,.443),vec3(.336,1.139,.88),.5+.5*cos(.397*uv.x+.827*uv.y+.644*veine));
	verre=mix(verre,lait,.333*second);
	float bordure=smoothstep(12.32,16.179,abs(uv.x));
	verre=mix(verre,vec3(1.249,.14,.348),.494*bordure*(1.-smoothstep(-1.,1.,uv.x)));
	verre=mix(verre,vec3(.094,.855,.94),.364*bordure*smoothstep(-1.,1.,uv.x)*smoothstep(-12.7,-9.,uv.y));
	vec3 bord=mix(vec3(1.147,.068,.377),vec3(.096,.687,1.093),smoothstep(-1.,1.,uv.x));
	verre=mix(verre,bord,.329*lueur*smoothstep(8.82,14.95,abs(uv.x)));
	float bande=.031+.153*smoothstep(.292,.632,t);
	vec3 couleur=mix(verre,vec3(1.329,1.151,.817),bande*(.66+.466*travers));
	couleur=pow(max(couleur,vec3(.0001)),vec3(1.797));
	couleur*=.561+.189*t+.119*filet+.096*feuille;
	float eclat=(.839+.63*travers)*(.663+.337*smoothstep(3.14,10.5,p.y));
	vec3 ligne=vec3(.009,.007,.023)+vec3(.031,.029,.045)*veine;
	ligne+=vec3(.027,.053,.012)*travers*smoothstep(7.,11.34,p.y);
	vec3 irise=mix(ligne,couleur*eclat,piece);
	irise+=.091*couleur*smoothstep(-.491,.025,plomb)*(1.-piece);
	irise*=1.-.762*smoothstep(16.,61.,d);
	float chant=1.-smoothstep(.01,.231,abs(abs(uv.x)-9.91));
	irise+=.091*chant*vec3(.439,.287,.439)*travers;
	irise+=.047*vec3(.781,.991,.33)*smoothstep(-10.6,-5.7,uv.y)*travers;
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
	surface=mix(surface,mix(vec3(.031,.029,.047)*(.759+.25*veine),vec3(.0076,.0065,.0071),smoothstep(20.,51.,d)),obscurite);
	ALBEDO=surface;
}
