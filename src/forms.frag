#version 330
in vec2 coord,sampleAt;
flat in vec4 shape,ink;
flat in vec2 size;
uniform float px;
uniform sampler2D letters,photoA,photoB;
out vec4 f;
void main(){
 float v=1.,d=0.;vec3 light=vec3(0.);vec3 c=ink.rgb;
 if(shape.x<.5){
  d=length(vec2(max(0.,abs(coord.x)-size.x),coord.y));
  v=clamp(.5-(d-size.y)/px,0.,1.);
  if(shape.z>.01) light=c*(.28*exp(-d*4.0/shape.z))*ink.a;
 }else if(shape.x<1.5)v=clamp(.5-(abs(length(coord)-size.x)-shape.y*.5)/px,0.,1.);
 else if(shape.x<2.5)v=clamp(.5-(length(coord)-size.x)/px,0.,1.);
 else if(shape.x<3.5){vec2 b=abs(coord)-size;v=clamp(.5-max(b.x,b.y)/px,0.,1.);}
 else if(shape.x<4.5){
  vec2 uv=coord/size;float h=clamp(1.-length(uv),0.,1.);
  f=vec4(ink.rgb*ink.a*h*h*h,0.);return;
 }else if(shape.x<5.5){v=texture(letters,sampleAt).r;}
 else if(shape.x<6.5){
  // Mark I archival schematic: invert white paper into warm-gold blueprint etching on obsidian
  vec3 raw=texture(photoA,sampleAt).rgb;
  float luma=dot(raw,vec3(.299,.587,.114));
  float inkAmt=smoothstep(.88,.22,luma);
  vec2 edge=abs(sampleAt-.5)*2.;
  float vig=smoothstep(1.0,.86,max(edge.x,edge.y));
  vec3 paper=vec3(.048,.072,.096);
  vec3 etching=mix(vec3(1.,.82,.50),vec3(1.,.96,.86),inkAmt*.55);
  c=mix(paper,etching,inkAmt*.92);
  v=mix(.78,1.,inkAmt)*vig;
 }else{
  // Deep Blue museum photo: tight-crop bright margins, warm archival grade + dark vignette
  vec2 crop=vec2(.11,.03)+sampleAt*vec2(.78,.91);
  vec3 raw=texture(photoB,crop).rgb;
  float luma=dot(raw,vec3(.299,.587,.114));
  vec3 warm=mix(vec3(.04,.055,.075),vec3(1.,.89,.70),pow(clamp(luma*1.05,0.,1.),1.08));
  c=mix(raw,warm,.52);
  vec2 e=abs(sampleAt-.5)*2.;
  float vig=1.-.42*smoothstep(.58,1.08,length(e*vec2(.92,.85)));
  c*=vig;
  v=smoothstep(1.0,.92,max(e.x,e.y));
 }
 float a=clamp(v*ink.a,0.,1.);
 f=vec4(c*a+light,a);
}
