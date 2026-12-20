// From reference/ui/screens.js and ../sylhet/src/ui/screens.ts
import * as P from './parts.js'
import {GAME} from './game.js'
import {icon,C,bangla} from './pixel.js'
import {button,notice,mini,way} from './hud'
import {element,pads,commitPads,clearInput} from './input'
import {type Run,under,weight,branch} from '../sim/picking'
import {variety,ready} from '../jobs/orchard'
import {DAYS,KOTA,FRUIT} from '../tuning'
import {dist,type Region} from '../world/map'
export function cover(){
 clearInput()
 element('menu').innerHTML='<img class="shade px" src="./img/dither.png" alt=""><div class="cover col"><div class="must">'+bangla(GAME.native,20,3)+'</div><h1>'+P.logo(innerWidth<560?4:7)+'</h1>'+P.title('Mango season in Rajshahi')+P.btn('Pick at Puthia','mustard','play','new')+P.body('30 May · Khirsapat opens today','mut')+'</div><div class="credit mut">'+GAME.credit+'</div>'
}
export function pause(){
 clearInput()
 element('menu').innerHTML='<article class="p-ink pauseCard">'+P.title('Puthia · 30 May')+P.body('Walk with WASD or the arrows. Hold Shift to run.')+P.body('Pull with F at rest. Empty with E. Let the sap drain.')+button('play','Keep playing','mustard')+button('quit','Back to title')+'</article>'
}
export function hud(r:Run,w:Region){
 const p=r.pose,t=under(r),net=r.netCount,kg=weight(r.lots),full=kg+weight(r.net)+weight(r.tarp)>=FRUIT.jhuriKg-.05
 const next=r.trees.filter(x=>ready(x,r.day,r.permit)).sort((a,b)=>dist(a,p)-dist(b,p))[0]
 const aim=t&&ready(t,r.day,r.permit)&&r.speed<.2&&!full&&!r.emptyS&&net<KOTA.netCap
 const b=branch(r)
 const hint=r.emptyS>0?'Emptying…':net===KOTA.netCap||full&&net?'Empty the net':r.sapS>0?'Sap drains in '+Math.ceil(r.sapS)+' s':full?'Jhuri full':aim?'Pull when the branch rests':'Walk to a ripe tree'
 const act=aim?'Pull':net?'Empty':'Run'
 const sway=aim?'<div class="p-ink row g8" id="sway">'+icon('kota',24,C.mint)+'<span class="row" style="gap:2px">'+Array.from({length:13},(_,i)=>'<i class="'+(i===b.tick?'tick':i>=5&&i<=7?'good':'')+'"></i>').join('')+'</span>'+P.body(b.rest?'Rest · F':'Wait',b.rest?'must':'mut')+'</div>':''
 const goal=next||r.tarpAt
 const grade=(g:string)=>Math.round(weight(r.lots.filter(l=>l.grade===g)))
 const note=kg?'A '+grade('A')+' · B '+grade('B')+' · C '+grade('C'):'Stem down on the tarp'
 const place=w.near
 const actions=aim?[['F','Pull'],...(net?[['E','Empty']]:[]),['WASD','Walk']]:[['WASD','Walk'],['Shift','Run'],...(net?[['E','Empty']]:r.tarp.length?[['E','Pack early']]:[])]
 pads(...(aim&&net?[['e','Empty']]:[]),[aim?'f':net?'e':'shift',act]);commitPads()
 element('hud').innerHTML=P.place(place.en,DAYS[r.day].date+' · 07:00',place.bn)+P.score(r.score,r.streak.toFixed(1))+
 P.task(icon('mango'),t?variety(t.variety).en:'Your trees',hint,[net+' of 4',net/4])+
 P.state({meters:[1],v:kg.toFixed(1),unit:'kg in the jhuri',note,gauge:['basket',kg/100,C.mint]})+
 P.keys(actions)+mini(p,w,goal)+sway+notice(r.toastS>0?r.toast:!aim&&!full?way(p,goal):'')+'<span class="pause">'+button('escape','II')+'</span>'
}
