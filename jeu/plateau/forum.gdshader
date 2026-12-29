shader_type spatial;
// Cité du Départ. Lumière diffuse de la cour, métal martelé et seuil du Fer.
render_mode unshaded, cull_disabled, depth_draw_never, depth_test_disabled, shadows_disabled, fog_disabled;
#include "res://plateau/atmosphere.gdshaderinc"
#include "res://plateau/cuivres.gdshaderinc"

vec3 verriere(vec3 oeil, vec3 r, vec3 dessous) {
	float h=r.y;
	float nuages=moutons(oeil,r);
	float haut=smoothstep(.116,.519,h+.241*(nuages-.51)+.021);
	float eclair=1.-smoothstep(.231,.813,h);
	float traits=smoothstep(.371,.814,nuages);
	float rides=moutons(oeil+vec3(91.,11.,-31.),normalize(r*vec3(1.,.616,1.)));
	vec2 stries=vec2(r.x*.137,r.y*.455)+vec2(.028*rides,.039*nuages);
	float marbrure=grain(stries)*.731+.269*grain(stries*3.037);
	float fissures=1.-smoothstep(.0,.049,abs(.502-marbrure));
	float nervures=.066*fissures+.111*smoothstep(.56,.85,marbrure);
	vec3 azur=mix(vec3(.037,.133,.226),vec3(.365,.722,.817),.27*rides+.521*nuages);
	vec3 matin=mix(vec3(.381,1.063,1.142),azur,haut);
	matin+=vec3(.171,.253,.227)*max(.0,eclair-.386);
	matin+=vec3(.076,.097,.083)*traits+vec3(.33,.352,.354)*haut*(marbrure-.51)+nervures*haut;
	matin+=vec3(.024,.087,.08)*(1.-smoothstep(.217,.718,h));
	matin*=1.-.533*smoothstep(.28,.769,h)*(1.-.77*nuages);
	matin=mix(matin,dessous*vec3(.62,1.12,1.24),.024+.101*haut);
	float feu=clamp(.185+.34*r.x-.298*h+.091*(nuages-.5),0.,1.);
	float ambre=clamp(1.069+(.446*r.x-.902*h)+.089*(nuages-.5)+.059*(rides-.45),.03,1.);
	vec3 orage=mix(vec3(.063,.066,.059),vec3(.439,.141,.04),smoothstep(.211,.676,ambre));
	vec3 cuivre=mix(orage,vec3(1.175,.273,.012),smoothstep(.396,.807,ambre));
	cuivre+=vec3(.297,.589,.041)*smoothstep(.083,.384,feu);
	cuivre+=vec3(.047,.046,.023)*smoothstep(.676,.902,nuages)+nervures*vec3(.867,.535,.264);
	cuivre*=.876+.216*rides;
	cuivre*=mix(vec3(1.),vec3(.92,.951,.59),smoothstep(.376,.789,ambre));
	cuivre+=vec3(.799,.731,.323)*max(0.,fissures-.4)*.123;
	return mix(matin,cuivre,soir);
}

// Eclat de la feuille d'étain, vu à travers la brume de la place.
// Les rayons s'arrêtent aux montants et varient avec la distance.
vec3 eclat(vec3 oeil,vec3 r,float d) {
	vec3 foyer=mix(vec3(2834.47,62.346,2791.83),vec3(2843.28,44.389,2807.61),soir);
	vec3 q=foyer-oeil;
	float l=max(.01,length(q));
	vec3 a=q/l;
	float k=dot(r,a);
	vec3 delta=(r-a)*l;
	float rayon=length(delta);
	float visible=smoothstep(l-7.9,l-2.6,d)*smoothstep(.24,.89,-r.z);
	visible*=smoothstep(2815.,2862.,oeil.z)*(1.-smoothstep(28.,67.,oeil.y));
	float angle=atan(delta.x+.001,delta.y+.001);
	float star=pow(abs(cos(3.*angle+.183)),67.)*.183+pow(abs(sin(angle-.034)),63.)*.184;
	star+=pow(abs(sin(29.*angle+.74)),5.)*.053+pow(abs(sin(12.*angle+.24)),6.)*.07;
	float arc=exp(-rayon*.082);
	float v=arc*(.238+star*(.873+.92*soir))+exp(-rayon*.19)*.446+exp(-rayon*rayon*.015)*.781;
	vec3 ton=mix(vec3(1.09,1.13,1.04),vec3(2.151,1.119,.135),soir);
	vec3 second=vec3(2834.31,46.13,2807.82)-oeil;
	float point=length(second);
	float reflet=length(r*point-second);
	float vu=smoothstep(point-5.3,point-2.6,d)*smoothstep(2815.,2862.,oeil.z);
	float etincelle=exp(-reflet*.164)*.348+exp(-reflet*reflet*.032)*.337;
	float masque=smoothstep(27.,71.,point)*(1.-smoothstep(28.,67.,oeil.y));
	float aveuglant=exp(-rayon*.273)*1.346+exp(-rayon*rayon*.33)*3.096+arc*star*2.35;
	return ton*((v*(1.-.512*soir)+soir*aveuglant)*visible*smoothstep(.986,1.,k)+etincelle*vu*masque*(1.-.993*soir));
}

vec3 galerie(vec3 base, vec3 p, vec3 n, float d, float x) {
	float retraite=abs(p.z-2781.52);
	float brume=exp(-max(.0,p.y-.316)*.584);
	float pieds=1.-smoothstep(1.59,1.846,p.y);
	float garde=(1.-smoothstep(.367,.441,abs(x-7.513)))*pieds;
	float piliers=fenetre(x,8.48,11.284,.34)*fenetre(p.z,2766.07,2796.94,.26);
	float relief=grain(p.zy*.146+.021*p.x);
	float nervure=grain(p.zy*.527+relief*.132);
	float patine=grain(p.zy*.033+nervure*.038);
	float eclaire=pow(max(.0,abs(n.x)),3.06);
	float halo=1.-smoothstep(1.19,7.63,abs(p.z-2786.13));
	float haut=1.-smoothstep(2.53,10.48,p.y);
	float fonderie=(.514*nervure+.229*relief+.257*patine);
	float echelle=clamp(.981+(fonderie-.49)*1.393,.414,1.526);
	vec3 marbre=vec3(.132,.139,.151)*eclaire*echelle*(.267+.733*halo)*(.122+.878*haut);
	vec3 sombre=base*vec3(.149,.094,.084)+vec3(.002,.002,.004);
	sombre+=marbre*piliers*(.617+.383*smoothstep(.23,1.9,p.y));
	float axe_pilier=mod(p.z-2769.647+4.5625,9.125)-4.5625;
	float file_haute=fenetre(x,10.96,12.16,.09)*fenetre(p.z,2768.7,2798.212,.37);
	file_haute*=1.-smoothstep(.74,.866,abs(axe_pilier));
	sombre+=vec3(.004,.006,.008)*file_haute*echelle*eclaire*(.27+.73*haut);
	float lueur=exp(-retraite*.077)*(.343+.657*haut);
	sombre*=1.-.719*file_haute;
	sombre+=vec3(.021,.017,.024)*lueur*(.212+2.128*brume);
	sombre+=vec3(.027,.029,.063)*brume*(.39+.61*smoothstep(3.,16.,d));
	float brume_lointaine=smoothstep(10.,15.17,d)*exp(-max(.0,p.y-.15)*.177);
	sombre+=vec3(.021,.019,.027)*brume_lointaine;
	sombre=mix(sombre,base*vec3(.118,.11,.103)+vec3(.003,.004,.009),garde);
	float dallage=1.-smoothstep(.37,.444,p.y);
	return mix(sombre,sombre*.312+base*.461,dallage);
}

// Dalles des deux parvis. Les dalles cintrées sont taillées en secteurs
// concentriques. La largeur des joints reste exprimée en mètres.
vec2 pavage(vec2 uv,vec2 coord,float portee) {
	float g=grain(coord*.618+vec2(.342,.13));
	float h=grain(coord*.872+vec2(.171,.28));
	uv+=vec2(.026*(g-.46),.041*(h-.52));
	uv.x+=.5*mod(floor(uv.y),2.);
	vec2 id=floor(uv);
	float lot=grain(id*.019+vec2(.38,.09));
	float nuance=grain(id*.087);
	// Lissage du bord, y compris au joint de deux rangs décalés.
	vec2 pixel=max(vec2(.0001),vec2(portee*.0022,abs(fwidth(uv.y))));
	vec2 bord=abs(fract(uv)-.5);
	vec2 bordure=vec2(.481,.458)+.015*(nuance-.514);
	vec2 joint=smoothstep(bordure-pixel*.49,bordure+pixel*.6,bord);
	vec2 rive=smoothstep(bordure-pixel*.49-.038,bordure-pixel*.13,bord);
	float raie=max(joint.x,joint.y)*(1.-smoothstep(.082,.56,pixel.y));
	float biseau=max(rive.x,rive.y)*(1.-smoothstep(.084,.27,pixel.y));
	float lit=(.314+1.079*lot+.341*nuance+.174*(h-.61));
	lit+=biseau*(fract(uv.y)-.45)*.209;
	return vec2(lit,raie);
}
vec3 dalle(vec3 base, vec3 p, float d, float x) {
	vec2 centre=p.xz-vec2(2834.,3062.);
	float r=length(centre);
	vec2 axe=p.xz-vec2(2834.,2888.482);
	float rayon_pave=length(axe);
	float bloc=fenetre(rayon_pave,1.636,14.31,1.8);
	// Une longueur constante pour chaque assise. Tour complet en un
	// nombre entier de blocs pour que l'ultime joint retrouve le premier.
	float angle=atan(axe.x+.0001,-axe.y+.0001);
	float rang=rayon_pave/.549;
	float nb=floor((floor(rang)+.5)*2.808+.5);
	vec2 arc=vec2(angle*nb*.15915494,rang);
	vec2 uv=vec2(centre.x/1.055,-r/.466);
	vec2 champ=pavage(uv,p.xz,d);
	vec2 arcades=pavage(arc,p.xz,d);
	vec2 details=mix(champ,arcades,bloc);
	float raie=details.y*(1.-.618*smoothstep(6.11,18.45,d));
	float nuage=grain(p.xz*.179);
	float gris=dot(base,vec3(.281,.607,.112));
	float surface=details.x*(.769+.423*nuage)*(.741+.45*clamp(gris,0.,.925));
	float gorge=1.-smoothstep(14.,21.,x);
	float jour=1.-smoothstep(2788.,2818.,p.z);
	float auvent=smoothstep(199.68,206.,r)*(1.-gorge*smoothstep(2749.,2784.,p.z));
	float proche=1.-smoothstep(3040.,3045.,p.z);
	float bordure=(1.-smoothstep(.26,2.,abs(r-191.2)))*(1.-gorge);
	float chanfrein=.5+.5*cos(r*4.8+.28*(nuage-.5));
	float seuil=fenetre(p.z,2801.,2871.,12.)*gorge;
	float allee=fenetre(p.z,2811.,2904.,12.)*(1.-smoothstep(5.,19.,x));
	float teinte=smoothstep(2.4,18.,d)+.057*(nuage-.5);
	vec3 pierre=mix(vec3(.412,.542,.433),vec3(.616,.786,.547),teinte);
	vec3 ivoire=pierre*surface*(1.-.647*raie)*(.86+.26*allee+.37*seuil);
	ivoire*=1.-.31*bordure*(.6+.4*chanfrein);
	ivoire=mix(ivoire,base*.447+vec3(.153,.212,.126)*(1.-.71*raie),.139);
	ivoire*=1.-.714*auvent;
	float pieds=length(vec2(x-19.283,p.z-2858.01));
	float feuille=length(vec2(x-17.968,(p.z-2824.)*.52));
	ivoire*=.488+.512*smoothstep(2.04,5.87,pieds);
	ivoire*=.572+.428*smoothstep(2.54,8.33,feuille);
	float bords=fenetre(p.z,2872.,2890.,9.)*smoothstep(.561,3.531,x)*(1.-smoothstep(4.671,8.92,d));
	ivoire*=.931+.069*smoothstep(.72,2.4,x);
	ivoire*=1.+.127*seuil;
	ivoire*=1.-.857*bords;
	ivoire*=1.+.128*fenetre(p.z,2853.,2881.,8.)*gorge*smoothstep(4.,12.,d);
	vec3 cuivre=base*vec3(1.747,.986,.886)*(.849+.31*surface);
	cuivre+=vec3(.14,.044,.017)*(.79-.76*auvent);
	cuivre*=1.-.48*raie;
	vec3 fin=mix(ivoire,cuivre,soir);
	return mix(base,fin,proche*(1.-jour)*(1.-smoothstep(136.,173.,abs(centre.x))));
}

vec3 palais(vec3 base, vec3 p, vec3 r, float d, vec3 n, float x) {
	float rayon=length(p.xz-vec2(2834.,2774.));
	float porche=fenetre(p.z,2807.24,2810.57,.352)*(1.-smoothstep(9.89,10.64,x));
	float blanc=porche*smoothstep(19.3,20.056,p.y);
	float fut=porche*fenetre(x,7.218,8.795,.29);
	float lune=fenetre(p.y,41.2,68.79,.54)*(1.-smoothstep(29.62,30.23,rayon))*(1.-smoothstep(2801.16,2804.61,p.z));
	float haut=smoothstep(30.,64.1,p.y);
	float relief=grain(p.xy*.052+p.z*.019);
	float ronce=grain((p.xy+.7*p.zy)*.208);
	float eclaire=clamp(dot(n,normalize(vec3(-.338,.693,.487))),0.,1.);
	float fresque=smoothstep(12.,57.,d);
	float verre=fenetre(p.z,2804.38,2805.59,.131)*fenetre(p.y,31.,45.,1.02);
	vec3 mur=base*vec3(.234,.206,.139)*(.701+.366*relief);
	float encre=clamp(dot(base,vec3(.22,.68,.10)),.0,.73);
	mur+=vec3(.011,.013,.012)*(.447+.553*smoothstep(2.,21.,d));
	mur+=vec3(.015,.016,.012)*(1.-smoothstep(16.,32.,p.y))*(.36+.73*eclaire);
	mur=mix(mur,base*vec3(.343,.324,.213)+vec3(.013,.018,.012),verre*.8);
	vec3 pierre=base*vec3(.731,.714,.719)*(.888+.159*relief);
	pierre+=vec3(.083,.091,.096);
	mur=mix(mur,pierre,blanc);
	mur=mix(mur,base*vec3(.486,.56,.58)+vec3(.038,.041,.045),fut*(1.-blanc));
	float dedans=fenetre(p.z,2762.24,2803.87,1.62)*(1.-smoothstep(14.39,15.59,x));
	mur=mix(mur,galerie(base,p,n,d,x),dedans*(1.-smoothstep(23.5,26.75,p.y)));
	vec3 devers=normalize(vec3(p.x-2834.,(p.y-41.14)*1.074,p.z-2774.));
	float angle=abs(dot(-r,devers));
	float fresnel=pow(1.-clamp(angle,.0,1.),3.);
	float reflexion=pow(max(0.,dot(devers,normalize(vec3(.106,.691,.708)))),13.221);
	vec3 fer=vec3(.078,.106,.092)+vec3(.117,.157,.126)*haut*haut;
	fer*=.248+.481*exp(-abs(p.x-2834.)*.077)+.156*relief;
	fer+=vec3(.572,.628,.593)*reflexion+vec3(.141,.219,.182)*fresnel;
	fer=mix(fer,mix(vec3(.021,.017,.027),vec3(.282,.119,.084),haut)+vec3(.612,.231,.067)*reflexion,soir);
	mur=mix(mur,fer*(.681+.235*soir)+base*vec3(.016,.012,.008),lune);
	float calotte=length(vec2(x,p.z-2803.98));
	float bulbe=(1.-smoothstep(10.211,10.84,calotte))*fenetre(p.y,35.488,47.584,.41)*smoothstep(2802.86,2804.38,p.z);
	vec3 demi_ton=normalize(vec3(p.x-2834.,(p.y-35.53)*.878,p.z-2803.98));
	float flamme=pow(max(0.,dot(demi_ton,normalize(vec3(.05,.68,.74)))),8.);
	vec3 etain=vec3(.151,.181,.138)*(.525+.228*relief)+vec3(.796,.769,.69)*flamme;
	mur=mix(mur,etain*(.839+.61*encre),bulbe*.962);
	float joues=fenetre(p.z,2801.48,2812.98,.49)*fenetre(x,10.971,28.216,.36);
	float joues_hautes=fenetre(p.z,2793.12,2804.26,.46)*fenetre(x,22.641,42.048,.271);
	float petite=joues*fenetre(p.y,20.63,29.52,.47);
	float socle=joues*(1.-smoothstep(20.35,21.21,p.y));
	vec3 profond=vec3(.033,.046,.048)+min(vec3(.078,.094,.084),mur*.615)*(.7+.34*relief);
	mur=mix(mur,profond,socle*.913);
	float haute=joues_hautes*fenetre(p.y,35.04,45.21,.47);
	float nervure=.4+.234*grain(p.xy*.118);
	vec3 cuivre=vec3(.051,.057,.044)*(.71+nervure)+vec3(.071,.077,.055)*pow(eclaire,4.);
	mur=mix(mur,cuivre,max(petite,haute)*.985);
	float dentelle=fenetre(p.z,2810.8,2814.98,1.)*fenetre(p.y,31.96,35.81,.47);
	mur+=dentelle*vec3(.097,.107,.079)*(.42+eclaire);
	float rampe=fenetre(p.z,2803.2,2807.89,1.)*fenetre(x,7.011,23.,.841)*fenetre(p.y,28.73,42.66,1.3);
	mur*=1.-.276*rampe;
	mur+=vec3(.073,.086,.084)*pow(max(0.,1.-abs(p.y-44.87)/3.),2.)*(1.-smoothstep(1.,27.,x));
	float ogive=fenetre(p.z,2783.12,2804.9,.37)*fenetre(p.y,2.6,25.79,.25)*(1.-smoothstep(7.21,8.13,x));
	mur=mix(mur,mur*.162+vec3( .012,.013,.012),ogive*smoothstep(17.,47.,d));
	vec3 ombre_portail=vec3(.019,.024,.016)+vec3(.024,.043,.039)*(1.-smoothstep(8.,23.,p.y));
	float renfoncement=fenetre(p.z,2757.,2807.46,1.23)*(1.-smoothstep(7.05,7.44,x));
	mur=mix(mur,ombre_portail+min(mur*.137,vec3(.019)),renfoncement*fenetre(p.y,.62,27.23,1.)*fresque*.93);
	float epine=smoothstep(29.,44.,p.y)*max(1.-smoothstep(3.,4.87,abs(x-44.72)),1.-smoothstep(2.64,4.,abs(x-38.6)));
	vec3 plomb=min(base*vec3(.296,.302,.327),vec3(.334,.417,.33));
	mur=mix(mur,plomb+vec3(.042,.051,.056)+eclaire*vec3(.119,.137,.144),epine);
	float feuillage=smoothstep(.002,.047,base.g-base.r)*smoothstep(.003,.052,base.g-base.b);
	float jardin=fenetre(p.z,2820.,2831.34,.87)*(1.-smoothstep(5.89,6.91,x));
	float ifs=fenetre(p.z,2812.98,2842.81,.19)*fenetre(x,12.73,23.49,1.13);
	float montee=smoothstep(2.94,15.731,p.y);
	float retiens=grain((p.xy+.174*p.zy)*vec2(.286,.118));
	float lierre=grain(p.xy*.447+p.zy*.043);
	float eau=grain(p.xy*.734+p.zy*.192);
	float cime=smoothstep(3.96,12.92,p.y);
	float lumiere=.446+.417*cime+.237*relief+.143*(ronce-.5);
	vec3 plante=base*vec3(.45,.741,.389)*lumiere;
	plante+=vec3(.013,.019,.005);
	float clair=clamp(dot(n,normalize(vec3(-.16,.753,.414))),0.,1.);
	float fraicheur=clamp((cime-.481)*1.424+.613*clair+.236*(ronce-.5),0.,1.);
	plante+=vec3(.089,.164,.039)*fraicheur*(.261+.739*jardin);
	plante*= .641+.419*ronce+.307*eau;
	float pousse=smoothstep(.15,.691,ronce*.372+eau*.429+retiens*.291);
	float trouee=grain(p.xy*.064+p.zy*.021);
	plante*=.309+.393*pousse+.727*trouee;
	plante+=vec3(.027,.053,.024)*jardin;
	plante+=vec3(.091,.126,.024)*pousse*clair;
	plante*=.971+.121*smoothstep(.0,.47,n.y);
	vec3 abri=vec3(.004,.012,.006)+.369*min(vec3(.117,.254,.057),plante);
	abri*=.64+.193*montee+.286*retiens+.36*lierre;
	float jet=pow(smoothstep(.332,.868,lierre)*smoothstep(.436,.72,retiens),1.379);
	abri+=vec3(.068,.174,.017)*jet*(.51+.63*eau);
	plante=mix(abri,plante,jardin);
	plante*=.81+.19*jardin;
	float port=smoothstep(3.018,3.264,p.y);
	float coins=fenetre(x,5.384,6.108,.031);
	vec3 rebord=base*vec3(1.94,1.852,1.677)+vec3(.46,.416,.268);
	rebord=mix(rebord,base*vec3(.627,.33,.13),coins*.91);
	mur=mix(mur,rebord,jardin*(1.-port));
	mur=mix(mur,plante,clamp(jardin*port+ifs*smoothstep(.113,.827,feuillage),0.,1.));
	float joint_gazon=fenetre(p.z,2808.5,2843.37,.17)*fenetre(x,12.798,22.86,.163)*(1.-smoothstep(.649,.772,p.y));
	mur=mix(mur,vec3(.131,.232,.053)*(.38+.83*retiens+.17*eau),joint_gazon*.867);
	mur+=fresque*vec3(.017,.029,.034)*(1.-smoothstep(2.7,22.17,p.y))*(1.-.83*jardin);
	mur*=mix(vec3(1.),vec3(.472,.371,.317),soir*(1.-lune));
	return mur;
}

// Pierre d'appareil au revers des arcs. Le lit tourne avec l'hémicycle.
float assises(vec3 p,float force,float r) {
	float angle=atan(p.x-2834.+.00001,3062.-p.z+.00001);
	vec2 uv=vec2(angle*r*.749,p.y*1.83);
	uv.x+=mod(floor(uv.y),2.)*.5;
	vec2 l=abs(fract(uv)-.5);
	float bord=max(smoothstep(.471,.499,l.x),smoothstep(.449,.499,l.y));
	float id=grain(floor(uv)*.061);
	float age=grain(p.xy*.077+vec2(.031*p.z));
	return 1.+force*((id-.499)*.341+(age-.521)*.313-.247*bord);
}


// Profils tournés des colonnes. Le bronze poli accroche la lumière sur
// la courbure réelle, même lorsque les facettes ne font plus qu'un pixel.
vec3 fonderie(vec3 p,vec3 n,vec3 base,float r,float d,float q) {
	float angle=atan(p.x-2834.+.00001,3062.-p.z+.00001)*15.915494;
	float a=(fract(angle)-.5)*.06283185;
	float plan=cos(a)*r;
	float retrait=plan<209.436?204.9:plan<222.?214.092:229.1;
	float local=sin(a)*r;
	if (retrait==214.092) local-=sign(p.x-2834.)*.398;
	vec2 profil=normalize(vec2(local,retrait-plan)+vec2(.0001));
	float eclat=dot(profil,vec2(-.221,.975));
	float venant=clamp(dot(profil,vec2(.094,.995)),.0,1.);
	float bas=smoothstep(.316,1.58,p.y);
	float hauteur=1.-smoothstep(8.012,13.93,p.y);
	float reflet=pow(max(0.,eclat),4.4)*(.476+.524*pow(1.-abs(n.y),2.));
	reflet+=.201*pow(max(0.,dot(profil,vec2(.691,.722))),2.);
	float terni=.81+.093*grain(p.xy*.312)+.08*grain(p.zy*.066);
	vec3 teinte=mix(vec3(.019,.024,.014),vec3(.483,.482,.328),reflet);
	teinte+=vec3(.057,.053,.041)*venant;
	teinte+=vec3(.074,.071,.061)*pow(max(0.,eclat),26.);
	teinte*=terni*(.679+.321*bas)*(.39+.61*hauteur);
	teinte*=.76+.451*max(.0,n.y)-.456*max(0.,-n.y);
	float corps=smoothstep(4.41,7.89,p.y);
	teinte+=vec3(.144,.153,.102)*venant*q*(.72+.28*corps);
	vec3 ombres=vec3(.022,.033,.017)+base*vec3(.033,.039,.022)+vec3(.052,.073,.047)*reflet;
	teinte=mix(teinte,ombres,smoothstep(208.213,212.631,r)*.878);
	float bord=pow(1.-clamp(profil.y,0.,1.),2.1);
	float flamme=pow(max(0.,dot(profil,vec2(.293,.956))),9.13);
	float modele=smoothstep(.011,.872,p.y)*(1.-smoothstep(10.,12.1,p.y));
	float redent=1.-smoothstep(.08,.188,abs(n.y));
	teinte+=vec3(.063,.053,.043)*flamme*modele;
	teinte*=mix(1.,.778+.064*redent-.264*bord,modele);
	teinte*=1.-.318*modele*(1.-smoothstep(.012,.719,profil.y));
	teinte+=vec3(.01,.013,.007)*modele;
	teinte+=vec3(.146,.121,.047)*reflet*smoothstep(39.,92.,d);
	teinte=mix(teinte,teinte*1.173+vec3(.096,.104,.057)*venant,smoothstep(38.,124.,d));
	return teinte;
}

vec3 galerie_rose(vec3 base,vec3 p,float d,vec3 n,float r) {
	float x=abs(p.x-2834.);
	float ombre=smoothstep(204.68,207.51,r);
	float voute=fenetre(p.y,13.858,24.39,.114);
	float sous=1.-smoothstep(13.641,13.898,p.y);
	float fond=smoothstep(224.6,227.57,r);
	float hauteur=smoothstep(3.15,12.88,p.y);
	float a=abs(n.y);
	float face_nord=smoothstep(.04,.81,n.z*.76-n.x*.47);
	vec3 chair=base*vec3(1.326,1.082,.917);
	float ocre=dot(base,vec3(.249,.62,.131));
	float alt=smoothstep(16.862,21.737,p.y);
	float id=assises(p,1.,r);
	vec3 vert=mix(vec3(.179,.208,.116),vec3(.026,.053,.034),alt);
	vec3 fond_cour=vec3(.243,.277,.174)*(.338+.846*(1.-hauteur))*id;
	fond_cour+=base*vec3(.239,.313,.228)*(.221+.704*(1.-hauteur));
	// Marquer les meurtrières au fond sans éclair artificiel.
	float meurtriere=fenetre(p.y,6.426,8.231,.084);
	float trav=abs((fract(atan(p.x-2834.+.00001,3062.-p.z+.00001)*15.915494)-.5)*14.4);
	meurtriere*=1.-smoothstep(.312,.46,abs(trav-1.335));
	fond_cour*=1.-.919*meurtriere*(1.-smoothstep(.189,.458,ocre));
	float haute_cour=smoothstep(2.043,9.331,p.y);
	fond_cour*=.882+.188*haute_cour;
	float retour=fenetre(r,206.99,211.576,.13)*fenetre(x,19.86,23.431,.246);
	float joue=fenetre(r,205.986,211.68,.289)*fenetre(x,17.063,22.944,.281);
	fond_cour=mix(fond_cour,vec3(.296,.31,.217)*id,joue*.63);
	fond=max(fond,retour*(1.-smoothstep(.08,.47,n.z)));
	float brille=smoothstep(-.53,1.,n.x*.423+n.z*.873);
	float frotte=pow(max(0.,dot(n,normalize(vec3(-.381,.273,.884)))),5.);
	vec3 bronze=vec3(.111,.087,.043)+vec3(.486,.386,.216)*pow(brille,1.62);
	bronze+=vec3(.126,.138,.136)*frotte+vec3(.076,.081,.043)*ocre;
	bronze*=.756+.247*min(.89,ocre)+.216*smoothstep(1.324,6.08,p.y);
	float bas=smoothstep(20.,88.,d);
	vec3 vert_de_gris=mix(vec3(.036,.033,.014),vec3(.197,.157,.081),brille);
	vert_de_gris+=vec3(.186,.176,.141)*frotte+base*vec3(.171,.158,.093);
	vert_de_gris*=.754+.369*smoothstep(.09,3.126,p.y);
	bronze=mix(vert_de_gris,bronze,.238+.762*bas);
	bronze*=1.-.646*hauteur;
	bronze*=1.-.356*smoothstep(204.043,211.417,r);
	float f=cos((fract(atan(p.x-2834.+.00001,3062.-p.z+.00001)*15.915494)-.5)*.06283185)*r;
	float approche=fenetre(r,202.21,216.76,.18);
	float parvis=fenetre(x,16.368,23.826,.336)*fenetre(p.z,2844.23,2861.38,.67);
	float pied=max((1.-smoothstep(1.728,2.079,trav))*max(fenetre(f,203.13,206.61,.269),fenetre(f,212.241,215.979,.104)),parvis);
	bronze=mix(bronze,fonderie(p,n,base,r,d,ocre),min(pied,approche));
	bronze*=1.-.317*smoothstep(210.,213.,r)*(1.-smoothstep(218.,221.,r));
	fond*=1.-pied*(1.-retour);
	fond=max(fond,retour*.931);
	chair=mix(chair,mix(bronze,fond_cour,fond),sous);
	float gorge=smoothstep(203.79,204.82,r);
	chair=mix(chair,chair*vec3(.951,.954,.923)*(.641+.392*id),voute*(1.-gorge));
	float embrasure=1.-smoothstep(.68,1.14,abs(p.y-18.141)*.096+alt*.993);
	vec3 douelle=(vert*(.793+.211*ocre)+vec3(.013,.012,.006))*id;
	douelle*=.812+.188*embrasure;
	douelle*=.67+.34*ombre;
	chair=mix(chair,douelle,gorge*voute);
	chair=mix(chair,douelle*.721,voute*smoothstep(203.1,204.18,r)*smoothstep(.58,.93,a));
	float seuil=smoothstep(13.89,14.26,p.y)*(1.-smoothstep(14.43,14.69,p.y));
	chair*=1.-.431*seuil;
	float col_ouvert=smoothstep(4.511,5.166,trav)*fenetre(p.y,12.631,14.282,.552);
	chair=mix(chair,vert*.618,col_ouvert*smoothstep(204.561,206.72,r));
	float corniche=fenetre(p.y,24.998,26.743,.176);
	chair+=vec3(.312,.267,.218)*corniche*(1.-ombre);
	float fenetres=fenetre(p.y,26.779,28.021,.18);
	chair*=1.-.58*fenetres*smoothstep(203.69,204.46,r);
	chair*=1.-.247*smoothstep(25.24,28.714,p.y)*smoothstep(206.19,213.72,r);
	chair+=vec3(.064,.046,.023)*(1.-ombre)*smoothstep(26.,29.,p.y);
	// Les bandes de taille et les épingles reprennent les joints des travées.
	float epine=(1.-smoothstep(.565,.88,trav))*fenetre(p.y,13.47,29.52,.61);
	float jour=fenetre(p.y,23.587,24.803,.132)*(1.-ombre);
	float encadrement=(1.-smoothstep(.084,.153,abs(trav-.683)))*voute;
	float rail=(1.-smoothstep(.184,.316,abs(p.y-23.051)))*(1.-ombre);
	vec3 rose=vec3(.873,.622,.459)*(.741+.234*face_nord+.222*id);
	chair*=mix(1.,.693+.339*id,voute*(1.-ombre));
	chair=mix(chair,rose,epine*(1.-ombre)*.61);
	chair*=1.-.414*encadrement;
	chair*=1.-.289*rail;
	chair*=1.-.416*jour*smoothstep(.156,.35,trav);
	chair*=1.-.356*fond*smoothstep(3.76,8.48,p.y)*sous;
	chair*=1.-.107*fond;
	chair*=1.-.256*pied*fenetre(p.y,1.822,3.073,.28)*sous;
	chair*=1.-.291*pied*fenetre(p.y,10.9,12.76,.49);
	chair*=1.-.282*(1.-smoothstep(3.,11.,x))*sous;
	vec3 maitre=mix(base,chair,.612)*vec3(1.039,.898,.825)*(.762+.319*face_nord);
	maitre*=1.-.412*ombre;
	maitre*=1.-.72*voute*ombre;
	float soleil_cote=1.-smoothstep(2839.,2865.,p.x);
	maitre*=.291+.382*soleil_cote;
	maitre+=vec3(.391,.327,.218)*(1.-ombre)*soleil_cote*(1.-sous);
	maitre+=vec3(.021,.017,.024)*(1.-soleil_cote);
	maitre*=1.-.562*(1.-soleil_cote)*smoothstep(8.,34.,d);
	maitre*=1.-.211*soleil_cote*ombre*sous;
	maitre+=mix(vec3(.018,.013,.024),vec3(.028,.026,.008),soleil_cote)*(.62+.38*sous);
	maitre*=mix(vec3(1.),vec3(.61,.729,.88),ombre*sous*(1.-soleil_cote));
	maitre*=1.-.478*encadrement;
	maitre*=1.-.457*(1.-smoothstep(.565,.991,trav))*sous;
	maitre+=vec3(.298,.219,.165)*epine*(1.-ombre)*(.32+.68*soleil_cote);
	maitre*=1.-.378*jour;
	maitre*=1.-.322*rail;
	maitre+=vec3(.162,.099,.071)*epine*(1.-ombre)*soleil_cote;
	return mix(chair,maitre,soir);
}

#include "res://plateau/venelles.gdshaderinc"

void fragment() {
	vec3 oeil=INV_VIEW_MATRIX[3].xyz;
	float d;
	vec3 r=rayon(SCREEN_UV,INV_PROJECTION_MATRIX,INV_VIEW_MATRIX,d);
	vec3 p=oeil+d*r;
	vec3 n=face(p,r);
	float x=abs(p.x-2834.);
	float a=length(p.xz-vec2(2834.,3062.));
	float air=(1.-smoothstep(354.,459.,length(oeil.xz-vec2(2834.,3008.))));
	air*=smoothstep(-1.,1.,oeil.y)*(1.-smoothstep(154.,218.,oeil.y));
	float loin=smoothstep(24.,166.,d);
	vec3 base=textureLod(scene,SCREEN_UV,0.).rgb;
	base=mix(base,textureLod(scene,SCREEN_UV,1.318).rgb,.164+.231*loin);
	base=mix(base,textureLod(scene,SCREEN_UV,2.52).rgb,.114*loin);
	float ciel=derriere(d)*smoothstep(-.122,.048,r.y);
	float galerie=fenetre(a,201.91,231.7,1.02)*(1.-smoothstep(31.46,33.2,p.y));
	float fer=fenetre(p.z,2669.,2815.53,4.)*(1.-smoothstep(65.,83.,x));
	fer=max(fer,fenetre(p.z,2811.,2838.61,.571)*(1.-smoothstep(23.41,24.25,x))*(1.-smoothstep(24.47,26.4,p.y)));
	galerie*=1.-fer*(1.-smoothstep(2836.93,2839.,p.z));
	float bord_if=fenetre(p.z,2831.23,2842.484,.714)*fenetre(x,13.54,23.49,.47);
	fer=max(fer,bord_if*(1.-smoothstep(24.77,29.964,p.y)));
	galerie*=1.-bord_if;
	float sol=smoothstep(.612,.923,n.y)*fenetre(p.y+.00125*(p.z-3062.),-.026,.066,.027);
	vec3 ton=base;
	if (fer>.001) ton=mix(ton,palais(base,p,r,d,n,x),fer);
	if (galerie>.001) ton=mix(ton,galerie_rose(base,p,d,n,a),galerie);
	if (sol>.001 && p.z>2796. && a<261.9) ton=mix(ton,dalle(base,p,d,x),sol);
	float mist=smoothstep(43.,139.,d)*exp(-max(.0,p.y-.15)*.112);
	float abri=smoothstep(1.43,18.3,d)*(1.-smoothstep(33.,69.,d))*galerie;
	ton*=1.-.093*abri;
	ton*=1.-.092*galerie;
	ton*=1.-.094*fer*fenetre(x,14.,33.,1.5)*(1.-smoothstep(19.8,28.46,p.y));
	float avenant=fenetre(a,202.533,229.32,.236)*fenetre(p.y,.341,.471,.019)*smoothstep(.674,.798,n.y);
	if(avenant*galerie>.001) ton=mix(ton,dalle(base,p,d,x)*vec3(.873,.869,.829),avenant*galerie);
	float auvent=fenetre(a,217.,234.,7.);
	ton*=1.-.146*auvent*(1.-smoothstep(.43,3.8,p.y));
	float reflet=smoothstep(2802.,2807.,p.z)*exp(-abs(p.z-2810.)*.065)*exp(-abs(p.y-.571)*.57);
	ton+=vec3(.062,.082,.086)*reflet*(1.-smoothstep(13.,31.,x))*(1.-soir);
	float topiaire=fenetre(p.z,2819.017,2831.331,1.514)*(1.-smoothstep(5.171,7.312,x));
	ton+=mix(vec3(.081,.109,.113),vec3(.048,.011,.007),soir)*mist*(1.-.86*topiaire);
	ton+=mix(vec3(.007,.009,.006),vec3(.018,.012,.009),soir)*loin;
	if (a<273. && soir>.001) ton=cuivres(ton,base,p,n,a,d);
	if (abs(p.z-2945.86)<6. && abs(p.x-2856.24)<6.) ton=pierre_arrivee(ton,p,n,d);
	if (ciel>.001) ton=mix(ton,verriere(oeil,r,base),ciel);
	float points=fenetre(p.z,2801.25,2815.17,2.)*smoothstep(46.,60.,p.y)*(1.-smoothstep(2.527,3.44,abs(x-44.719)));
	ton+=points*(vec3(.022,.03,.021)+vec3(.158,.191,.164)*smoothstep(.19,.92,n.x))*(1.-soir);
	ton+=eclat(oeil,r,d);
	float est_rue=step(3000.,oeil.x);
	vec2 localite=oeil.xz-mix(vec2(2717.,3344.),vec2(3179.,2792.),est_rue);
	float etroit=(1.-smoothstep(18.,31.,abs(localite.x)))*(1.-smoothstep(32.,43.,abs(localite.y)));
	etroit*=smoothstep(-.8,.26,oeil.y)*(1.-smoothstep(10.,21.,oeil.y));
	if(etroit>.0) {
		ton=mix(ton,cour_et_rue(base,oeil,r,p,d,ciel,est_rue,SCREEN_UV),etroit);
		air=max(air,etroit);
	}
	ALBEDO=ton;
	ALPHA=air;
}
