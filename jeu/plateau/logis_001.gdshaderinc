// Tissus, enduits, bois et pierres des pièces habitées. Les mètres
// restent dans le repère du bâtiment, y compris pour la lumière projetée.
vec3 rosace(vec3 p) {
	vec2 plan=vec2(p.x-.114*(24.801-p.y),(-p.z-.688*(24.801-p.y))*1.317)/6.563;
	float r=length(plan);
	if(r>=1.04) return vec3(0.);
	float a=atan(plan.x+.00001,plan.y);
	float s=abs(cos(12.*a));
	float rais=smoothstep(.094,.291,s)*(1.-smoothstep(.614,.77,r));
	float plomb=smoothstep(.014,.08,abs(r-.556))*smoothstep(.011,.074,abs(r-.296));
	float perle=length(vec2((r-.787)*7.19,sin(12.*a)*1.062));
	float petale=(1.-smoothstep(.717,1.,perle));
	vec3 couleur=mix(vec3(.147,.558,.939),vec3(.879,.326,.124),smoothstep(.186,.941,.5+.51*cos(a*8.+r*5.91)));
	vec3 couronne=vec3(.536,.845,.937)*(1.-smoothstep(.0,.072,abs(r-.93)));
	couleur=couleur*(.23+plomb*.78)*rais+vec3(.937,.606,.191)*petale+couronne;
	couleur=mix(couleur,vec3(.991,.751,.366),1.-smoothstep(.078,.181,r));
	return couleur*(1.-smoothstep(.947,1.04,r));
}

vec3 vermeil(vec3 p,float masse) {
	float y=p.y;
	float z=abs(p.z+.03);
	bool sud=z<1.38;
	bool choeur=p.z< -48.;
	vec2 r=vec2(p.x,y-24.801);
	if((sud && y>17.21)||(p.x< -10.6&&z<1.92&&y>11.78)){
		if(p.x< -10.6) r=vec2(p.x+14.405,p.y-15.195);
		float a=atan(r.x+.0001,r.y);
		float t=length(r);
		float pollen=.5+.5*cos(a*12.+.74*t);
		float couronne=.5+.5*sin(t*4.32+a*8.);
		vec3 gemme=mix(vec3(.019,.084,.257),vec3(.044,.382,.676),pollen);
		gemme=mix(gemme,vec3(.83,.337,.089),smoothstep(.594,.883,couronne));
		gemme=mix(gemme,vec3(1.,.876,.617),.83*(1.-smoothstep(.371,1.042,t)));
		return gemme*(.69+.66*masse);
	}
	if(choeur) return vec3(.212,.513,.846);
	return vec3(.577,.724,.869);
}


// Projection des montants des sept fenêtres sud sur les murs, les objets et le sol.
// Le rang de baies et les appuis viennent de la même façade que le plan de la ferme.
float baie_sud(vec3 p,float y) {
	vec2 uv=vec2(p.x+.393*p.z,p.y-y-.671*p.z);
	float u=abs(uv.x-3.52*round(uv.x/3.52));
	float v=abs(uv.y);
	float diffusion=clamp(-p.z*.054,.044,.377);
	float cadre=(1.-smoothstep(.648-diffusion,.661+diffusion,u))*(1.-smoothstep(.682-diffusion,.723+diffusion,v));
	float plomb=(.213+.787*smoothstep(.011,.063+diffusion,u))*(.21+.79*smoothstep(.01,.061+diffusion,abs(uv.y-.319)));
	return cadre*plomb;
}

void lumiere_logis(float type,vec3 p,float jour,float grain,float veine,vec3 vue,vec3 n,inout vec3 c,inout vec3 e,inout float rug){
	bool haut=p.y>=3.529;
	float sol=haut?3.588:.0;
	float h=max(.0,p.y-sol);
	float cloison=1.-smoothstep(.036,.612,min(abs(12.014-abs(p.x)),min(abs(p.z+.257),abs(p.z+13.371))));
	float socle=exp(-h*4.);
	float encadrement=(1.-smoothstep(.0,.543,max(.0,p.z+1.12)))*cloison;
	float arrivee=baie_sud(p,haut?5.161:1.913);
	float incidence=clamp(dot(n,normalize(vec3(-.393,.671,1.))),.0,1.);
	float sud=exp(-.371*abs(p.z+.316));
	float nord=exp(-.718*abs(p.z+13.019));
	float lateral=exp(-.554*abs(abs(p.x)-11.498));
	vec3 chaleur=mix(vec3(.798,.206,.067),vec3(.923,.626,.295),jour);
	vec3 ciel=vec3(.317,.439,.586)*(nord+.614*lateral);
	float arrete=clamp(.839-.541*socle*cloison-.172*encadrement,.17,1.);
	c*=arrete;
	vec3 jour_proche=(sud*.318*chaleur+ciel*.317+.028)*(1.-.647*socle*cloison);
	e+=sqrt(c)*jour_proche*jour;
	e+=sqrt(c)*chaleur*arrivee*(.096+1.41*incidence)*jour*(.843+.238*veine);
	if(p.x< -5.21&&haut&&p.z> -3.847){
		float d=length(p.xz-vec2(-10.64,-2.131));
		vec2 surface=abs(n.y)>.75?p.xz:(abs(n.z)>abs(n.x)?p.xy:p.zy);
		vec2 v=surface*.789+.052*sin(surface.yx*6.344+TIME*.774);
		float a=texture(bruit,v*vec2(.762,1.349)+TIME*vec2(.058,.096)).r;
		float b=texture(bruit,v*vec2(1.146,.741)-TIME*vec2(-.092,.047)).r;
		float caustique=pow(max(.0,1.-abs(a-b)*2.437),5.)*exp(-abs(p.y-4.1)*1.739)*exp(-d*.79);
		e+=vec3(.277,.694,.575)*caustique*(.095+jour*.274);
		if(type==20.||type==25.) {
			rug=mix(rug,.201,.61);
			vec3 r=reflect(-vue,n);
			float l=pow(1.-clamp(dot(vue,n),0.,1.),3.);
			e+=vec3(.914,.637,.348)*(l*.217+.19*smoothstep(.451,.816,r.z))*(.319+.681*jour);
			if(h<.117) c*=.561+.439*smoothstep(.197,1.39,d);
		}
	}
	if(type==27.){
		float paille=.781+.219*sin((p.y+.048*veine)*371.);
		c*=paille*(.617+.823*grain);
		rug=.936;
	}
}

// Projeter le jour par les barres des quatre portillons et les cinq jours du fenil.
// L'ombre se diffuse avec l'écart au bois. Les battants restent lisibles au crépuscule.
void lumiere_dependance(vec3 p,float type,float jour,vec3 n,float grain,float veine,inout vec3 c,inout vec3 e,inout float rug){
	float u,h,lumiere_baie;
	vec3 rayon_jour,teinte;
	if(lieu==8){
		rayon_jour=normalize(vec3(-.337,.742,.907));
		float d=max(.0,-p.z-.491);
		h=p.y+d*rayon_jour.y/rayon_jour.z;
		u=mod(p.x+d*rayon_jour.x/rayon_jour.z+2.0805,4.161)-2.0805;
		float adoucir=.019+.011*d;
		lumiere_baie=1.-smoothstep(.597,.628+adoucir,abs(h-2.101));
		lumiere_baie*=1.-smoothstep(1.742,1.788+adoucir,abs(u));
		float jour_libre=abs(mod(u+.1885,.377)-.1885);
		lumiere_baie*=mix(1.,smoothstep(.026-adoucir,.039+adoucir,jour_libre),1.-smoothstep(1.476,1.553,abs(u)));
		teinte=mix(vec3(.982,.301,.097),vec3(.989,.637,.281),jour);
		e+=sqrt(c)*vec3(.339,.486,.593)*exp(-.618*abs(p.z+.674))*(.15+.323*jour);
	}else{
		rayon_jour=normalize(vec3(.249,.817,-.866));
		float d=max(.0,p.z+7.962);
		h=p.y-d*rayon_jour.y/rayon_jour.z;
		u=p.x-d*rayon_jour.x/rayon_jour.z;
		float a=abs(mod(u+1.273,2.619)-1.3095);
		lumiere_baie=1.-smoothstep(.397,.572,abs(h-4.169));
		lumiere_baie*=1.-smoothstep(.389,.585,a);
		lumiere_baie*=smoothstep(.0,.113,a)*(1.-smoothstep(5.718,5.891,abs(u)));
		teinte=mix(vec3(.934,.279,.082),vec3(.949,.727,.393),jour);
		e+=sqrt(c)*vec3(.299,.362,.498)*exp(-.49*d)*(.096+.246*jour);
	}
	float incidence=max(dot(n,rayon_jour),.0);
	e+=sqrt(c)*teinte*(.943+.19*veine)*lumiere_baie*(.142+1.291*incidence)*jour;
	if(type==27.){
		float fil=sin(263.*p.y+veine*7.716+2.013*sin(p.x*4.391+p.z*1.615));
		float tranche=abs(n.y);
		float trame=texture(bruit,vec2(p.x*.357+p.z*.463,p.y*7.171+veine*.424)).r;
		c*=mix(.533+.914*trame+.121*fil,.621+.853*grain,tranche);
		e+=sqrt(c)*vec3(.227,.141,.032)*(.15+.364*trame)*jour;
		rug=.933;
	}
	if(type==43.){
		float cuir=texture(bruit,p.xy*9.953+p.z*.651).r;
		c*=.644+.68*cuir;
		rug=.489+.152*grain;
	}
}

// Le second jour vient du lanterneau de l'auberge. La projection suit les surfaces
// du décor, les barreaux de la verrière et les deux anneaux du lustre à 6,46 m.
void lumiere_auberge(vec3 p,float type,float jour,vec3 n,vec3 vue,float veine,inout vec3 c,inout vec3 e,inout float rug){
	vec3 patine=sqrt(max(c,vec3(0.)));
	vec3 aube=vec3(.547,.724,.803);
	vec3 miel=mix(vec3(.951,.273,.072),vec3(1.,.839,.566),jour);
	float ouest=abs(abs(p.x)-22.874);
	float nord=abs(p.z+20.193);
	float rue=abs(p.z+.397);
	float jour_lateral=exp(-ouest*.634)+.694*exp(-nord*.527);
	float jour_rue=exp(-rue*.537);
	float lumiere=exp(-.044*dot(p.xz-vec2(0.,-10.335),p.xz-vec2(0.,-10.335)));
	e+=patine*jour*(vec3(.032,.025,.023)+aube*.183*jour_lateral+.236*miel*jour_rue+aube*.187*lumiere);
	if(p.y>=4.19&&p.y<10.33&&p.z>=-6.65){
		float bas=p.y<7.3?4.21:7.32;
		vec2 sud_baie=vec2(p.x-.384*rue,p.y-bas+.679*rue)-vec2(.0,1.548);
		float sud_travee=round(sud_baie.x/4.24);
		sud_baie.x-=4.24*sud_travee;
		float sud_haut=max(abs(sud_baie.x)-.674,abs(sud_baie.y)-.665);
		float bordure=.028+.019*rue;
		float sud_volet=1.-step(.4,abs(sud_travee-(bas<6.?-5.:3.)));
		float sud_grille=1.-smoothstep(.0,.032+bordure,min(abs(sud_baie.x),abs(sud_baie.y-.151)));
		if(sud_travee==.0&&bas<6.)sud_grille=0.;
		float sud_fenetre=(1.-sud_volet)*(1.-smoothstep(-.012,bordure,sud_haut))*(1.-sud_grille*.684);
		float sud_soleil=clamp(dot(n,normalize(vec3(-.384,.679,1.))),.0,1.);
		e+=miel*sud_fenetre*(.036+.829*sud_soleil)*patine*jour*jour*(.85+.246*veine);
	}
	if(abs(p.x)>7.237||abs(p.z+10.335)>5.346) return;
	vec2 axe=p.xz-vec2(0.,-10.335);
	if(type==6.&&p.y>12.63){
		float halo=exp(-dot(axe+vec2(1.526,.823),axe+vec2(1.526,.823))*.697);
		e=mix(vec3(.012,.036,.089),vec3(.713,1.267,1.453),jour)*(.781+.324*veine);
		e+=miel*halo*2.568*jour;
		return;
	}
	vec2 pente=vec2(.165,-.091);
	vec2 q=axe-(12.858-p.y)*pente;
	float bord=max(abs(q.x)-2.878,abs(q.y)-2.121);
	float profil=1.-smoothstep(-.037,.241,bord);
	vec2 pas=vec2(.699,.689);
	vec2 ligne=abs(fract(q/pas+.5)-.5)*pas;
	float net=clamp(.017+.0064*(12.857-p.y),.013,.127);
	float grille=1.-smoothstep(.007,.063+net,min(ligne.x,ligne.y));
	vec2 ombre=axe-(6.463-p.y)*pente;
	float r=length(ombre);
	float branche=abs(sin(4.*atan(ombre.x+.0001,ombre.y)))*r*.25;
	float baguette=min(min(abs(r-1.947),abs(r-1.098)),min(branche+.049+max(0.,r-1.91),r*.431));
	float couronne=(1.-smoothstep(.023,.132,baguette))*(1.-smoothstep(6.17,6.52,p.y));
	float directe=profil*(1.-.56*grille)*(1.-.58*couronne);
	float face=clamp(dot(n,normalize(vec3(-pente.x,1.,-pente.y))),.0,1.);
	float voile=clamp(.267-bord*.135,.0,.341);
	vec3 rayon=mix(aube,miel,.727)*(.821+.361*veine);
	e+=patine*rayon*(.1+.9*face)*(directe*1.168+voile)*jour*jour;
	if(type==20.||type==9.||type==25.){
		vec3 reflet=reflect(-vue,n);
		float liseret=pow(clamp(1.-dot(n,vue),.0,1.),3.);
		float ouverture=smoothstep(.851,.976,reflet.y);
		float lustre=1.-smoothstep(.086,.435,abs(length(axe+(6.463-p.y)*reflet.xz/max(.01,reflet.y))-1.948));
		rug=mix(rug,.275,.694);
		e+=rayon*(liseret*.123+ouverture*.139)*jour+vec3(.169,.117,.053)*lustre*(.718+.665*veine);
	}
}

// Les trois vitrines du fournil et les croisées échelonnées des tours.
// Pour un point intérieur, retrouver le premier cylindre touché en remontant le rayon.
float meneau_moulin(vec2 u,vec2 limites,float flou){
	vec2 largeur=vec2(flou);
	vec2 cadre=1.-smoothstep(limites-largeur,limites+largeur,abs(u));
	vec2 plomb=smoothstep(vec2(.012),vec2(.032)+largeur,abs(u));
	return cadre.x*cadre.y*(.192+.808*plomb.x)*(.288+.712*plomb.y);
}

void lumiere_moulin(vec3 p,float type,float jour,vec3 n,vec3 vue,float veine,inout vec3 c,inout vec3 e,inout float rug){
	float s=dimensions_rue.z;
	vec2 q=(p.xz-dimensions_rue.xy)/s;
	float h=p.y/s;
	float a=dimensions_rue.w;
	float r=length(q);
	bool fournil=foyer_rue.y>0.;
	float eclat=.0;
	float frais=.0;
	float lumiere=.0;
	vec3 soleil=mix(vec3(1.,.876,.538),vec3(1.,.448,.187),soir);
	vec3 indirect=vec3(.39,.692,1.);
	vec3 direction=normalize(vec3(.821,.613,-.372));
	if(fournil && r>5.488 && h<5.68){
		float t=max(.0,1.923-p.x);
		float bord=max(.0,1.-smoothstep(3.445,3.478,abs(p.z+4.267-.31*t)));
		float u=abs(mod(p.z+4.267-.31*t+1.2595,2.519)-1.2595);
		float y=h+t*mix(.677,.442,soir);
		float d=.052+.046*t;
		float arc=length(vec2(u/.89,max(.0,y-1.825)/.774));
		eclat=meneau_moulin(vec2(u,y-1.246),vec2(.867,.747),d);
		eclat=max(eclat,(1.-smoothstep(.84,1.,arc))*smoothstep(1.82,1.93+d,y));
		eclat=max(eclat,meneau_moulin(vec2(u,y-4.461),vec2(.197,.417),d));
		eclat*=bord;
		frais=exp(-.726*t)*bord;
		vec3 feu=p-foyer_rue;
		float braise=(.79+.121*sin(TIME*3.114)+.084*cos(TIME*5.641))/(1.+dot(feu,feu)*.819);
		e+=sqrt(c)*vec3(.32,.132,.029)*braise;
		lumiere=.163;
	} else if((h>=3.635&&h<8.352)||h>=11.021){
		float rayon=h<8.352?5.298:h<15.819?4.407:4.021;
		vec2 vers=normalize(direction.xz);
		float axe=dot(q,vers);
		float longueur=max(.0,sqrt(max(.0,axe*axe+rayon*rayon-dot(q,q)))-axe);
		vec2 cible=q+vers*longueur;
		float angle=atan(cible.x+.0001,cible.y)+a;
		float fenetre=round(angle*1.273239545);
		float indice=mod(fenetre,8.);
		bool existe=h<8.352?((mod(indice,2.)==1.||indice==4.)&&(!fournil||(indice!=1.&&indice!=7.))):(h<15.819?(s>.91||indice!=0.):(indice!=0.&&indice!=4.&&(!fournil||indice!=2.)));
		float y=h+longueur*mix(.669,.428,soir);
		vec2 uv=vec2(sin(angle-fenetre*.78539816)*rayon,y-(h<8.352?4.983:h<15.819?12.457:18.332));
		vec2 taille=h<8.352?vec2(.384,.639):h<15.819?vec2(.468,.839):vec2(.368,.687);
		if(existe) eclat=meneau_moulin(uv,taille,.044+.041*longueur);
		// Apport diffus limité à la couronne extérieure des planchers.
		frais=.117+.836*exp(-.937*max(.0,rayon-r));
		lumiere=.057;
	} else {
		frais=.046;
	}
	float incidence=max(.0,dot(n,direction));
	float chaleur=eclat*jour*(.21+.79*incidence);
	float lisere=pow(1.-clamp(dot(n,vue),.0,1.),3.);
	float jour_froid=jour*(.13+.87*frais);
	float rebond=clamp(.19+.462*n.y+.326*veine,.035,1.);
	c*=.836+lumiere+.621*chaleur;
	e+=sqrt(c)*(soleil*(.727*chaleur+.031*rebond)+indirect*(.134+.241*lisere)*jour_froid);
	// Le retrait progressif des cinq plateaux définit les ombres de rive.
	// Même origine et mêmes hauteurs que tour_meuniere.HORIZON.
	float bas=h<3.635?.0:(h<8.342?3.643:(h<11.019?8.35:(h<15.813?11.027:15.821)));
	float haut=h<3.635?3.643:(h<8.342?8.35:(h<11.019?11.027:(h<15.813?15.821:20.247)));
	float rayon_mur=max(4.02,5.795-h*.107);
	float bord_mur=smoothstep(rayon_mur-.77,rayon_mur-.13,r);
	float cote=mix(.0,1.,smoothstep(-2.861,3.98,dot(q,direction.xz)));
	float corniche=1.-smoothstep(.172,.911,max(.0,haut-h));
	float plinthe=1.-smoothstep(.031,.855,max(.0,h-bas));
	float ombre=1.-clamp((.313*plinthe+.426*corniche)*bord_mur,.0,.552);
	bool dans_tour=r<5.912 && (!fournil||r<5.452||h>5.699);
	if(dans_tour){
		float ciel=h<3.635?.0:(h<8.342?.293:(h<11.019?.086:(h<15.813?.493:.361)));
		// Fraîcheur des ombres du plâtre, chaleur des journées autour des baies.
		vec3 ombre_portee=mix(vec3(.559,.623,.765),vec3(.773,.761,.682),cote);
		vec3 reflet=mix(ombre_portee,vec3(1.),clamp(.243+.474*jour_froid+.713*chaleur,.0,1.));
		c*=mix(vec3(1.),reflet,(type==3.||type==4.)?.99:.481)*ombre;
		e*=mix(ombre,1.,.165);
		if(type==3. || type==4.){
			float t=atan(q.x+.001,q.y)+a;
			float pan=abs(fract(t*1.273239545+.5)-.5);
			float jambage=smoothstep(.339,.495,pan);
			c*=1.-.269*jambage;
			float hauteur=smoothstep(.39,1.62,h-bas)*(1.-corniche);
			e+=sqrt(c)*indirect*hauteur*ciel*jour*(.037+.223*cote)*(1.-.881*jambage);
		}
	}
	if(type==43. || (type==10.&&fournil&&distance(p,foyer_rue)<1.)){
		float croute=texture(bruit,p.xy*9.953+p.z*.651).r;
		float face=1.-.424*max(.0,-n.y);
		float grille=1.-smoothstep(.271,.882,length(p-foyer_rue));
		c*=face*(.552+.741*croute)*mix(vec3(1.),vec3(.429,.241,.179),grille);
		e*=mix(.739,.247,grille);
		rug=.742+.112*croute;
	}
	if(type==9.||type==23.||type==42.){
		rug=clamp(rug*.843,.211,.71);
		e+=vec3(.42,.251,.089)*lisere*(.27+.92*jour_froid);
	}
}

void logis(float type,vec3 p,vec2 uv,vec2 st,vec3 face,vec3 vue,float veine,float grain,float masse,
	inout vec3 c,inout vec3 n,inout vec3 e,inout float met,inout float rug){
	// Les pétales et les fils sous le pixel peuvent extrapoler la couleur d'un sommet.
	c=clamp(c,vec3(0.),vec3(1.48));
	e=max(e,vec3(0.));
	float jour=1.-.835*soir;
	bool bois=type==2.||type==5.||type==22.;
	bool pierre=type==20.||type==3.||type==4.||type==8.;
	bool etoffe=type==21.||type==44.;
	bool verre=type==6.;
	if(bois||pierre){
		float carte=bois?0.:(type==8.?5.:(type==4.?3.:2.));
		vec2 motif=bois?vec2(st.x*1.323,st.y*.71):uv*.398;
		if(bois && type==22.) motif=uv*vec2(.273,.664);
		if(qualite>=3) {
			vec2 pente=(face.y>.62?vue.xz:(face.z>face.x?vue.xy:vue.zy));
			motif=creuser(carte,motif,dFdx(motif),dFdy(motif),pente,bois?.018:.009);
		}
		Surface s=scan(carte,motif,dFdx(motif),dFdy(motif));
		float luma=dot(s.albedo,vec3(.21,.72,.07));
		float ecorce=clamp(.65+2.35*luma,.612,1.47);
		float poids=bois?.915:(type==3.?.274:.579);
		c*=mix(1.,ecorce,poids)*(.741+.259*s.cavite);
		vec3 pente=face.y>.67?vec3(s.pente.x,0.,s.pente.y):(face.z>face.x?vec3(s.pente,0.):vec3(.0,s.pente.y,s.pente.x));
		if(type==2. && pente_bois_locale!=1.) n=normalize(n+pente*(.394*pente_bois_locale));
		else n=normalize(n+pente*(bois?.394:.146));
		rug=clamp(.19+.625*s.rugosite+.133*grain,.32,.88);
		if(type==20.) rug*=.737;
		if(type==4.){
			vec3 pierre_taille=joints(uv*vec2(.811,1.836),.5,.009);
			c*=.561+.439*pierre_taille.x;
		}
	}else if(etoffe){
		float loin=1.-smoothstep(.114,.731,length(fwidth(uv*121.)));
		float trame=cos(uv.x*267.+veine)*sin(uv.y*318.);
		c*=.972+loin*trame*.084;
		rug=.879;
		e+=sqrt(c)*pow(1.-clamp(dot(n,vue),0.,1.),3.)*.063;
	}else if(type==25.){
		met=.089;
		rug=.231;
		e*=.376;
		if(lieu==2 && (p.y>16.9 && p.z> -1.6 || p.x< -10.74 && p.y>11.79 && p.z> -1.929)) {
			e=vermeil(p,masse)*(.131+1.671*jour)*(.495+.927*veine);
			c*=.46;
		}
	}else if(verre) {
		if(lieu==2){
			float tranche=p.x< -10.74?.51:.83;
			e*=tranche*(.731+jour*.55)*(.71+.597*veine);
			c*=.62;
		}else{
			e*=vec3(.751,.96,.859)*(.287+.481*jour)*(.781+.417*veine);
			e+=c*(.031+jour*.118);
			c*=.712;
		}
	}
	if(type==7.||type==26.){
		if((lieu==4||lieu==6)&&type==26.&&foyer_rue.y>.0){
			float pied=1.-smoothstep(.064,.41,p.y-foyer_rue.y);
			e*=mix(vec3(.439,.237,.157),vec3(.832,.468,.321),pied);
		}else e*=type==26.?2.261:1.817;
		return;
	}
	if(type==42.||type==9.||type==23.) e*=.635+.434*jour;
	if(type==46.||type==47.){
		float bord=pow(1.-clamp(abs(dot(n,vue)),.0,1.),2.);
		float dorure=clamp(.377+.554*n.y+.269*veine,.031,1.);
		c*=mix(vec3(.481,.569,.637),vec3(1.216,1.069,.845),dorure);
		e+=sqrt(c)*vec3(.183,.179,.093)*(.241+.759*jour)*(.431+bord+.326*dorure);
		rug=.622;
	}
	if(lieu==4) vitrine(type,p,jour,vue,n,grain,veine,c,e,met,rug);
	if(lieu==6) lumiere_moulin(p,type,jour,n,vue,veine,c,e,rug);
	if(lieu==5) lumiere_auberge(p,type,jour,n,vue,veine,c,e,rug);
	if(lieu==3) lumiere_logis(type,p,jour,grain,veine,vue,n,c,e,rug);
	if(lieu==7||lieu==8) lumiere_dependance(p,type,jour,n,grain,veine,c,e,rug);
	if(lieu!=2)return;
	float hauteur=1.-smoothstep(.164,2.614,p.y);
	float recule=length(regard_local-p);
	if(p.x>=-10.87){
		float pres=1.-smoothstep(4.,26.,abs(p.z+45.));
		float cote=abs(p.x);
		float fond=exp(-abs(p.z+48.)*.116);
		float nef=1.-smoothstep(5.771,10.,cote);
		float baies=smoothstep(8.,15.,p.y)*(1.-smoothstep(19.,33.,p.y));
		float compas=.18+.82*clamp(dot(n,normalize(vec3(-.114,1.,.689))),.0,1.);
		float transept=exp(-max(0.,abs(p.z+43.)-4.)*.286);
		vec3 bleus=vec3(.275,.438,.54);
		vec3 rebond=vec3(.68,.772,.898)*(baies*.076+.11*fond+.013);
		rebond+=bleus*(.057+.773*baies)*transept*(.23+.467*abs(n.x));
		float boucle=.168+.832*smoothstep(-.05,.916,dot(n,normalize(vec3(-p.x*.1,.21,-.773))));
		rebond+=vec3(.396,.589,.819)*fond*boucle*.257;
		rebond+=vec3(.392,.493,.639)*exp(-abs(p.z+14.789)*.151)*compas*.119;
		vec3 reflet=rosace(p);
		float reflet_haut=.217+.783*nef;
		rebond+=reflet*(.189+.84*compas)*reflet_haut*(.52+.58*veine)*(1.-smoothstep(13.,24.,p.y));
		vec3 halo=vec3(.295,.121,.038)*exp(-abs(cote-3.1)*.71-abs(p.z+46.35)*.464-abs(p.y-2.1)*.464);
		float brume=.018*smoothstep(7.,38.,recule);
		e+=sqrt(c)*(rebond*jour+halo*(.32+.68*pres));
		e+=vec3(.449,.532,.626)*brume*(.523+.477*jour);
		c*=.61+.247*nef+.117*baies;
		if(pres>.4&&p.y<1.453&&p.y>1.376&&n.y>.65) {
			float bord=length(vec2(cote-1.645,p.z+45.067));
			float socle=length(vec2(cote-1.785,p.z+46.023));
			float ombre=1.-.73*exp(-min(bord*7.9,socle*5.2));
			vec2 page=vec2(p.x,p.z+45.265);
			page=abs(mat2(vec2(.986,.167),vec2(-.167,.986))*page)-vec2(.324,.207);
			ombre*=1.-.61*exp(-length(max(page,vec2(0.)))*17.);
			c*=ombre;
			e*=ombre;
		}
		if(type==20. && hauteur>.44 && n.y>.619) {
			float travee=abs(fract((p.z+45.4)/6.731+.5)-.5);
			float ombre=exp(-abs(cote-6.52)*1.296-travee*6.289);
			float bande=exp(-abs(cote-2.981)*1.732);
			e+=bande*transept*vec3(.033,.039,.058)*jour*(.34+grain);
			e*=1.-.76*ombre;
			c*=1.-.82*ombre;
		}
	} else {
		float fenetre=exp(-abs(p.x+20.51)*.463);
		float vitrage=exp(-abs(p.z+2.03)*.257);
		float jour_haut=1.-smoothstep(8.,16.,p.y);
		float parquet=abs(fract((p.z-.22*p.x+.17*p.y)*.243)-.5);
		float ombre=smoothstep(.036,.103,parquet)*(1.-smoothstep(.28,.387,parquet));
		float eclat=fenetre*(.173+ombre*.481)*(.227+.773*max(n.y,.0))*jour_haut;
		e+=sqrt(c)*vec3(.817,.666,.411)*(eclat+.102*vitrage+.019)*jour;
		float coin=(1.-smoothstep(.0,.68,min(abs(p.y-4.686),abs(p.y))))*(1.-abs(n.y));
		c*=.848-.342*coin;
		if(p.y>4.65 && type==3.) c*=.81;
	}
}
