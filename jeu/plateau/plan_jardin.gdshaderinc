// Distance signée au bord des allées, négative sur les dalles.
// Les brins et le revêtement lisent le même dessin, à l'échelle du jardin.
float allees_jardin(vec2 lieu,vec2 dimensions,int id) {
	float rho=length(lieu/dimensions);
	// Prairie de l'ouest. Une trace courbe dans l'herbe et deux cuvettes
	// d'eau peu profonde remplacent les grandes allées des jardins.
	if (id==3) {
		float x=lieu.x+19.8;
		float axe=-10.54+.211*x+.225*sin((x+.21)*2.955);
		float sentier=abs(lieu.y-axe)-.172-.051*cos(lieu.x*5.012);
		return min(sentier,(.995-rho)*dimensions.y);
	}
	if (id==6) {
		float anse=.712+.106*sin(lieu.x*.117)+.049*cos(lieu.y*.178+.551*sin(lieu.x*.223));
		float nappe = (rho-anse)*dimensions.y;
		nappe = max(nappe,6.17-length((lieu-vec2(-23.,-9.))*vec2(.793,1.08)));
		nappe = max(nappe,9.24-length((lieu-vec2(27.,-2.))*vec2(.48,1.34)));
		nappe = max(nappe,10.26-length((lieu-vec2(39.,-11.))*vec2(.51,1.14)));
		return min(nappe,(.978-rho)*dimensions.y);
	}
	if (id==7) return (rho-.938)*dimensions.y;
	if (id==4) {
		float anse=.791+.09*sin(lieu.x*.197)+.08*cos(lieu.y*.089+.551*sin(lieu.x*.275));
		return min(rho-anse,.992-rho)*dimensions.y;
	}
	if (id==5) return (.992-rho)*dimensions.y;
	float radial=min(abs(lieu.x),abs(lieu.y));
	float biais=abs(abs(lieu.x*dimensions.y/dimensions.x)-abs(lieu.y))*.707;
	float distance_voie=min(min(radial-1.42,biais-1.22),abs(rho-.583)*dimensions.y-1.38);
	float centre=length(lieu)-10.16;
	if (id==0) {
		centre=length(lieu+vec2(.0,4.25))-11.82;
		distance_voie=min(distance_voie,max(abs(lieu.x)-5.8,19.1-lieu.y));
		distance_voie=min(distance_voie,length(lieu-vec2(.0,26.76))-7.82);
		distance_voie=min(distance_voie,length(abs(lieu+vec2(0.,4.25))-vec2(15.8,13.6))-2.28);
	}
	if (id==1) distance_voie=min(distance_voie,length(abs(lieu)-vec2(9.2146))-2.2);
	if (id==2) {
		centre=max(abs(lieu.x)-11.71,abs(lieu.y)-11.59);
		distance_voie=min(distance_voie,length(vec2(abs(lieu.x)-14.43,lieu.y))-1.94);
	}
	return min(min(centre,distance_voie),(.968-rho)*dimensions.y);
}
