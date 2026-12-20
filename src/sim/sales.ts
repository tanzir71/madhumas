// From reference/missions/market.js
import {arotCalls,deskCall,push,sellOn,type Call} from '../jobs/market'
import {variety,type Lot} from '../jobs/orchard'
import {act} from '../jobs/run'
import {HAAT} from '../tuning'
import {type Run,weight,tell} from './picking'
export function openRow(r:Run,key:string){
 const lot=r.cargo[0]
 if(!lot)return false
 const v=lot.variety,day=r.day
 if((lot.early||day<variety(v).from)&&!lot.permit){tell(r,'This variety opens later');return false}
 const d=Math.max(day,variety(v).from)
 const id=[key,v,day,Math.floor(r.hour)].join('-')
 if(r.marketKey!==id){
 r.marketKey=id;r.marketIndex=0;r.calls=arotCalls(r,key,d,r.hour,v)
 const desk=deskCall(r,key,d,r.hour,v)
 if(desk)r.calls.push({...desk,name:'Kg desk',perKg:+(desk.price/40-desk.fee).toFixed(2)})
 r.cool=[];r.pushed=[]
 }
 return r.calls.length>0
}
export function bargain(r:Run,key:string,kind:string){
 const i=r.marketIndex,c=r.calls[i]
 if(c.fee||r.pushed[i]||r.cool[i]>r.elapsed)return
 const better=push(r,c,kind,r.name[key]||0,r.year.key==='bumper'?1:0,r.marketKey+i+kind)
 r.pushed[i]=true
 if(better)r.calls[i]=better
 else r.cool[i]=r.elapsed+HAAT.push.coolS
}
export const loadOf=(r:Run)=>r.cargo.filter(l=>l.variety===r.cargo[0]?.variety)
export function sell(r:Run,key:string){
 const lots=loadOf(r),kg=weight(lots),call=r.calls[r.marketIndex]
 if(!kg||r.cool[r.marketIndex]>r.elapsed||lots.some(l=>l.early&&!l.permit))return
 if(call.fee&&r.queueS===0){r.queueS=HAAT.desk.queueS;return}
 const amount=lots.reduce((a,l)=>a+sellOn(l,call),0),dhalta=kg*(call.mon-40)/call.mon
 act.sold(r,amount,kg,dhalta,key);r.cargo=r.cargo.filter(l=>!lots.includes(l));r.queueS=0
 return {amount,kg,call,dhalta,v:variety(lots[0].variety)}
}
