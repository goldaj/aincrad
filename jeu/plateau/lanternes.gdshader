shader_type spatial;
// Cité du Départ, de la promenade de rive au quartier du Fer.
// Seules les matières vues à travers la couche humide reprennent du
// contraste. Les faîtes, cours, rues et arbres sont les volumes du sol.
render_mode unshaded, cull_disabled, depth_draw_never, depth_test_disabled, shadows_disabled, fog_disabled;
#include "res://plateau/atmosphere.gdshaderinc"

float valeur(vec3 c) { return dot(c,vec3(.2126,.7152,.0722)); }

// Moellons, efflorescences et humidité sous les rejets des éperons.
// La rive suit le rayon du disque. Le portail forme une seconde retraite.
vec3 murs(vec3 p, vec3 n, vec3 c, float x, float rho) {
	float y=p.y;
	float u=atan(p.x-2834.,p.z+218.)*4978.;
	vec2 st=vec2(u,y);
	float mousse=grain(st*vec2(.0023,.00163));
	float couche=grain(st*.00491+vec2(.61,.13));
	float joint=grain(st*vec2(.052,.031));
	float coulure=grain(st*vec2(.0156,.00256));
	vec2 assise=vec2((u+.834*mod(floor(y*.712),2.))*.389,y*.712);
	vec2 b=abs(fract(assise)-.5);
	float j=smoothstep(.419,.489,max(b.x,b.y));
	float fil=grain(floor(assise)*.0113);
	float rouille=smoothstep(.573,.764,coulure+.19*(fil-.5));
	float herbier=.47*mousse+.32*couche+.21*coulure+.618*(1.-smoothstep(.0,19.,y));
	float vigne=smoothstep(.449,.627,herbier+.248*(joint-.51));
	float a=abs(mod(abs(u)-147.348+46.493,92.986)-46.493);
	float relief=(1.-smoothstep(8.9,10.43,a))*smoothstep(4983.3,4984.,rho);
	float ombre=fenetre(a,7.23,11.67,2.54)*(1.-relief);
	float retour=fenetre(x,40.,67.1,2.9);
	float portique=1.-smoothstep(75.,86.,x);
	float corniche=smoothstep(62.1,65.9,y);
	float s=clamp(.19+.29*n.y-.19*n.x+.054*mousse+.084*couche+.116*coulure+.124*joint+.12*fil-.132*j,0.,1.);
	s*=1.-.771*ombre-.381*fenetre(y,59.,62.,2.);
	s*=.54+.46*smoothstep(-.3,11.,y);
	vec3 pierre=mix(vec3(.139,.099,.063),vec3(.82,.687,.534),s);
	pierre*=mix(vec3(1.),vec3(.967,.819,.719),rouille);
	vec3 brun=mix(vec3(.109,.089,.057),vec3(.591,.479,.389),s);
	vec3 humide=mix(brun,vec3(.069,.129,.034)*(.591+1.414*joint),vigne);
	vec3 sec=mix(humide,pierre,clamp(relief+retour+corniche+portique*.32+smoothstep(.29,.83,n.y),0.,1.));
	sec*=.89+.137*grain(st*.0561);
	float toits=smoothstep(67.92,70.2,y);
	float ombres=clamp(.312+.857*valeur(c)*1.87,.17,1.331);
	sec=mix(sec*ombres,c,.121+.22*portique);
	return mix(sec,c*vec3(1.43,.689,.47),toits);
}

// Une trouée de lumière rencontre l'air humide. Les foyers appartiennent
// à la ville. Le toit ou la couronne plus proche coupe le reflet.
vec3 perle(vec3 oeil,vec3 r,float d, vec3 point,float diam, float signe) {
	vec3 v=point-oeil;
	float l=length(v);
	vec3 delta=(l*r-v)/(diam*.636);
	float q=dot(delta,delta);
	float axe=exp(-17.*abs(delta.x)-.162*abs(delta.y))*.951;
	float goutte=exp(-q*.376);
	vec3 couleur=mix(vec3(.006,.142,1.),vec3(.044,1.,.063),smoothstep(-.781,.536,delta.y));
	float vert=exp(-q*.089);
	float danse=.792+.173*sin(TIME*.646+point.z*.0613);
	float devant=smoothstep(l-36.,l,d)*smoothstep(.20,.87,-r.z);
	return ((vec3(.794,.824,1.)+couleur)*axe+pow(goutte,4.)*vec3(3.12,3.51,5.91)
		+couleur*(.519*vert+2.519*goutte))*danse*devant*signe;
}

vec3 irisation(vec3 oeil,vec3 r,float d) {
	vec3 v=vec3(0.);
	vec3 origine=vec3(2834.,0.,-218.);
	v+=perle(oeil,r,d,origine+vec3(-227.,31.,3043.),10.77,.976);
	v+=perle(oeil,r,d,origine+vec3(-87.,39.,3094.),8.99,.972);
	v+=perle(oeil,r,d,origine+vec3(-181.,34.,3421.),7.93,.89);
	v+=perle(oeil,r,d,origine+vec3(396.,39.,3178.),13.11,1.);
	v+=perle(oeil,r,d,origine+vec3(-318.,34.,3907.),10.76,.94);
	v+=perle(oeil,r,d,origine+vec3(-225.,29.,3932.),8.23,.816);
	v+=perle(oeil,r,d,origine+vec3(5.,33.,4007.),6.521,.973);
	v+=perle(oeil,r,d,origine+vec3(-379.,17.,3831.),7.15,.793);
	v+=perle(oeil,r,d,origine+vec3(-307.,39.,3739.),36.38,.043);
	return v;
}

// Le ciel de l'axe est éclairé de l'ouest. Grande nappe latérale et
// reflets plus froids sur l'étain du palais, indépendants du cadre.
vec3 ete(vec3 oeil,vec3 r,float d,vec3 p,float x) {
	vec3 v=vec3(2834.,32.,2804.)-oeil;
	float l=length(v);
	vec3 offset=l*r-v;
	float q=length(offset.xy*vec2(.816,1.677));
	float amorce=1.-smoothstep(l-157.,l+28.,d);
	float haut=smoothstep(-213.,248.,offset.y);
	float iridescent=grain(p.xz*.000811+vec2(.000117*TIME,0.));
	float rai=grain(vec2(offset.x*.00027,offset.y*.00281)+vec2(.00033*TIME,.07));
	float foyer=exp(-q*.00327)*.197+exp(-q*q*.000244)*.183;
	float eclair=smoothstep(-.114,.394,-r.z);
	float bleu=smoothstep(-.603,.861,-r.x)*haut;
	float ampleur=(.817+.209*iridescent+.184*(rai-.541));
	vec3 feu=vec3(.729,1.307,1.14)*foyer*(1.-amorce);
	feu+=vec3(.241,.565,.388)*bleu*ampleur*smoothstep(-270.,-94.,-offset.x);
	feu+=vec3(.137,.248,.313)*smoothstep(3821.,5876.,d)*haut;
	return feu*eclair;
}

// Vue vers les toits. L'humidité de la terrasse du palais intercepte une
// part du soleil. Sa réponse dépend du rayon 3D de chaque œil.
void fragment() {
	vec3 oeil=INV_VIEW_MATRIX[3].xyz;
	float d;
	vec3 r=rayon(SCREEN_UV,INV_PROJECTION_MATRIX,INV_VIEW_MATRIX,d);
	vec3 p=oeil+d*r;
	vec3 n=face(p,r);
	float x=abs(p.x-2834.);
	float z=p.z+218.;
	float rho=length(p.xz-vec2(2834.,-218.));
	float zone=1.-smoothstep(2513.,3154.,length(oeil.xz-vec2(2834.,5568.)));
	zone*=smoothstep(218.,341.,oeil.y)*(1.-smoothstep(1867.,2386.,oeil.y));
	zone*=smoothstep(-.068,.064,-r.y)*smoothstep(123.,427.,d);
	float distance_plan=length(p.xz-oeil.xz);
	float visible=(1.-smoothstep(.761*limite,limite+28.,distance_plan))*fenetre(z,1392.,5103.,454.);
	float quartier=visible*(1.-smoothstep(1854.,2928.,x));
	vec3 base=textureLod(scene,SCREEN_UV,0.).rgb;
	vec3 brouillard=textureLod(scene,SCREEN_UV,2.075).rgb;
	vec4 humidite=air_du_plateau(p,oeil);
	float epaisseur=min(humidite.a,.827);
	vec3 sous=max(vec3(.001),(base-epaisseur*humidite.rgb)/(1.-epaisseur));
	vec3 diffus=max(vec3(.001),(brouillard-epaisseur*humidite.rgb)/(1.-epaisseur));
	float soleil_haut=1.-smoothstep(714.,1161.,oeil.y);
	float horloge=length(p.xz-vec2(2834.,3062.));
	float place=1.-smoothstep(222.,239.,horloge);
	float galerie=fenetre(horloge,202.,231.,1.89);
	float avenue=fenetre(z,3488.,4933.,4.)*(1.-smoothstep(21.,52.,x));
	float eau=fenetre(z,3961.,4151.,10.)*(1.-smoothstep(201.,219.,x));
	float bosquet=fenetre(z,3882.,4242.,34.)*(1.-smoothstep(263.,311.,x));
	float palais=fenetre(z,2882.,3076.,7.)*(1.-smoothstep(99.,161.,x));
	float crete=fenetre(rho,4925.,4992.,4.)*smoothstep(.41,2.63,p.y)*(1.-smoothstep(703.,714.,x));
	float maison=(1.-max(max(max(place,bosquet),avenue),palais))*(1.-crete);
	float ciel_ouvert=grain(p.xz*.000098+TIME*.000012);
	float vert=smoothstep(.918,1.157,sous.g/max(.071,sous.r))*smoothstep(.016,.117,sous.g-sous.b);
	float toit=smoothstep(3.84,5.08,p.y)*smoothstep(-.116,.731,n.y)*(1.-vert);
	float argile=smoothstep(1.284,1.926,sous.r/max(.032,sous.g));
	float tige=1.-smoothstep(.063,.22,valeur(sous));
	vec3 ton=mix(sous,diffus,.13);
	ton*=mix(vec3(.139,.175,.191),vec3(1.63,1.588,1.511),toit)*maison+vec3(1.-maison);
	ton=mix(ton,sous*vec3(.113,.145,.096),vert*.87);
	float blanc=smoothstep(.15,.644,valeur(sous));
	vec3 lait=vec3(1.082,1.091,1.043)*(blanc*.671+.299);
	ton=mix(ton,mix(lait,sous*vec3(.958,.772,.563),argile),maison*toit*.486);
	ton=mix(ton,vec3(.027,.043,.049),tige*maison*.38);
	ton=mix(ton,sous*vec3(1.13,1.16,1.227),max(avenue*(1.-bosquet),place)*.9);
	ton=mix(ton,sous*vec3(.848,1.312,1.041),eau*(1.-smoothstep(-.015,.3,p.y)));
	ton=mix(ton,sous*vec3(.338,.524,.271),bosquet*vert);
	float voie=avenue*(1.-.922*smoothstep(1.391,4.52,p.y))*(1.-eau);
	ton=mix(ton,vec3(.947,.882,.722)*(.762+.382*valeur(sous)),voie*.771);
	ton=mix(ton,vec3(.678,.638,.575)*(.611+.632*valeur(sous)),place*(1.-smoothstep(.384,2.52,p.y))*.853);
	if (galerie>.002) {
		float toit_rouge=smoothstep(21.981,23.296,p.y)*(1.-smoothstep(2.861,8.911,abs(217.-horloge))*.31);
		vec3 tuile=vec3(.443,.104,.051)*(.791+.617*valeur(sous)+.101*n.x);
		ton=mix(ton,mix(ton*vec3(.762,.74,.503),tuile,toit_rouge),galerie);
	}
	if (crete>.0) ton=mix(ton,murs(p,n,sous,x,rho),crete);
	float bord=smoothstep(4974.,4987.,rho);
	ton=mix(ton,vec3(.153,.473,.043)*(.689+.885*grain(p.xz*.0067)),bord*fenetre(p.y,-2.3,.77,.67));
	ton=mix(ton,sous*.283,bord*(1.-smoothstep(-4.3,-1.2,p.y)));
	float route=(1.-smoothstep(16.7,22.17,x))*fenetre(z,4902.,4997.,2.81)*(1.-smoothstep(.921,3.8,p.y));
	ton=mix(ton,vec3(.923,.868,.738)*(.932+grain(p.xz*.0134)*.286),route*.874);
	ton=mix(ton,vec3(.119,.287,.043)*(.791+.493*grain(p.xz*.00441)),(1.-smoothstep(.42,.93,p.y))*fenetre(rho,4931.,4997.,.581)*(1.-route)*.849);
	float aube=smoothstep(20.,241.,4174.-z)*(1.-smoothstep(1.,2750.,x))*.027;
	float voile=smoothstep(3112.,5021.,6897.-z);
	vec2 v=p.xz-vec2(2365.,2437.);
	float bande=smoothstep(84.,1912.,-v.y)*(1.-smoothstep(410.,1980.,abs(v.x)));
	vec3 lumiere=vec3(.407,.859,.944)*.43+vec3(.575,.604,.573)*.537;
	float ecrin=smoothstep(.062,.371,p.y)*(1.-smoothstep(5.33,6.37,p.y));
	float rue_fine=maison*(1.-vert)*(1.-ecrin)*smoothstep(-3.,.299,p.y);
	float lumiere_rue=grain(p.xz*.000826)*.062+rue_fine*.126;
	ton+=vec3(.236,.213,.221)*maison*lumiere_rue;
	ton=mix(ton,sous*vec3(.733,.896,.852)+vec3(.066,.043,.039),toit*argile*maison*.587);
	ton=mix(ton,vec3(.072,.268,.086)*(.447+.671*valeur(sous)),bosquet*(1.-vert)*(1.-eau)*(1.-smoothstep(2.4,4.4,p.y))*.417);
	ton=mix(ton,vec3(.723,.673,.586)*(.861+.619*valeur(sous)),fenetre(x,209.,228.,2.)*fenetre(z,3950.,4161.,13.)*(1.-smoothstep(.508,2.38,p.y))*.899);
	float ile=eau*fenetre(p.y,-1.106,.013,.081);
	ton=mix(ton,vec3(.156,.311,.043)*(.836+grain(p.xz*.011)*.666),ile*.824);
	float allee=eau*fenetre(z,4053.,4068.,9.2)*smoothstep(-.58,-.33,p.y)*(1.-smoothstep(1.37,1.85,p.y));
	ton=mix(ton,vec3(.934,.87,.688),allee*.571);
	float reflet=eau*(1.-smoothstep(-1.264,-1.053,p.y));
	ton=mix(ton,vec3(.049,.47,.424)*(.716+.405*grain(p.xz*vec2(.00091,.013)))+sous*.216,reflet*.837);
	ton+=vec3(.098,.279,.124)*reflet*pow(grain(p.xz*vec2(.00161,.0162)),4.);
	float lueur=aube+pow(1.-smoothstep(0.,964.,length(p.xz-vec2(2771.,2204.))),2.1)*.27;
	lueur+=.229*pow(1.-smoothstep(0.,218.,horloge),2.);
	lueur*=1.-.931*palais;
	lueur+=.392*bande;
	ton*=mix(.51,1.17,soleil_haut);
	ton=mix(ton,lumiere,(.002+.131*voile+.021*ciel_ouvert)*soleil_haut);
	float parvis=(1.-smoothstep(11.,13.,x))*fenetre(z,3267.,3293.,3.);
	float flanc=smoothstep(3280.,3361.,z)*place*fenetre(p.y,2.,55.,5.73);
	float hauts=fenetre(p.y,57.,69.,.761);
	float bronze=smoothstep(.03,.89,valeur(sous));
	ton=mix(ton,ton*.366+vec3(.129,.138,.119),flanc*(1.-galerie)*.814);
	ton=mix(ton,ton*vec3(.907,1.011,.776)+vec3(.164,.193,.111)*bronze,parvis);
	ton=mix(ton,mix(vec3(.114,.077,.046),vec3(.938,.911,.834),smoothstep(.417,.768,valeur(sous))),hauts*parvis);
	ton=mix(ton,ton*vec3(.27,.317,.204),galerie*(1.-smoothstep(12.,17.9,p.y))*.813);
	ton+=vec3(.798,1.439,1.337)*(lueur+.112*voile)*soleil_haut;
	ton=mix(ton,vec3(.187,.244,.268),.222*(1.-soleil_haut));
	ton=mix(ton,0.666*ton+vec3(.274,.307,.324)*valeur(ton),.793-.267*soleil_haut);
	ton+=vec3(.021,.017,.024)*tige*(1.-soleil_haut);
	ton=mix(ton,ton*vec3(.557,.823,.726)+vec3(.012,.068,.075),palais*soleil_haut);

	vec3 ombre_portee=vec3(.019,.087,.011)*(.443+.636*grain(p.xz*.00743));
	float plantation=fenetre(z,3882.,4247.,19.43)*(1.-smoothstep(277.,298.,x))*(1.-eau);
	ton=mix(ton,ombre_portee+ton*.323,plantation*(1.-avenue)*.642);
	vec3 final=mix(base,ton,quartier);
	final+=vec3(.094,.221,.196)*(1.-quartier)*soleil_haut*smoothstep(1638.,2861.,d);

	float ete_actif=smoothstep(862.,1984.,d)*soleil_haut;
	final+=ete(oeil,r,d,p,x)*ete_actif;
	if (soleil_haut<.991) final+=irisation(oeil,r,d)*(1.-soleil_haut);
	float degrade=1.-smoothstep(.008,.113,-r.y);
	vec2 azur=r.xz/(1.498+r.y);
	float coton=grain(azur*.96+vec2(.000087*TIME,.106))*.734+.266*grain(r.xy*5.176);
	final=mix(final,vec3(.345,.806,.866)*(.867+.664*coton)+vec3(.087,.211,.147),degrade*soleil_haut*.77);
	float brume_sol=smoothstep(2086.,3542.,d)*.164;
	if (r.y<.0) final+=vec3(.186,.097,.04)*brume_sol*soleil_haut;
	final=mix(final,base,smoothstep(.13,.91,soir));
	ALBEDO=max(vec3(.001),final);
	ALPHA=zone;
}
