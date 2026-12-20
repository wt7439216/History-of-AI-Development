#version 330
in vec4 box,data,color,tex;
out vec2 coord;
flat out vec2 size;
flat out vec4 shape,ink;
out vec2 sampleAt;
uniform float px;
void main(){
 vec2 q=vec2((gl_VertexID&1)*2-1,((gl_VertexID>>1)&1)*2-1);
 shape=data;ink=color;vec2 v;
 if(data.x<.5){
  vec2 dp=box.zw-box.xy;
  float len=length(dp);
  vec2 dir=len<.0001?vec2(1.,0.):dp/len;
  size=vec2(len*.5,data.y*.5);
  coord=q*(size+vec2(size.y,0.)+px+data.z);
  v=(box.xy+box.zw)*.5+mat2(dir,vec2(-dir.y,dir.x))*coord;
 }else{
  size=box.zw;
  coord=q*(size+(data.x<3.5?(px+data.y):0.));
  float a=data.w;
  v=box.xy+mat2(cos(a),sin(a),-sin(a),cos(a))*coord;
 }
 sampleAt=tex.xy+(q*.5+.5)*tex.zw;
 gl_Position=vec4(v/vec2(960,540)-1.,0.,1.);
}
