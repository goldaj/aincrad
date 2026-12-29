// Balayage de la lumière du soir sur la place. Le haut de la coupole
// et les dallages à l'ombre des galeries ne reçoivent pas le même bain.
vec3 cuivres(vec3 teinte, vec3 base, vec3 p, vec3 n, float a, float d) {
	vec2 f=p.xz-vec2(2834.,3062.);
	float aube=1.-smoothstep(193.,232.,a);
	float lumiere=smoothstep(-113.,91.,(f.x-.321*f.y)+.062*p.y);
	float pan=smoothstep(-32.,23.,f.x+61.-.319*f.y+.038*p.y);
	float bras=(1.-smoothstep(13.,31.,abs(f.y+.186*f.x+35.)))*(1.-smoothstep(-2.,14.,f.x));
	vec3 ombre=vec3(.269,.032,.063);
	vec3 terre=p.y<2. ? vec3(1.412,.776,.534) : vec3(1.056,.868,.721);
	vec3 suite=teinte*mix(ombre,terre,.313*lumiere+.687*pan);
	float bord=fenetre(a,165.,221.,28.);
	suite*=1.-.218*bord;
	float pavage=(1.-smoothstep(.131,.633,p.y))*(1.-smoothstep(208.,222.,a));
	vec2 uv=vec2(atan(f.x+.0002,f.y+.0002),a);
	float bandeau=1.-smoothstep(.674,1.67,abs(a-182.3));
	float bris=grain(p.xz*.0111);
	float dallage=.884+.192*grain(p.xz*.039)+.334*(bris-.5);
	float trait=1.-smoothstep(.3,1.12,abs(mod(a+.12,14.)-7.));
	float tour=1.-smoothstep(.26,1.14,abs(cos(uv.x*42.)*a*.028));
	vec3 mosa=vec3(.421,.206,.109)*dallage*(1.-.286*trait-.097*tour);
	mosa*=.1+.63*pan+.273*lumiere;
	mosa*=1.-.842*bras;
	suite=mix(suite,mosa,pavage*smoothstep(6.,31.,a)*.346);
	suite*=1.-.643*bandeau;
	// Les bas-reliefs au pied du portail prennent la couleur des
	// dalles émaillées par réflexion. Le seuil lui-même demeure bleu.
	float eteint=1.-smoothstep(.12,.247,base.b-base.r);
	float pieds=1.-smoothstep(4.,11.,p.y);
	float reflet=(1.-smoothstep(13.71,22.26,a))*pieds*eteint*(1.-smoothstep(26.,49.,d));
	float creux=dot(n,normalize(vec3(.623,.518,.385)));
	float centre=smoothstep(-.224,.857,creux);
	vec3 ecarlate=min(base,vec3(1.63))*vec3(.624,.096,.183)*(.409+.943*centre);
	ecarlate+=vec3(.027,.005,.013);
	suite=mix(suite,ecarlate,reflet);
	float horloge=(1.-smoothstep(11.,13.,a))*smoothstep(7.,11.,p.y);
	float haut=smoothstep(41.,74.,p.y);
	float poli=.311+.91*smoothstep(-.392,.285,-.84*n.x-.11*n.z+.563*n.y);
	vec3 campanile=base*vec3(1.153,1.177,.963)*poli+vec3(.036,.017,.009);
	campanile*=1.-.419*smoothstep(60.,72.,p.y);
	float eclaire=pow(max(0.,dot(normalize(vec3(-.278,.872,-.44)),n)),24.);
	campanile+=vec3(.83,.423,.195)*eclaire*smoothstep(61.,68.,p.y);
	suite=mix(suite,campanile,horloge);
	return mix(teinte,suite,soir*(1.-smoothstep(220.,273.,a)));
}

// Le grain de la pierre et les deux lèvres de la gravure sont indépendants
// des joints du dallage de la Cité, même à quelques centimètres des marches.
vec3 pierre_arrivee(vec3 teinte, vec3 p, vec3 n, float d) {
	vec2 q=p.xz-vec2(2856.24,2945.86);
	vec2 tablier=vec2(dot(q,vec2(.83038,-.55720)),dot(q,vec2(.55720,.83038)));
	float t=fenetre(tablier.y,-3.18,4.421,.176)*(1.-smoothstep(3.,3.12,abs(tablier.x)));
	t*=smoothstep(.196,.267,p.y);
	float relief=grain(tablier*.293+p.y*.069);
	float air=dot(n,normalize(vec3(.012,.563,.816)));
	float versant=smoothstep(-.728,.477,air);
	float flanc=smoothstep(.15,.83,tablier.y);
	float bloc=fenetre(tablier.y,-.491,.128,.17)*fenetre(p.y,.951,3.116,.13);
	float h=dot(teinte,vec3(.28,.61,.11));
	float fibre=grain(tablier*.054+p.y*.146);
	vec3 breche=vec3(.754,.687,.521)*(.914+.152*fibre+.127*(relief-.5));
	vec3 dalle=mix(teinte,breche,.079+.073*flanc);
	dalle*=.314+.834*versant;
	dalle=mix(dalle,dalle*vec3(.712,.827,.757)+vec3(.054,.062,.047),bloc);
	vec3 pierre=teinte*vec3(1.037,.928,.832)*(.274+versant*.842);
	pierre+=vec3(.368,.299,.194)*(.079+.698*versant);
	dalle=mix(dalle,pierre,smoothstep(2.42,3.461,p.y));
	dalle+=vec3(.226,.269,.216)*smoothstep(.598,.76,n.y)*exp(-length(tablier-vec2(.2,1.497))*.924);
	dalle*=.221+.921*smoothstep(.008,.193,h);
	float doux=smoothstep(2.,11.,d);
	dalle=mix(dalle,dalle*vec3(.96,.887,.833)+vec3(.094,.094,.056),.054+.254*doux);
	float colore=dot(n,normalize(vec3(.669,.39,.572)));
	float biseau=fenetre(abs(tablier.x),2.22,2.77,.16)*smoothstep(.832,1.56,p.y);
	dalle*=1.-biseau*(.644-.249*colore);
	dalle*=1.-.212*(1.-smoothstep(.09,.22,dot(teinte,vec3(.24,.62,.14))));
	return mix(teinte,dalle,t);
}
