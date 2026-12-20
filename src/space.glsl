#version 330
uniform vec4 state;
uniform vec2 sun;
uniform float time;
in vec2 uv;
out vec4 color;
float bell(vec2 h){return exp2(-dot(h,h));}
float hash(vec2 p){
 vec3 c=fract(p.xyx*vec3(.1031,.103,.0973));c+=dot(c,c.yzx+33.33);
 return fract((c.x+c.y)*c.z);
}
void main(){
 vec2 pos=uv*vec2(1920.,1080.);vec2 q=(pos-vec2(960.,540.))/1080.;
 float heat=state.x;float cold=state.y;float hit=state.z;float focus=state.w;
 vec3 gold=mix(vec3(1.,.573,.191),vec3(.29,.7,1.),cold);
 vec3 low=mix(vec3(.023,.035,.054),vec3(.042,.018,.012),heat);
 vec3 fill=vec3(.09,.20,.248);
 vec3 base=low+fill*(.42+.18*cold)*bell((q+vec2(.48,.26))*vec2(2.4,1.74));
 vec2 shift=vec2(.044*sin(time*.16),.06*cos(time*.14));
 base+=gold*(.055+.018*hit)*bell((q-vec2(.47,.22)+shift)*vec2(2.35,1.9));
 base+=mix(gold,fill,.69)*.032*bell((q-vec2(-.53,.07)+shift)*vec2(4.,3.8));
 vec2 dr=pos-sun;
 base+=gold*(.088+.045*hit+.025*focus)*bell(dr/vec2(250.,168.));
 float m=cos(q.x*4.-time*.062);
 float z=q.y-.30+.10*m+.04*sin(9.*q.x+time*.13);
 float h=.55+.41*sin(q.x*5.+time*.14);
 float z0=z/(.19+h);
 float lines=abs(fract(94.*z0)-.5);
 float v=1.-smoothstep(0.,max(.04,fwidth(z0)*100.),lines);
 base+=mix(fill,gold,.48+.49*q.x)*(.015+.065*v)*exp2(-16.*z0*z0)*(.54+.46*cos(q.x*3.7+time*.18));
 base*=.64+.36*bell(q*vec2(1.19,2.));
 float grain=(hash(floor(gl_FragCoord.xy)+floor(time*24.))-.5)*.004;
 color=vec4(max(vec3(0.),base+vec3(grain)),1.);
}
