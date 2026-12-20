#version 330
uniform sampler2D rgb;
uniform float frameSeed;
out vec4 outColor;
float hash12(vec2 p){
 vec3 p3=fract(vec3(p.xyx)*.1031);
 p3+=dot(p3,p3.yzx+33.33);
 return fract((p3.x+p3.y)*p3.z);
}
float tpdf(vec2 p){
 // Triangular-PDF dither in [-0.5, +0.5] LSB to eliminate 8-bit dark-gradient banding
 float r1=hash12(p+vec2(frameSeed,frameSeed*1.37));
 float r2=hash12(p+vec2(frameSeed*2.11+17.3,frameSeed*.73+9.1));
 return (r1+r2-1.)*(.65/255.);
}
float val(ivec2 p,vec3 coeff,float offset,bool sub){
 vec3 c=sub?texture(rgb,(vec2(2*p)+1.)/vec2(textureSize(rgb,0))).rgb:texelFetch(rgb,p,0).rgb;
 c=clamp(c,0.,1.);
 float d=sub?0.:tpdf(vec2(p));
 return clamp(dot(coeff,c)+offset+d,0.,1.);
}
void main(){
 int w=textureSize(rgb,0).x;
 int h=textureSize(rgb,0).y;
 ivec2 p=ivec2(gl_FragCoord.xy);
 int idx=p.x*4+p.y*w;
 bool y=idx<w*h;bool u=idx<5*w*h/4;
 vec3 coeff=y?vec3(.2126,.7152,.0722)*219./255.:(u?vec3(-.114572,-.385428,.5):vec3(.5,-.454153,-.045847))*224./255.;
 float k=y?16./255.:128./255.;
 int len=y?w:w/2;
 int base=idx-(y?0:(u?w*h:5*w*h/4));
 ivec2 src=ivec2(base%len,base/len);
 outColor=vec4(val(src,coeff,k,!y),val(src+ivec2(1,0),coeff,k,!y),val(src+ivec2(2,0),coeff,k,!y),val(src+ivec2(3,0),coeff,k,!y));
}
