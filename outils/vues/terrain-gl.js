// Projection orthographique pour l’étude du plateau. Les hauteurs physiques restent inchangées.
window.vueTerrain = (function () {
  "use strict";
  const { sin, cos, PI } = Math;
  function reperer({ cap, pente, amplitude, cx, cz, cy, largeur, hauteur, echelle, rayon }) {
    const a = (cap * PI) / 180,
      b = (pente * PI) / 180,
      u = cos(a),
      v = sin(a),
      i = sin(b),
      j = cos(b);
    const x = [u, 0, -v],
      y = [-v * i, j, -u * i],
      z = [v * j, i, u * j];
    const sx = (2 * echelle) / largeur,
      sy = (2 * echelle) / hauteur,
      sz = -1 / (rayon * 4);
    const produit = (t) => t[0] * cx + t[1] * cy * amplitude + t[2] * cz;
    const matrice = new Float32Array([
      x[0] * sx,
      y[0] * sy,
      z[0] * sz,
      0,
      x[1] * sx,
      y[1] * sy,
      z[1] * sz,
      0,
      x[2] * sx,
      y[2] * sy,
      z[2] * sz,
      0,
      -produit(x) * sx,
      -produit(y) * sy,
      -produit(z) * sz,
      1,
    ]);
    const point = (est, h, sud) => [
      largeur / 2 + ((est - cx) * u - (sud - cz) * v) * echelle,
      hauteur / 2 + (((est - cx) * v + (sud - cz) * u) * i - (h - cy) * amplitude * j) * echelle,
    ];
    // Inverse au niveau indiqué, puis décalage selon la hauteur d’intersection.
    const sol = (px, py, h = cy) => {
      const dx = (px - largeur / 2) / echelle,
        dy = ((py - hauteur / 2) / echelle + (h - cy) * amplitude * j) / i;
      return [cx + u * dx + v * dy, cz - v * dx + u * dy];
    };
    return { matrice, point, sol, i, j };
  }
  const vs = `#version 300 es
precision highp float;
layout(location=0) in vec3 position;
layout(location=1) in vec3 normale;
layout(location=2) in vec2 uv;
uniform mat4 proj;
uniform float mult;
out vec3 nord;
out vec3 site;
out vec2 st;
void main(){
  site=position;
  nord=normalize(vec3(normale.x*mult,normale.y,normale.z*mult));
  st=uv;
  gl_Position=proj*vec4(position.x,position.y*mult,position.z,1.);
}`;
  const fs = `#version 300 es
precision highp float;
uniform sampler2D carte;
uniform int hypsometrie;
uniform vec3 soleil;
uniform float rayon;
uniform float carreau;
uniform float maxH;
uniform float minH;
in vec3 nord;
in vec3 site;
in vec2 st;
out vec4 couleur;
vec3 terrain(float h){
  float t=clamp((h-minH)/(maxH-minH),0.,1.);
  vec3 c=mix(vec3(.15,.32,.50),vec3(.21,.60,.69),smoothstep(.0,.118,t));
  c=mix(c,vec3(.31,.72,.68),smoothstep(.115,.155,t));
  c=mix(c,vec3(.6,.81,.56),smoothstep(.15,.31,t));
  c=mix(c,vec3(.9,.79,.5),smoothstep(.30,.48,t));
  c=mix(c,vec3(.68,.4,.29),smoothstep(.45,.7,t));
  return mix(c,vec3(1.,.98,.86),smoothstep(.7,1.,t));
}
void main(){
  vec3 n=normalize(nord);
  float ombre=clamp(dot(n,soleil),-.4,1.);
  float intensite=clamp(.65+.49*ombre+.065*n.y,.46,1.14);
  vec3 base=texture(carte,st).rgb;
  if(hypsometrie==1){
    base=terrain(site.y);
    float pas=5.;
    float devers=max(fwidth(site.y),0.002);
    float d=abs(site.y-pas*floor(site.y/pas+.5));
    float trait=(1.-smoothstep(.38*devers,1.05*devers,d))*(1.-smoothstep(.44,1.9,devers))*smoothstep(.002,.012,devers);
    base=mix(base,vec3(.03,.20,.24),.4*trait);
  }
  vec3 teinte=mix(vec3(.78,.89,1.),vec3(1.02,1.01,.966),smoothstep(-.25,.62,ombre));
  vec3 sol=base*teinte*intensite;
  float bord=rayon-length(site.xz);
  float contour=1.-smoothstep(.65*carreau,1.8*carreau,bord);
  couleur=vec4(mix(sol,vec3(.96,.83,.57),contour*.8),1.);
}`;
  function creer(gl, terrain, image) {
    const { r, d } = terrain;
    function nuance(type, source) {
      const sh = gl.createShader(type);
      gl.shaderSource(sh, source);
      gl.compileShader(sh);
      if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(sh));
      return sh;
    }
    const prog = gl.createProgram();
    gl.attachShader(prog, nuance(gl.VERTEX_SHADER, vs));
    gl.attachShader(prog, nuance(gl.FRAGMENT_SHADER, fs));
    gl.linkProgram(prog);
    if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) throw Error(gl.getProgramInfoLog(prog));
    const uni = Object.fromEntries(
      ["proj", "mult", "soleil", "hypsometrie", "carte", "rayon", "carreau", "minH", "maxH"].map((k) => [
        k,
        gl.getUniformLocation(prog, k),
      ]),
    );
    gl.useProgram(prog);
    gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
    let texture = image;
    const maxi = gl.getParameter(gl.MAX_TEXTURE_SIZE);
    if (image.naturalWidth > maxi) {
      texture = document.createElement("canvas");
      texture.width = texture.height = maxi;
      texture.getContext("2d").drawImage(image, 0, 0, maxi, maxi);
    }
    gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, texture);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    const ext = gl.getExtension("EXT_texture_filter_anisotropic");
    if (ext)
      gl.texParameterf(
        gl.TEXTURE_2D,
        ext.TEXTURE_MAX_ANISOTROPY_EXT,
        Math.min(4, gl.getParameter(ext.MAX_TEXTURE_MAX_ANISOTROPY_EXT)),
      );
    gl.generateMipmap(gl.TEXTURE_2D);
    gl.uniform1i(uni.carte, 0);
    gl.uniform1f(uni.rayon, r);
    gl.uniform1f(uni.minH, d.mnt.minimum);
    gl.uniform1f(uni.maxH, d.mnt.maximum);
    gl.enable(gl.DEPTH_TEST);
    gl.enable(gl.CULL_FACE);
    const buffers = new Map();
    function preparer(m) {
      const vao = gl.createVertexArray();
      gl.bindVertexArray(vao);
      gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
      gl.bufferData(gl.ARRAY_BUFFER, m.data, gl.STATIC_DRAW);
      for (const [idx, n, p] of [
        [0, 3, 0],
        [1, 3, 12],
        [2, 2, 24],
      ]) {
        gl.enableVertexAttribArray(idx);
        gl.vertexAttribPointer(idx, n, gl.FLOAT, false, 32, p);
      }
      gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer());
      gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, m.elements, gl.STATIC_DRAW);
      buffers.set(m.saut, vao);
      return vao;
    }
    return function dessiner(cam, mesh, etat) {
      gl.useProgram(prog);
      gl.viewport(0, 0, gl.drawingBufferWidth, gl.drawingBufferHeight);
      gl.clearColor(0, 0, 0, 0);
      gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
      gl.uniformMatrix4fv(uni.proj, false, cam.matrice);
      gl.uniform1f(uni.mult, etat.amplitude);
      gl.uniform1i(uni.hypsometrie, etat.couleurs ? 1 : 0);
      gl.uniform1f(uni.carreau, 1 / etat.echelle);
      gl.uniform3f(uni.soleil, -0.582, 0.668, -0.463);
      gl.bindVertexArray(buffers.get(mesh.saut) || preparer(mesh));
      gl.drawElements(gl.TRIANGLES, mesh.ni, gl.UNSIGNED_INT, 0);
      if (gl.getError() !== gl.NO_ERROR) throw Error("Échec du rendu de la grille");
    };
  }
  return { creer, reperer };
})();
