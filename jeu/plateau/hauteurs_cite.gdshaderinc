// Les trois îlots du Départ. La réflexion suit les pieds de la loge et
// les huit peupliers de flore_bassin.py. Les distances sont en mètres.
float peuplier_dans_eau(vec2 eau, vec3 r, vec2 pied, float hauteur, float rayon, float pli) {
	float t=(pied.y-eau.y)/min(-.012,r.z);
	float h=-r.y*t;
	float x=abs(eau.x+r.x*t-pied.x+pli*.239);
	float c=smoothstep(.0,.458,h/hauteur)*(1.-smoothstep(.527,.996,h/hauteur));
	return (1.-smoothstep(.16+.424*c*rayon,.64+rayon*c,x))*fenetre(h,.0,hauteur,.73);
}

vec3 miroir_de_la_loge(vec3 ton,vec2 rive,vec3 r) {
	float pli=grain(rive*vec2(.0055,.041)+vec2(.00033,.0016)*TIME);
	float clartes=grain(rive*vec2(.00196,.009)+vec2(.0,.000731)*TIME);
	float ride=grain(rive*.000817+vec2(.0,.000116)*TIME);
	float trait=smoothstep(.552,.931,pli*.726+clartes*.274);
	float eclaircie=smoothstep(4051.,4089.,rive.y+ride*12.);
	vec3 azur=mix(vec3(.029,.213,.171),vec3(.069,.356,.348),eclaircie);
	azur*=.726+.419*clartes+.187*ride;
	azur+=vec3(.171,.213,.171)*trait;
	float onde=pli-.5;
	float depart=min(-.024,r.z);
	// Image verticale renversée sous les mêmes six travées que le pavillon.
	float t=(4069.7-rive.y)/depart;
	vec2 uv=vec2(rive.x+140.+t*r.x,-t*r.y)+vec2(4.01,2.18)*onde;
	float baie=fenetre(uv.x,-21.,21.,1.43)*fenetre(uv.y,.0,30.,1.73);
	float fente=abs(fract(uv.x/7.+.5)-.5);
	float montant=1.-smoothstep(.0,.098,fente);
	vec3 vitrage=mix(vec3(.036,.104,.077),vec3(.297,.412,.322),montant);
	vitrage=mix(vitrage,vec3(.247,.081,.017),smoothstep(25.3,26.83,uv.y));
	azur=mix(azur,vitrage,baie*(.793-.34*pli));
	float taches=peuplier_dans_eau(rive,r,vec2(-106.72,4051.3),35.,4.1,onde);
	taches+=peuplier_dans_eau(rive,r,vec2(-111.43,4074.01),27.,3.1,onde);
	taches+=peuplier_dans_eau(rive,r,vec2(-7.92,4046.53),33.,3.6,onde);
	taches+=peuplier_dans_eau(rive,r,vec2(3.16,4069.21),37.,4.34,onde);
	taches+=peuplier_dans_eau(rive,r,vec2(13.024,4047.93),27.,2.96,onde);
	taches+=peuplier_dans_eau(rive,r,vec2(104.59,4071.34),26.,3.28,onde);
	taches+=peuplier_dans_eau(rive,r,vec2(120.16,4048.26),36.,4.05,onde);
	taches+=peuplier_dans_eau(rive,r,vec2(129.39,4071.68),28.,2.943,onde);
	azur=mix(azur,vec3(.019,.084,.063)+.137*azur,min(1.,taches)*.723);
	float bord=min(205.-abs(rive.x),91.-abs(rive.y-4060.));
	float bas=1.-smoothstep(3.,39.,bord+22.*(ride-.475));
	azur=mix(azur,vec3(.044,.211,.063)*(.878+.614*pli),bas*(.77-.476*eclaircie));
	float ile=min(length(rive-vec2(-138.,4063.))-42.,min(length(rive-vec2(4.,4058.))-24.,length(rive-vec2(119.,4062.))-28.));
	float ecume=1.-smoothstep(.837,2.92,abs(ile+.73-1.6*pli));
	azur+=vec3(.147,.104,.051)*ecume;
	return mix(ton,azur,.86);
}


// Haut du voisin immédiat à l'échelle de la corniche, même si les
// verticales du cadre ont été redressées. Hors de l'écran, garder sa cote.
float cote_voisine(vec2 uv, mat4 inv_proj, mat4 inv_vue, float y) {
	if(any(lessThan(uv,vec2(.0))) || any(greaterThan(uv,vec2(1.)))) return y;
	float d;
	vec3 r=rayon(uv,inv_proj,inv_vue,d);
	return inv_vue[3].y+r.y*d;
}

vec3 cour_et_chaperon(vec3 p,vec2 uv,float largeur,mat4 inv_proj,mat4 inv_vue) {
	float y=p.y;
	float a=cote_voisine(uv-vec2(1.28*largeur,.0),inv_proj,inv_vue,y);
	float b=cote_voisine(uv+vec2(1.23*largeur,.0),inv_proj,inv_vue,y);
	float c=cote_voisine(uv-vec2(.0,1.023*largeur),inv_proj,inv_vue,y);
	float f=cote_voisine(uv+vec2(.0,1.091*largeur),inv_proj,inv_vue,y);
	float ombre=smoothstep(.57,3.947,max(max(a,c),max(f,b))-y);
	float chant=smoothstep(.446,2.411,y-min(min(a,c),min(b,f)));
	float abri=smoothstep(1.727,8.31,max(a,c)-y);
	return vec3(ombre,chant,abri);
}
// Réserver aux terrasses une arête de pierre claire. Du bord du plateau,
// les façades restent lisibles à l'ombre et entre les masses de feuillage.
vec3 aerien_de_la_cite(vec3 ton,vec3 p,vec3 n,float haut,float quartier,float vert,float d,vec3 source,vec3 corniche) {
	vec2 plan=p.xz-vec2(2834.,-218.);
	float axe=plan.x;
	float etage=smoothstep(4.361,6.42,p.y);
	float facade=(1.-smoothstep(.247,.738,n.y))*etage;
	float tuile=smoothstep(1.379,1.831,source.r/max(.077,source.g));
	float cendre=grain(floor(plan/18.43)*.193);
	float pente=etage*(1.-facade*.814);
	float feuille=vert*smoothstep(1.567,8.479,p.y);
	float v=valeur(ton);
	float auvent=.43+.416*cendre+.102*grain(p.xz*.0113);
	vec3 mortier=mix(vec3(.055,.078,.096),vec3(.117,.136,.146),auvent*etage);
	vec3 mur=mortier*(.844+.31*auvent)*(.853+.37*facade)+vec3(.016,.01,.006)*etage;
	vec3 ceramique=vec3(.277,.087,.033)*auvent*(.583+v*1.14);
	vec3 chaux=vec3(.893,.927,.905)*(.142+.483*clamp(v,.0,.716))*(.814+.271*auvent);
	chaux+=vec3(.094,.12,.099)*corniche.g;
	vec3 toiture=mix(chaux,ceramique,tuile*.891);
	vec3 pierre=mix(mur,toiture,pente);
	pierre=mix(pierre,vec3(.011,.026,.014)+ton*.148,feuille);
	pierre*=1.-.281*corniche.r-.132*corniche.b;
	float fin=1.-smoothstep(5234.,7117.,d);
	vec3 soir_toits=mix(ton,pierre,fin*(.889-.078*etage));
	float voile=smoothstep(2637.,4937.,d);
	float cote=smoothstep(-787.,682.,axe);
	float lumiere=smoothstep(2416.,3731.,d)*(.439+.58*grain(plan*.000059));
	float halo=exp(-abs(axe)*.00193)*(1.-smoothstep(2156.,3127.,plan.y));
	vec3 matin_toits=mix(ton,pierre,fin*.731);
	matin_toits+=vec3(.443,.467,.319)*pente*(1.-.92*tuile)*(.48+.649*auvent)*(.377+.627*voile);
	matin_toits+=vec3(.102,.283,.159)*(1.-cote)*lumiere;
	matin_toits+=vec3(.057,.104,.168)*lumiere*cote;
	matin_toits+=vec3(.437,.884,.563)*halo*(.5+.734*pente);
	matin_toits+=vec3(.019,.087,.089)*clamp((d-3528.)/2227.,.0,1.);
	matin_toits+=vec3(.239,.134,.097)*pente*corniche.g;
	// Le ciel froid de l'ouest se reflète dans les rues côté jardin.
	float jardin=(1.-cote)*(1.-smoothstep(3821.,4342.,d));
	soir_toits=soir_toits*vec3(.976,1.026,.939)+vec3(.017,.044,.023)*jardin;
	matin_toits=mix(vec3(.151,.133,.119),matin_toits,1.114-.09*voile);
	matin_toits*=mix(vec3(.913,1.088,1.041),vec3(.926,.949,.894),cote);
	matin_toits+=vec3(.009,.026,.008)*(1.-cote);
	return mix(ton,mix(soir_toits,matin_toits,haut),quartier);
}

// La face des éperons avance d'environ quatre mètres. Le pas angulaire
// et le rayon du front sud suivent front_sud.py. À grande distance les
// premiers mètres de retour sont plus étroits qu'un pixel de l'écran.
vec3 eperons_du_sud(vec3 ton,vec3 p,vec3 n,float rho,float x,float z) {
	float corde=abs(atan(p.x-2834.,z))*4978.07;
	float face_mur=mod(corde-147.351+46.493,92.993)-46.493;
	float travee=smoothstep(116.,148.,corde);
	float pilastre=fenetre(abs(face_mur),-1.6,8.668,1.08)*travee;
	float contrebut=fenetre(face_mur,-14.418,-8.746,2.284)*travee;
	contrebut+=.35*fenetre(face_mur,8.771,11.02,1.45)*travee;
	float retrait=fenetre(x,57.,69.536,2.1)*.706;
	float sommet=mix(64.766,70.663,travee);
	float joue=fenetre(p.y,.198,sommet-4.,1.43);
	float chaux=fenetre(p.y,sommet-4.1,sommet,1.09);
	float ombre=clamp(contrebut+retrait,.0,1.)*joue;
	float racine=exp(-max(.0,p.y)*.243)*.374;
	float grain_pierre=grain(p.xy*.03491);
	float lisere=1.-smoothstep(-.416,.2,n.x);
	float tache=grain(p.xy*vec2(.0041,.0013))*.428+grain_pierre*.226;
	float humide=1.-smoothstep(5.,33.,p.y);
	vec3 pierre=ton*(vec3(.923,.91,.918)+.13*grain_pierre);
	pierre*=1.-joue*(.11*lisere+.113*humide);
	pierre=mix(pierre,vec3(.368,.343,.295)*(.68+.497*grain(p.xy*.021)),pilastre*joue*.652);
	pierre+=vec3(.024,.037,.031)*joue*(1.-pilastre);
	pierre*=1.-.53*ombre-racine*(1.-.916*ombre);
	pierre+=vec3(.251,.274,.261)*chaux;
	pierre+=vec3(.023,.081,.017)*smoothstep(.124,.48,tache)*humide*joue;
	// Les deux poivrières à l'avant de l'ouvrage ont leur propre coiffe.
	float tour=fenetre(abs(x-54.31),-3.,11.169,1.468)*fenetre(z,4908.,4961.,13.);
	float pente=smoothstep(64.,69.6,p.y);
	float fut=fenetre(x,.0,66.,1.3)*(1.-pente);
	pierre=mix(pierre,pierre*vec3(1.091,1.133,.843)+vec3(.047,.031,.011),fut*.58);
	float profil=clamp((abs(x)-54.31)*-.053,-.371,.488);
	vec3 fard=mix(vec3(.403,.387,.297),vec3(.673,.143,.047),pente);
	fard*=.731+profil+.313*grain_pierre-.193*humide;
	fard+=vec3(.153,.138,.117)*fenetre(p.y,59.,64.01,1.77);
	pierre=mix(pierre,fard,tour*.794);
	return mix(ton,pierre,smoothstep(4922.,4931.,rho));
}
