// From ../sylhet/src/render/view.ts and reference/lookdev/scene.js
import {traffic} from '../sim/road'
import * as T from 'three'
import {terrain,load,person} from './terrain.js'
import {MOOD,U,C} from './look.js'
import {type MapData,type Region,dist} from '../world/map'
import {frame} from './framing'
import {VIEW,DAYS,HAND} from '../tuning'
import {type Run,under,branch} from '../sim/picking'
import {ready} from '../jobs/orchard'
import {options} from '../ui/options'
import type {Pose} from '../sim/walk'
const camera=new T.OrthographicCamera(-1,1,1,-1,1,900), scene=new T.Scene()
const renderer=new T.WebGLRenderer({canvas:document.querySelector('#world')!,antialias:true})
renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFShadowMap
const phone=matchMedia('(pointer:coarse),(max-width:900px)').matches
const M=MOOD.day,sun=new T.DirectionalLight(C(M.sun),M.sunI),sky=new T.HemisphereLight(C(M.sky),C(M.ground),M.hemiI)
sun.castShadow=true
Object.assign(sun.shadow.camera,{left:-48,right:48,top:48,bottom:-48,near:1,far:420})
sun.shadow.mapSize.setScalar(phone?VIEW.phonePx:VIEW.shadowPx)
sun.shadow.bias=-.0006;sun.shadow.normalBias=.12
scene.add(sky,sun,sun.target)
scene.background=C(M.fog);U.uFogC.value.copy(C(M.fog))
function size(){renderer.setSize(innerWidth,innerHeight)}
addEventListener('resize',size);size()
let patch:Awaited<ReturnType<typeof terrain>>,building=false,cx=0,cz=0,revision=-1
const pool=new Map<string,T.Object3D>()
const fleet=new Map<string,T.Object3D>()
async function setupFleet(){
 for(const k of ['cycle_van','motor_van','pickup','jhuri','bus','rickshaw','truck_mango']){
 if(!pool.has(k))pool.set(k,await load(k))
 }
}
function vehicleAt(name:string,id:string,x:number,z:number,ry:number,w:Region){
 const key=name+id
 let car=fleet.get(key)
 if(!car){car=pool.get(name)!.clone(true);fleet.set(key,car);scene.add(car)}
 car.visible=true
 const road=w.road(x,z)[0]<=0
 car.position.set(x,(road?Math.max(w.height(x,z),1.5)+.32:w.height(x,z))+(name==='jhuri'?1.1:0),z)
 car.rotation.y=ry
}
let model:T.Object3D,pole:T.Object3D,fruit:T.Object3D
let focus={x:0,z:0,height:1},view:number=VIEW.walkM,refreshS=0,ax=0,az=0,cy=0
export let region:Region
export async function refresh(map:MapData,r:Run){
 if(building)return
 building=true
 const {x,z}=r.pose,rev=r.revision,phase=DAYS[r.day].phase
 const stages=Object.fromEntries(r.trees.map(t=>[t.id,!t.crop?'bare':t.bagged?'bags':phase==='bloom'?'bloom':ready(t,r.day,r.permit)?'ripe':'fruit']))
 const S={x,z,view:VIEW.patchM,mood:'day',phase,stages,fallback:phase==='bloom'?'bloom':'fruit',people:[{}],props:[['sort_tarp',r.tarpAt.x-x,r.tarpAt.z-z,30],['jhuri',r.tarpAt.x+2-x,r.tarpAt.z+1-z],['jhuri_empty',r.tarpAt.x-2-x,r.tarpAt.z-z]]}
 const next=await terrain(map,S)
 if(patch){scene.remove(patch.scene);patch.dispose()}
 patch=next;cx=x;cz=z;revision=rev;region=next.w as unknown as Region;scene.add(next.scene)
 refreshS=0;building=false
}
export async function startView(map:MapData,r:Run){
 if(model)scene.remove(model)
 model=await person({who:r.who==='man'?'farmer_man':'farmer_woman'})
 pole=(await load('kota')).clone(true);pole.rotation.x=Math.PI
 model.getObjectByName('hand_r')!.add(pole)
 if(!fruit){fruit=(await load('mango_fall')).clone(true);scene.add(fruit)}
 scene.add(model)
 await refresh(map,r);void setupFleet();cy=region.height(r.pose.x,r.pose.z)
}
export function draw(map:MapData,r:Run,prev:Pose,alpha:number,dt:number,cover:boolean){
 const p=r.pose,x=prev.x+(p.x-prev.x)*alpha,z=prev.z+(p.z-prev.z)*alpha,w=region
 if(!building&&(Math.hypot(x-cx,z-cz)>VIEW.rebuildM||revision!==r.revision))void refresh(map,r)
 const driving=p.on!=='foot',t=under(r),aim=!driving&&!!t&&ready(t,r.day,r.permit)&&r.speed<.2
 const aspect=innerWidth/innerHeight,desired=driving?VIEW.roadM:cover?VIEW.walkM:aim?VIEW.kotaM:VIEW.walkM
 const y=Math.max(w.height(x,z),w.edge(x,z)>0?0:-10)+(w.road(x,z)[0]<0?.34:0)
 for(const m of fleet.values())m.visible=false
 const name=({cycle:'cycle_van',van:'motor_van',pickup:'pickup'} as Record<string,string>)[r.gear.vehicle]
 if(pool.has(name)){
 vehicleAt(name,'mine',driving?x:r.van.x,driving?z:r.van.z,r.vanAngle,w)
 if(pool.has('jhuri')&&r.cargo.length)vehicleAt('jhuri','cargo',r.van.x-Math.sin(r.vanAngle)*.7,r.van.z-Math.cos(r.vanAngle)*.7,r.vanAngle,w)
 }
 for(let i=0;i<traffic.length;i++){const c=traffic[i];if(c.model&&pool.has(c.model)&&dist(c,p)<75)vehicleAt(c.model,String(i),c.x,c.z,c.ry,w)}
 model.position.set(x,y+(driving?.08:0),z)
 model.getObjectByName('lower_sit')!.visible=driving
 for(const k of ['leg_l','leg_r','lower_stand']){const n=model.getObjectByName(k);if(n)n.visible=!driving}
 model.rotation.y=aim?Math.atan2(t.x-x,t.z-z)+r.aim:p.ry
 pole.visible=aim
 const a=r.speed>.05?Math.sin(r.stride)*.44:0,hit=Math.max(0,r.pullS/HAND.delayS)
 model.getObjectByName('leg_l')!.rotation.x=a
 model.getObjectByName('leg_r')!.rotation.x=-a
 model.getObjectByName('arm_l')!.rotation.x=aim?-2.62+hit:-a
 model.getObjectByName('arm_r')!.rotation.x=aim?-2.79+hit:a
 fruit.visible=aim
 if(aim){
 const dy=options.motion?0:(branch(r).tick-6)*.14
 fruit.position.set(x+Math.sin(model.rotation.y)*1.8+dy,y+5.5-hit*3,z+Math.cos(model.rotation.y)*1.8-dy)
 fruit.scale.setScalar(2)
 }
 if((refreshS-=dt)<=0){focus=frame(w,driving?'van':'foot',p,desired,aspect);refreshS=.2}
 const blend=options.motion?1:Math.min(1,dt/VIEW.leanS)
 view+=(desired*focus.height-view)*blend
 ax+=((cover?-6:focus.x)-ax)*blend;az+=((cover?6:focus.z)-az)*blend;cy+=(y+(aim?1.6:0)-cy)*blend
 const h=view/2
 Object.assign(camera,{left:-h*aspect,right:h*aspect,top:h,bottom:-h})
 camera.position.set(x+ax+208,cy+208,z+az+208);camera.lookAt(x+ax,cy,z+az);camera.updateProjectionMatrix()
 U.uFocus.value.set(x,0,z);U.uFog.value.set(view*1.7,view*3);U.uTime.value+=dt
 const unit=96/sun.shadow.mapSize.x
 sun.target.position.set(Math.round(x/unit)*unit,0,Math.round(z/unit)*unit)
 sun.position.set(M.dir[0]*160,M.dir[1]*160,M.dir[2]*160).add(sun.target.position)
 patch.update(x,z,view,aspect,phone||options.low)
 renderer.render(scene,camera)
}
