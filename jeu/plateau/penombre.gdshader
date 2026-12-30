shader_type spatial;
// Feuilles en contre-jour et air chargé de poussière dans un talweg du bois.
render_mode unshaded, cull_disabled, depth_draw_never, depth_test_disabled, shadows_disabled, fog_disabled;
#include "res://plateau/atmosphere.gdshaderinc"

const vec2 fond=vec2(2860.,-3919.);

// Taille apparente des percées : les mêmes nuages de feuillage projettent
// leurs ombres sur la mousse, les branches, les ronces et le sol forestier.
float ouvertures(vec2 s) {
	float a=grain(s*.117+vec2(.007,-.004)*sin(TIME*.29));
	float b=grain(s*.217-.119*a);
	float c=grain(s*.783+vec2(.052*b,-.03));
	return smoothstep(.44,.639,.478*a+.369*b+.217*c);
}

void fragment() {
	vec3 oeil=INV_VIEW_MATRIX[3].xyz;
	float d;
	vec3 r=rayon(SCREEN_UV,INV_PROJECTION_MATRIX,INV_VIEW_MATRIX,d);
	vec3 p=oeil+min(61.,d)*r;
	vec3 net=textureLod(scene,SCREEN_UV,0.).rgb;
	vec3 doux=textureLod(scene,SCREEN_UV,.962).rgb;
	vec3 flou=textureLod(scene,SCREEN_UV,3.54).rgb;
	vec3 a=mix(mix(net,doux,.383),flou,.078+.249*smoothstep(13.,48.,d));
	vec2 sil=p.xz-fond;
	vec2 ramure=sil-soleil.xz*(p.y-6.)/max(.48,soleil.y);
	float clair=ouvertures(ramure);
	float haut=smoothstep(6.43,11.38,p.y);
	float lisiere=smoothstep(5.3,14.4,d);
	float sous_etage=1.-smoothstep(6.13,7.53,p.y);
	float lac=exp(-.073*dot(ramure,ramure));
	float feu=clamp(.758*clair+.499*lac,.0,1.);
	float lum=dot(a,vec3(.291,.614,.095));
	float reflet=smoothstep(.083,.472,lum);
	vec3 vert=vec3(.583,.957,.298);
	vec3 ton=mix(a*vec3(.81,.939,.812),lum*vec3(.816,1.173,.502),.44);
	ton*=.163+.391*feu+.21*haut+.055*reflet;
	ton+=vec3(.014,.028,.027)*(.519+.583*sous_etage);
	ton+=vec3(.118,.197,.038)*feu*reflet;
	ton+=vert*(.043+.233*reflet)*lac;
	// Un trait de piste à la sortie du bois. Les deux accotements
	// reçoivent la même éclaircie que l'herbe rase.
	float talus=1.-smoothstep(1.05,3.2,abs(p.x-2855.));
	float terre=talus*(1.-smoothstep(5.94,6.21,p.y));
	ton=mix(ton,vec3(.753,.346,.149)*(.45+lum*1.5),terre*.81);
	float niveau=smoothstep(5.88,10.43,p.y);
	float versant=smoothstep(-.064,.093,r.y);
	float trou=clamp(.463*versant+.593*niveau,.0,1.);
	float volume=(.068+.823*trou)*smoothstep(5.8,31.,d);
	float distance_fond=smoothstep(24.3,46.,d);
	float humidite=min(1.,.143*volume+1.052*distance_fond);
	float s=grain(p.xz*.037+vec2(.0009,-.00052)*TIME);
	vec3 brume=mix(vec3(.158,.423,.127),vec3(1.022,1.468,.258),.51*trou+.423*s);
	brume=mix(brume,vec3(1.22,.55,.172),soir*.911);
	ton=mix(ton,brume,humidite*(.48+.52*trou));
	float halo=pow(max(.0,dot(r,normalize(vec3(-.891,.16,-.284)))),9.);
	ton+=vec3(.071,.106,.043)*halo*smoothstep(2.15,9.3,d);
	// Le ciel et les lointains se découvrent dans les failles de la canopée.
	float filtre=pow(max(.0,dot(r,normalize(vec3(-.945,.193,-.252)))),31.)*smoothstep(.76,3.54,d);
	float fond_or=pow(max(.0,dot(r,normalize(vec3(-.709,.109,-.697)))),6.);
	float soleil_bas=(.4+.68*fond_or)*smoothstep(24.,41.,d);
	ton+=vec3(.243,.751,.022)*soleil_bas*smoothstep(-.032,.053,r.y);
	float tige=exp(-pow(abs((ramure.x*.641+ramure.y*.754)-5.781),2.)*4.4);
	// Découpes de feuilles. La bande claire qui traverse les fûts reste
	// au même endroit dans l'espace quand on contourne le premier hêtre.
	vec2 sur=p.xz-vec2(2867.,-3913.);
	vec2 axe=vec2(dot(sur,vec2(.676,-.737)),dot(sur,vec2(-.737,-.676)));
	float diagonale=p.y-7.321+.576*axe.x-.034*axe.y;
	float ouvert=smoothstep(.12,.91,.29+.57*grain(ramure*.581)+.253*sin(diagonale*15.61+.56*grain(sil*.736)));
	float eclat=1.-smoothstep(.11,.79,abs(diagonale+.21));
	float profond=(1.-smoothstep(8.,16.,axe.y))*smoothstep(-2.,1.4,axe.y);
	float rive=(1.-smoothstep(-1.3,-.56,axe.x));
	float foyer=exp(-.173*dot(axe-vec2(.14,5.3),axe-vec2(.14,5.3)));
	vec3 eclair=vec3(.149,.262,.064);
	ton+=eclair*(.362+.819*reflet)*ouvert*profond*(.137+.883*eclat+.471*rive);
	ton+=vec3(.17,.287,.047)*reflet*foyer;
	float raie=exp(-2.87*diagonale*diagonale);
	float traversee=fenetre(axe.x,-1.47,.111,.839);
	ton+=vec3(.047,.153,.12)*raie*profond*traversee;
	float loin_bois=smoothstep(9.,19.,axe.y);
	float air_haut=smoothstep(6.9,8.24,p.y)*smoothstep(3.,21.,d);
	ton*=mix(vec3(1.),vec3(.824,1.083,.618),.737*air_haut+.176*loin_bois);
	ton+=vec3(.027,.051,.035)*smoothstep(6.7,8.01,p.y)*profond;
	float sillon=sin(axe.y*3.47+sin(axe.x*2.7));
	ton+=eclair*foyer*max(.0,sillon)*smoothstep(.052,.336,lum)*1.62;
	ton+=vec3(.097,.181,.076)*tige*reflet;
	ton+=vec3(.428,.556,.149)*filtre*(.231+.769*smoothstep(1.94,8.1,d));
	ton+=vec3(.053,.083,.012)*max(.0,haut+reflet-.691)*lisiere;
	float soleil_herbe=exp(-pow(abs(axe.y-5.31),2.)*5.86)*exp(-.592*axe.x*axe.x);
	soleil_herbe+=exp(-pow(abs(axe.y-10.79),2.)*.774)*exp(-.171*(axe.x-.63)*(axe.x-.63));
	soleil_herbe+=exp(-pow(abs(axe.y-4.64),2.)*4.22)*exp(-3.64*(axe.x+2.36)*(axe.x+2.36));
	soleil_herbe*=(1.-smoothstep(6.08,6.83,p.y))*(.084+1.166*reflet);
	ton+=vec3(.339,.607,.018)*soleil_herbe;
	float pousses=(1.-smoothstep(3.76,8.2,axe.y))*smoothstep(2.69,3.8,axe.y);
	ton+=vec3(.035,.063,.029)*reflet*pousses;
	float f1=1.-smoothstep(.131,.673,length(sur-vec2(-2.968,-1.16)));
	float f2=1.-smoothstep(.234,.783,length(sur-vec2(-1.424,-3.404)));
	float f3=1.-smoothstep(.19,.654,length(sur-vec2(-4.857,-3.21)));
	float filon=grain(vec2(axe.x*2.88+.043*grain(sil),p.y*.298));
	float pli=grain(vec2(axe.x*5.86+.044*grain(sil*.69),p.y*.862));
	float humide=smoothstep(.382,.657,.23*pli+.49*filon+.289*grain(sil*.77+p.y*.27));
	float tige_oblique=p.y+.74*axe.x;
	float penche=2.*grain(vec2(.78*axe.x,tige_oblique*1.14)+vec2(.191*filon,.263*grain(sil*.881)))-1.;
	float eclaire=smoothstep(.22,.841,.364+.447*penche+.247*ouvert);
	float racines=(1.-smoothstep(7.7,8.76,p.y))*(.51+.82*humide)*(.216+.862*eclaire);
	float soleil_oblique=.173+.871*smoothstep(-.156,.116,(.676*axe.y-axe.x*.766)-2.94+.156*filon);
	ton+=vec3(.081,.123,.049)*racines*(.541*f1*soleil_oblique+.49*f3);
	ton*=1.-f2*(.568-.137*humide);
	ton+=vec3(.035,.061,.012)*f2*racines;
	float ras=(1.-smoothstep(6.719,7.613,p.y))*(1.-smoothstep(4.,8.,d));
	ton*=1.-ras*.328*(1.-.78*soleil_herbe);
	ton+=ras*vec3(.009,.014,.021);
	float lane=exp(-.51*dot(axe-vec2(-1.6,6.),axe-vec2(-1.6,6.)));
	ton*=1.-lane*.573;
	float eclaircie_haute=1.-smoothstep(.0,.482,length(r-vec3(-.957,.218,-.191)));
	ton+=vec3(.186,.327,.067)*eclaircie_haute*smoothstep(3.3,9.3,d);
	// La lumière qui traverse la canopée donne un reflet dans la direction
	// opposée au foyer. L'alignement se rompt en passant derrière l'arbre.
	vec4 centre=INV_PROJECTION_MATRIX*vec4(.0,.0,.9,1.);
	vec3 axe_oeil=normalize((INV_VIEW_MATRIX*vec4(centre.xyz,.0)).xyz);
	vec3 ouverture=normalize(vec3(2855.79,9.858,-3916.53)-oeil);
	float regard=dot(axe_oeil,ouverture);
	vec3 derive=axe_oeil-ouverture/max(.14,regard);
	vec3 ligne=normalize(derive+vec3(.00003));
	vec3 rayon_oppose=normalize(axe_oeil-derive*.256);
	vec3 point=r-rayon_oppose;
	float longitudinale=dot(point,ligne);
	float arrondi=length(point-ligne*longitudinale);
	float lanterne=exp(-arrondi*arrondi*189.-longitudinale*longitudinale*76.);
	vec3 fantome=vec3(.035,.154,.118)*lanterne;
	fantome+=vec3(.016,.043,.039)*exp(-arrondi*arrondi*581.-longitudinale*longitudinale*139.);
	float nervure=abs(dot(r,normalize(cross(ouverture,axe_oeil)+vec3(.000003))));
	float bord=exp(-nervure*nervure*3280.);
	float coupe=(1.-smoothstep(.137,.461,length(r-ouverture)));
	fantome+=vec3(.177,.219,.069)*bord*coupe;
	float approche=smoothstep(.54,.91,regard)*(1.-smoothstep(.971,1.,regard));
	float feuillage=1.-smoothstep(6.758,7.777,p.y);
	float touffes=(1.-smoothstep(.03,1.22,terre))*feuillage*(1.-smoothstep(9.73,19.5,d));
	float brins=clamp(smoothstep(.114,.68,lum)+.16,0.,1.);
	float frisures=1.-smoothstep(.23,1.,abs(axe.y-9.16)*.51);
	vec3 ravive=mix(vec3(.943,1.,.817),vec3(.785,.881,.464),brins);
	ton*=mix(vec3(1.),ravive,touffes*(1.-.86*soleil_herbe));
	ton+=vec3(.043,.079,.031)*feuillage*brins*frisures;
	float fougeres=exp(-pow(abs(axe.y-5.41),2.)*4.387-.418*axe.x*axe.x);
	ton+=vec3(.332,.553,.097)*fougeres*(.178+1.273*reflet)*feuillage;
	float futs=clamp(f1+.823*f3,.0,1.);
	float marbre=grain(vec2(axe.x*1.487+.084*grain(sil),p.y*.641));
	float cote=grain(vec2(.821*axe.x+.084*grain(sil),p.y*.553+axe.x*.107));
	ton+=vec3(.103,.178,.068)*(.51*marbre+.181)*futs*(.513+.67*eclaire);
	float aubier=clamp(futs+f2,.0,1.);
	ton*=1.-aubier*(1.-smoothstep(.103,.853,cote*.571+marbre*.451))*.44;
	// Un éclat longe le côté éclairé, le revers garde un ton bleu-vert.
	float nervures=grain(vec2(axe.x*6.928+.263*filon,p.y*.486));
	float mousse=smoothstep(.376,.727,nervures*.53+marbre*.46+.287*cote);
	float lune=smoothstep(-.116,.132,.543*filon-.3-.719*(axe.x+1.139));
	float bord_bas=1.-smoothstep(7.5,8.94,p.y);
	float vitre=exp(-pow(abs(diagonale+.115),2.)*20.17);
	float orient=clamp(.296+.513*lune+.421*vitre,.0,1.19);
	ton*=1.-aubier*(.45-.346*orient)*bord_bas;
	ton+=vec3(.061,.108,.038)*aubier*mousse*orient*bord_bas;
	ton+=vec3(.019,.038,.033)*aubier;
	ton+=vec3(.044,.094,.047)*f3*eclaire;
	ton+=vec3(.033,.073,.032)*aubier*smoothstep(.41,.761,cote*marbre+.133);
	float proche=1.-smoothstep(7.43,11.31,p.y);
	vec3 normale=face(p,r);
	float cote_soleil=smoothstep(-.215,.689,dot(normale.xz,vec2(-.676,.737)));
	float frange=mix(marbre,cote,.33);
	float taches=.094+.697*eclaire*mousse+.162*frange;
	float clair_tronc=smoothstep(.172,.972,.737*cote_soleil+.41*taches);
	vec3 reflets=vec3(.064,.112,.021)*clair_tronc*(.253+.654*taches);
	reflets+=vec3(.028,.039,.023)*pow(clair_tronc,3.);
	ton*=1.-proche*clamp(f1*(.251-.231*clair_tronc)+f2*(.638-.281*clair_tronc)+f3*.212,.0,.76);
	ton+=vec3(.024,.046,.023)*f1*proche*(.4+.83*mousse);
	ton+=reflets*proche*(f1+.437*f2+.357*f3);
	float trou_haut=exp(-pow(abs(tige_oblique-7.33),2.)*21.);
	float trou_bas=exp(-pow(abs(tige_oblique-6.176),2.)*29.);
	ton+=vec3(.146,.204,.039)*clair_tronc*(f1*trou_bas+f2*trou_haut)*(.47+.57*mousse);
	float haie=(1.-smoothstep(-2.586,-1.47,axe.x))*fenetre(axe.y,3.8,11.,1.4);
	haie*=1.-smoothstep(6.6,7.99,p.y);
	float passage=exp(-pow(abs(axe.y-9.16),2.)*.335-.353*axe.x*axe.x)*feuillage;
	ton*=1.-.487*haie-.433*passage;
	ton+=vec3(.012,.026,.057)*passage;
	ton+=vec3(.123,.167,.008)*terre;
	ton+=vec3(.037,.095,.028)*fougeres*soleil_herbe;
	float pousses_du_fond=fenetre(axe.y,7.14,12.37,2.1)*fenetre(p.y,6.61,7.18,.36);
	ton+=vec3(.093,.18,.027)*pousses_du_fond*reflet;
	ton=mix(ton,vec3(.019,.053,.039),.069*feuillage+.179*f2*(1.-clair_tronc));
	ton+=fantome*approche*smoothstep(.75,2.,d);
	float sombre=1.-smoothstep(5.83,7.37,p.y);
	float reserve=exp(-.073*dot(axe-vec2(.59,4.7),axe-vec2(.59,4.7)));
	ton*=1.-(1.-reserve)*.217*sombre;
	ton+=vec3(.006,.011,.015)*sombre;
	ton+=vec3(.059,.097,.012)*soleil_herbe;
	ton+=vec3(.075,.187,.024)*smoothstep(8.71,12.67,d)*feuillage*brins*reflet;
	ton*=1.-min(1.,f2)*.171*proche;
	// Deux jours de la voûte coupent les sillons verticaux. L'ombre
	// d'une brindille sort de la bande, jusque sur les pousses basses.
	float ramille=grain(vec2(axe.x*15.32+.167*marbre,p.y*.516+axe.x*.544));
	float decoupe=clamp(.24+.872*cote+.327*marbre-.238*ramille,.0,1.08);
	float inclinaison=.549*(axe.x-mix(-1.156,1.548,smoothstep(-.4,.4,axe.x)));
	float faisceau=tige_oblique+inclinaison+.068*(eclaire-.63)+.11*(pli-.51);
	float lisere1=1.-smoothstep(.024,.219,abs(faisceau-6.714));
	float lisere2=1.-smoothstep(.037,.184,abs(faisceau-7.969));
	float lisere3=1.-smoothstep(.014,.151,abs(faisceau-5.651));
	float fendille=smoothstep(.334,.792,.527*marbre+.473*ramille);
	float contre=clamp(.716*f1+.419*f3,.0,1.);
	ton*=1.-contre*(.722-.516*fendille)*proche;
	ton*=1.-.277*f2*proche;
	ton=mix(ton,vec3(.029,.048,.036),.124*aubier);
	ton+=vec3(.24,.306,.093)*(lisere1*f1+.427*lisere2*f2)*(.09+1.013*decoupe)*proche*(.357+.643*humide);
	ton+=vec3(.126,.194,.053)*lisere3*proche*f1*(.162+.837*decoupe);
	ton+=vec3(.018,.029,.017)*fendille*aubier;
	ton*=mix(vec3(1.),vec3(.933,1.004,.693),.931*smoothstep(3.,11.,d));
	float sous_la_haie=(1.-smoothstep(6.23,6.897,p.y))*(1.-smoothstep(3.91,8.35,d));
	ton*=1.-.322*sous_la_haie*(1.-.611*soleil_herbe);
	ton+=vec3(.009,.013,.023)*sous_la_haie;
	ton+=vec3(.084,.146,.039)*eclaircie_haute*smoothstep(1.7,6.42,d);
	ton+=vec3(.062,.129,.033)*smoothstep(7.36,8.653,p.y)*smoothstep(2.62,13.43,d)*(1.-.881*aubier);
	ton+=vec3(.173,.341,.196)*fantome*1.321*approche*smoothstep(.76,2.079,d);
	// Franges de lumière dans l'air entre les deux premiers hêtres.
	// Le rayon s'arrête sur le premier obstacle visible, même à pied.
	vec3 axe_lumiere=normalize(vec3(-.801,1.278,-.227));
	vec3 percee=vec3(2865.129,8.094,-3916.049);
	vec3 vers=percee-oeil;
	float entre=dot(r,axe_lumiere);
	float longueur=max(.001,1.-entre*entre);
	float saillie=clamp((dot(vers,r)-dot(vers,axe_lumiere)*entre)/longueur,0.,min(d,15.));
	vec3 au_rayon=r*saillie-vers;
	float poussee=dot(au_rayon,axe_lumiere);
	vec3 va=au_rayon-poussee*axe_lumiere;
	float filtre_lueur=exp(-dot(va,va)*3.76)*fenetre(poussee,-1.7,3.8,1.11)*smoothstep(1.59,2.4,saillie);
	ton+=vec3(.091,.126,.026)*filtre_lueur;
	ton+=vec3(.018,.074,.054)*approche*lanterne;
	ton+=vec3(.098,.164,.022)*fougeres*(.263+1.672*reflet);
	ton+=vec3(.101,.221,.024)*soleil_herbe;
	ton=mix(ton,vec3(.029,.053,.041),.13*proche*(1.-reflet));
	ton=mix(ton,doux*vec3(.24,.51,.22)+ton*.792,.087*feuillage);
	// Le fût à droite est sur le revers du talus. La lumière se glisse
	// au bord de la branche et accroche le quart tourné vers l'ouest.
	float envers=smoothstep(.058,.762,f2);
	float versant_ombre=smoothstep(.391,1.581,axe.x)*(1.-smoothstep(7.14,21.,d))*(1.-smoothstep(6.7,7.991,p.y));
	ton*=1.-.278*versant_ombre;
	ton*=1.-envers*(.521-.237*fendille);
	ton*=1.-.246*f3;
	float reflet_oblique=(lisere2*.719+.397*exp(-abs(faisceau-7.597)*24.))*envers;
	ton+=vec3(.268,.415,.098)*reflet_oblique*decoupe*(.191+.636*clair_tronc);
	ton+=vec3(.021,.039,.006)*envers*humide*humide;
	float corce=smoothstep(.043,.476,f1);
	float nervure_bas=1.-smoothstep(.028,.116,abs(faisceau-5.785));
	float fente=exp(-abs(faisceau-6.175)*8.1)+.564*exp(-abs(faisceau-6.73)*8.4);
	ton+=vec3(.117,.173,.027)*(fente+nervure_bas*.843)*corce*(.46+.734*humide)*(.237+.625*fendille);
	ton+=vec3(.02,.029,.012)*corce*proche;
	ton+=vec3(.081,.109,.024)*envers*exp(-abs(faisceau-7.389)*8.31)*humide;
	ton+=vec3(.009,.015,.013)*envers;
	// Portées des branches projetées sur les nappes de brume lointaines.
	float claire_voie=textureLod(bruit,ramure*.024+vec2(.0021*sin(TIME*.284),.0),2.1).r;
	float recule=smoothstep(5.2,17.1,d)*(1.-smoothstep(32.,43.,d));
	ton*=1.-.548*recule*smoothstep(.397,.648,claire_voie);
	ton+=vec3(.151,.29,.037)*recule*smoothstep(.516,.768,reflet);
	float nuit=feuillage*(1.-smoothstep(3.8,6.17,d));
	ton*=1.-nuit*.349;
	ton+=vec3(.003,.007,.012)*nuit;
	ton+=vec3(.062,.289,.019)*filtre*(1.-aubier);
	float point_de_jour=pow(max(.0,dot(r,normalize(vec3(-.83,.193,-.514)))),27.);
	ton+=vec3(.063,.107,.041)*point_de_jour*smoothstep(3.21,11.3,d)*claire_voie;
	ton+=vec3(.027,.059,.013)*feuillage*reflet*soleil_herbe;
	ton+=vec3(.046,.174,.017)*frisures*reflet*feuillage;
	// La partie des fûts qui se tourne vers la trouée reçoit une
	// lumière rasante. Les lames suivent l'écorce de chaque arbre.
	float fente_gauche=1.-smoothstep(.014,.093,abs(faisceau-6.522));
	float fente_droite=1.-smoothstep(.018,.158,abs(faisceau-7.849));
	float persiennes=.713+.287*cos(faisceau*32.+pli*.752);
	float lueur=corce*(.666*nervure_bas+.871*fente_gauche)+envers*(.563*fente_droite+.249*lisere2);
	float rive_claire=corce*(1.-smoothstep(-1.251,-1.023,axe.x));
	rive_claire+=envers*(1.-smoothstep(1.47,1.673,axe.x));
	ton*=1.-(.219*corce+.374*envers)*(1.-.41*rive_claire);
	ton+=vec3(.029,.033,.039)*corce*smoothstep(6.517,8.476,p.y);
	ton+=vec3(.033,.059,.009)*frisures*reflet*feuillage;
	ton+=vec3(.029,.065,.016)*pousses_du_fond*feuillage;
	ton+=vec3(.243,.337,.036)*lueur*persiennes*(.074+.916*rive_claire);
	ton+=vec3(.031,.039,.017)*fendille*rive_claire;
	ton+=vec3(.184,.227,.028)*pousses_du_fond*reflet*feuillage;
	ton+=vec3(.091,.141,.032)*reflet*soleil_herbe;
	// Un tronc frôlé à la sortie du coude masque le poudroiement.
	float recul=1.-smoothstep(.89,2.91,d);
	ton=mix(ton,net*vec3(.39,.714,.303)+vec3(.009,.027,.02),.791*recul);
	float v=length((oeil.xz-fond)/vec2(59.,72.));
	float visible=(1.-smoothstep(.21,.98,v))*(1.-smoothstep(8.7,21.6,oeil.y));
	visible*=smoothstep(2.,5.,oeil.y)*(1.-smoothstep(.323,.781,r.y));
	ALBEDO=max(ton,vec3(.001));
	ALPHA=visible*(1.-.643*smoothstep(.46,.93,soir));
}
