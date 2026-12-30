shader_type spatial;
render_mode unshaded, cull_disabled, fog_disabled;

#include "res://plateau/parvis.gdshaderinc"
#include "res://plateau/empreintes.gdshaderinc"
uniform sampler2D regions : repeat_disable,filter_linear_mipmap;
uniform bool ville=false;
uniform float plancher=0.;
uniform sampler2D sous_bois : hint_default_black,repeat_disable,filter_linear_mipmap;
uniform vec2 entree_rue;
uniform int bosquets=0;
uniform vec4 houppiers[16];
uniform sampler2D bruit : repeat_enable,filter_linear_mipmap;
uniform vec3 origine_piece;
uniform vec4 emprise;
uniform int portees=0;
uniform vec4 ombres[8];
uniform vec2 repere;
uniform int qualite=2;
uniform float soir=0.;
varying vec3 p;
varying vec3 n;
varying flat float couche;

void vertex(){
	p=mat3(MODEL_MATRIX)*VERTEX+MODEL_MATRIX[3].xyz-origine_piece;
	n=MODEL_NORMAL_MATRIX*NORMAL;
	couche=round(UV2.x);
	if((couche==46.||couche==47.||couche==34.||couche==38.)&&qualite>0){
		float vent=sin(TIME*1.07+p.x*.72+p.z*.91)+.43*sin(TIME*1.863+p.x*.79-p.z*.24);
		VERTEX.x+=vent*.047*clamp(p.y*.933,.0,1.9);
	}
}

void fragment(){
	if(p.y<.371&&all(greaterThan(p.xz,emprise.xy))&&all(lessThan(p.xz,emprise.zw))) discard;
	vec3 normale=normalize(n);
	vec3 oeil=CAMERA_POSITION_WORLD-origine_piece;
	if(dot(normale,oeil-p)<0.) normale=-normale;
	float distance_oeil=length(p-oeil);
	float jour=1.-soir;
	vec3 soleil=normalize(vec3(-.337,.373+.362*jour,.533));
	float face=clamp(dot(normale,soleil),.0,1.);
	float haut=max(normale.y,.0);
	float nuage=texture(bruit,(p.xz+vec2(.047*TIME,.014*TIME))*.0295).r;
	float pente=texture(bruit,p.xz*.111+vec2(.239,.117)).r;
	vec2 uv=abs(normale.y)>.65?p.xz:(abs(normale.x)>abs(normale.z)?p.zy:p.xy);
	float grain=texture(bruit,uv*.463).r;
	vec3 ton=clamp(COLOR.rgb,vec3(0.),vec3(1.));
	float reflet=.0;
	// 19 identifie les pentes et les berges du bourg, y compris au-dessus du seuil.
	bool colline=couche==4.&&abs(UV2.y-19.)<.1;
	if(colline||(couche==4.&&p.y<.03&&haut>.91)){
		vec2 motif=p.xz*vec2(1.776,2.935);
		float net=1.-smoothstep(.067,.81,length(fwidth(motif)));
		motif.x+=mod(floor(motif.y),2.)*.5;
		motif+=.018*vec2(nuage,pente);
		vec2 pied=abs(fract(motif)-.5);
		float joint=smoothstep(.454,.506,max(pied.x,pied.y));
		float pave=texture(bruit,(floor(motif)+.5)*.032).r;
		float teinte=.642+.513*grain+.178*nuage;
		ton*=teinte*mix(1.,(.794+.368*pave)*(1.-.545*joint),net);
		if(ville){
			vec2 q=entree_rue+repere*p.x+vec2(-repere.y,repere.x)*p.z;
			vec2 decalage=vec2(pente,grain)-.5;
			float empreinte=texture(parvis,adresse_parvis(q+decalage*.131)).r;
			vec2 voie=texture(regions,(q+vec2(2240.,5280.)+.729*decalage)/10240.).rg;
			float sol_nu=terre_arriere(q+.451*decalage);
			empreinte=max(empreinte,.732*max(max(voie.r,voie.g),sol_nu));
			ton=mix(ton,vec3(.39,.227,.112)*(.592+.768*grain),sol_nu);
			float herbe=1.-smoothstep(.112,.385,empreinte+.173*(pente-.45));
			vec3 jardin=mix(vec3(.079,.147,.045),vec3(.382,.503,.163),smoothstep(.26,.819,pente+.295*grain));
			float trace=1.;
			for(int i=0;i<bosquets;i++){
				vec4 t=houppiers[i];
				vec2 d=p.xz-t.xy;
				float fosse=length(d)/max(.071,t.w);
				float cime=length(d-vec2(.219,-.417)*t.z)/max(.099,.873*t.w);
				trace=min(trace,min(.316+.684*smoothstep(.037,.46,fosse),.529+.381*grain+.471*smoothstep(.493,1.09,cime)));
				herbe=max(herbe,1.-smoothstep(.457,1.01,fosse));
			}
			if(plancher>0.||colline){
				vec2 local=p.xz+.714*decalage;
				float ombre=texture(sous_bois,.5+local/512.).r;
				float touffe=texture(bruit,local*vec2(.049,.035)).r;
				float pres=texture(bruit,local*vec2(.016,.023)).r;
				// Masses d'herbe au lieu de points très contrastés au pied des baies.
				jardin=mix(vec3(.032,.086,.024),vec3(.183,.336,.048),smoothstep(.18,.795,pres*.55+touffe*.421+grain*.141));
				jardin+=vec3(.052,.057,.024)*smoothstep(.649,.764,touffe*grain*1.71);
				trace*=1.-.86*ombre;
				float bord=1.-smoothstep(.05,.313,p.y+plancher+.345-.048*pente);
				if(colline){
					float hautes=smoothstep(.33,.887,touffe*.81+.29*pres);
					jardin=mix(jardin,vec3(.16,.29,.051)*(.71+.485*grain),.42);
					jardin+=vec3(.076,.097,.012)*hautes;
					float pierraille=1.-smoothstep(.543,.893,haut);
					jardin=mix(jardin,vec3(.203,.167,.112)*(.471+.835*pente),pierraille);
					float grand=texture(bruit,q*.057).r;
					float terre=smoothstep(.178,.564,voie.r+.157*decalage.x);
					ton=mix(ton*vec3(.78,.718,.634),mix(vec3(.228,.158,.099),vec3(.441,.329,.223),grand),terre);
					ton*=.674+.251*grain+.325*nuage;
					trace*=.87+.315*smoothstep(.161,.787,nuage);
				} else jardin=mix(jardin,vec3(.269,.197,.104)*(.731+.517*grain),bord);
			}
			ton=mix(ton,jardin*(.691+.448*grain),herbe)*trace;
		}
	}else if(couche==29.){
		float brin=texture(bruit,uv*.816).r;
		float foin=clamp(.19+nuage*.508+pente*1.047-.276,.0,1.);
		ton=mix(ton*.694,ton*vec3(1.73,1.466,1.118),foin)*(.35+1.23*brin);
		ton=mix(ton,vec3(.383,.264,.127),smoothstep(.634,.927,pente)*nuage);
	}else if(couche==2.||couche==5.){
		vec2 coupe=uv*vec2(1.085,.106);
		ton*=.395+.778*texture(bruit,coupe).r+.417*grain;
	}else if(couche==1.||couche==8.){
		vec2 ligne=vec2(uv.x*3.47,uv.y*3.6);
		vec3 couverture=couche==1.?vec3(.558,.195,.101):vec3(.181,.258,.319);
		ton=mix(ton,couverture,.375+.567*smoothstep(.262,.861,ton.g))*(.53+.782*grain);
		ton*=.882+.118*abs(sin(ligne.x*3.14159))-.164*smoothstep(.839,.968,fract(ligne.y));
	}else if(couche==27.){
		ton=mix(ton,vec3(.683,.415,.143),.489)*(.65+.638*grain+.209*cos(uv.x*111.));
	}else if(couche==46.||couche==34.||couche==38.||couche==11.){
		float transparence=max(.0,dot(normalize(oeil-p),-soleil));
		ton*=vec3(1.19,1.046,.826)*(.646+.821*grain+.42*transparence);
		face=max(.34,face);
		ton*=.62+.379*smoothstep(.021,.727,normale.y+.652*grain)+.466*smoothstep(.39,.789,grain);
	}else if(couche==7.||couche==6.)reflet=couche==7.?1.945:.615;
	else ton*=.797+.497*grain;
	float contact=smoothstep(-.08,1.5,p.y+plancher);
	vec3 ambiante=mix(vec3(.108,.113,.187),vec3(.601,.721,.847),jour);
	vec3 direct=mix(vec3(.965,.434,.166),vec3(1.193,1.165,.914),jour);
	float trouee=smoothstep(.325,.67,nuage+.05*pente);
	vec3 reponse=ambiante*(.768+.302*haut)+direct*(.74+.28*trouee)*face;
	vec3 c=ton*reponse*(.667+.334*contact)+reflet*ton*(1.72-.613*jour);
	if((colline||p.y<.461) && distance_oeil<67. && portees>0){
		vec2 q=repere*p.x+vec2(-repere.y,repere.x)*p.z;
		float trace=1.;
		for(int j=0;j<portees;j++){
			vec2 ecart=q-ombres[j].xy;
			float haut=min(6.,ombres[j].w);
			vec2 auvent=vec2(.115,-.217)*haut;
			vec2 d=abs(ecart-auvent)-ombres[j].zw-abs(auvent);
			trace=min(trace,smoothstep(-.012,.379+.177*haut,max(d.x,d.y)));
		}
		c*=mix(vec3(.452,.513,.618),vec3(1.),colline?trace:mix(trace,1.,smoothstep(.087,.456,p.y)));
	}
	float bleu=1.-exp(-distance_oeil*((plancher>0.||colline?.00244:(ville?.00317:.0051))+.003*soir));
	vec3 brume=mix(vec3(.263,.176,.175),vec3(.63,.758,.812),jour);
	ALBEDO=mix(c,brume,bleu*bleu*(1.42-.42*bleu));
}
