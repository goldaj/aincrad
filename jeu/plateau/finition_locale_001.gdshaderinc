// Surcouche optionnelle. Les couches historiques, contacts et lumières restent intacts.
// params: échelle UV x/y, amplitude albedo, biais rugosité. detail: couche, relief m, graine, activation.
instance uniform vec4 fini_param = vec4(1.,1.,0.,0.);
instance uniform vec4 fini_detail = vec4(-1.,0.,0.,0.);

void finition_locale(vec3 p, vec2 st, float type_couche, inout vec3 c, inout vec3 n, inout float rug) {
    // Uniforme par instance : même branche sur chaque primitive de cette instance.
    if(fini_detail.w < .5) return;
    vec2 motif=st*fini_param.xy+vec2(fini_detail.z*7.173,fini_detail.z*13.817);
    vec2 dx=dFdx(motif), dy=dFdy(motif);
    float h=textureGrad(bruit,motif,dx,dy).r-.5;
    float fade=1.-smoothstep(.08,.45,max(length(dx),length(dy)));
    // Gradients monde de hauteur (repère métrique p), clamp pour éviter relief exagéré.
    vec3 dpdx=dFdx(p), dpdy=dFdy(p);
    vec3 r1=cross(dpdy,n),r2=cross(n,dpdx);
    float det=dot(dpdx,r1);
    vec3 g=vec3(0.);
    if(abs(det)>1e-8) g=(dFdx(h)*r1+dFdy(h)*r2)/det;
    // La sélection de couche est testée après les dérivées, pour éviter de les
    // calculer dans une branche divergente selon les matériaux du même meuble.
    if(type_couche != fini_detail.x) return;
    c*=1.+fini_param.z*h*2.*fade;
    rug=clamp(rug+fini_param.w+fini_param.z*.25*h*fade,.08,.98);
    vec3 relief=g*fini_detail.y*fade;
    relief*=min(1.,.28/max(length(relief),1e-6));
    n=normalize(n-relief);
}
