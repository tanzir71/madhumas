// From reference/ui/screens.js and ../sylhet/src/ui/screens.ts
import {point,type MapData} from '../world/map'
import {atBoard,homeMarket,byVan,market,vehicle} from '../sim/road'
import {CARE,GEAR,HOMES,DRIVE} from '../tuning'
import {type Row} from '../jobs/run'
import {loadOf,sell} from '../sim/sales'
import {newSeed} from '../jobs/rng'
import * as P from './parts.js'
import {GAME} from './game.js'
import {icon,C,bangla} from './pixel.js'
import {button,notice,mini,way} from './hud'
import {element,pads,commitPads,clearInput} from './input'
import {type Run,under,weight,branch} from '../sim/picking'
import {variety,ready} from '../jobs/orchard'
import {DAYS,KOTA,FRUIT} from '../tuning'
import {dist,type Region} from '../world/map'
export function hud(r:Run,w:Region,map:MapData){
 const driving=r.pose.on!=="foot",p=r.pose,t=driving?undefined:under(r),net=r.netCount,kg=weight(r.lots),full=kg+weight(r.net)+weight(r.tarp)>=FRUIT.jhuriKg-.05
 const next=r.trees.filter(x=>ready(x,r.day,r.permit)).sort((a,b)=>dist(a,p)-dist(b,p))[0]
 const aim=t&&ready(t,r.day,r.permit)&&r.speed<.2&&!full&&!r.emptyS&&net<KOTA.netCap
 const b=branch(r)
 const hint=r.emptyS>0?'Emptying…':net===KOTA.netCap||full&&net?'Empty the net':r.sapS>0?'Sap drains in '+Math.ceil(r.sapS)+' s':full?'Jhuri full':aim?'Pull when the branch rests':'Walk to a ripe tree'
 const act=aim?'Pull':net?'Empty':'Run'
 const sway=aim?'<div class="p-ink row g8" id="sway">'+icon('kota',24,C.mint)+'<span class="row" style="gap:2px">'+Array.from({length:13},(_,i)=>'<i class="'+(i===b.tick?'tick':i>=5&&i<=7?'good':'')+'"></i>').join('')+'</span>'+P.body(b.rest?'Rest · F':'Wait',b.rest?'must':'mut')+'</div>':''
 const place=w.near,at=atBoard(r,place),sale=!!market(r,place)&&r.cargo.length>0
 const goal=driving?(r.cargo.length?point(homeMarket(r,map).board):next||r.tarpAt):kg||r.cargo.length&&!net?r.van:next||r.van
 const interact=sale?'Sell':driving?'Get off':byVan(r)?kg?'Load':'Ride':net?'Empty':r.tarp.length?'Pack early':''
 const task=driving?(r.cargo.length?homeMarket(r,map).en+' haat':'Orchard'):kg&&!net&&!aim?'Walk to the van':t?variety(t.variety).en:'Your trees'
 const info=r.repairS>0?'Fixing · '+Math.ceil(r.repairS)+' s':r.queueS>0?'Desk queue · '+Math.ceil(r.queueS)+' s':sale?'E · Compare ten calls':driving?way(p,goal)+' · '+(r.cruise?'Cruise':'Shift to cruise'):byVan(r)?'E · '+interact:hint
 const grade=(g:string)=>Math.round(weight(r.lots.filter(l=>l.grade===g)))
 const note=kg?'A '+grade('A')+' · B '+grade('B')+' · C '+grade('C'):'Stem down on the tarp'
 const actions=aim?[['F','Pull'],...(net?[['E','Empty']]:[]),['WASD','Walk']]:[['WASD','Walk'],['Shift','Run'],...(net?[['E','Empty']]:r.tarp.length?[['E','Pack early']]:[])]
 const active=driving?[['W S','Gas / brake'],['A D','Turn'],['E',interact]]:interact&&!aim?[['E',interact],['WASD','Walk']]:actions
 pads(...(interact?[['e',interact]]:[]),...(driving?[['shift','Cruise']]:[]),[driving?'w':aim?'f':'shift',driving?'Gas':aim?'Pull':'Run']);commitPads()
 element('hud').innerHTML=P.place(place.en,DAYS[r.day].date+' · '+clock(r.hour),place.bn)+P.score(r.score,r.streak.toFixed(1))+
 P.task(icon('mango'),task,info,driving?[weight(r.cargo).toFixed(0)+' kg',weight(r.cargo)/vehicle(r).kg]:[net+' of 4',net/4])+
 P.state({meters:[r.needs.strength,...(r.gear.vehicle==='cycle'?[]:[r.needs.diesel/CARE.dieselL]),r.needs.wear],v:driving?Math.round(Math.abs(r.speed)*3.6):kg.toFixed(1),unit:driving?'km/h':'kg in the jhuri',note:driving?'Tk '+r.money:note,gauge:['basket',driving?weight(r.cargo)/vehicle(r).kg:kg/100,C.mint]})+
 P.keys(active)+mini(p,w,goal)+sway+notice(r.toastS>0?r.toast:at?'R · Tea and repairs':!aim?way(p,goal):'')+'<span class="pause">'+(at?button('r','Stall'):'')+button('escape','II')+'</span>'
}
export const clock=(h:number)=>String(Math.floor(h)%24).padStart(2,'0')+':'+String(Math.floor(h*60)%60).padStart(2,'0')
export const tk=(n:number)=>'Tk '+n.toLocaleString('en-IN')
export const big=(s:string)=>'<div class="t-head">'+s+'</div>'
export const wrap=(s:string)=>'<div class="wrap">'+s+'</div>'
export function card(s:string,theme='paper',cls=''){
 clearInput();element('menu').innerHTML='<article class="p-'+theme+' '+cls+'">'+s+'</article>'
}
export function cover(saved:Run|null,persistent:boolean){
 clearInput()
 const main=saved?P.btn('Resume','mustard','play','resume')+P.body(saved.home+' · '+DAYS[saved.day].date+' · Season '+saved.season,'mut'):''
 element('menu').innerHTML='<img class="shade px" src="./img/dither.png" alt=""><div class="cover col"><div class="must">'+bangla(GAME.native,20,3)+'</div><h1>'+P.logo(innerWidth<560?4:7)+'</h1>'+P.title('Mango season in Rajshahi')+'<div class="col g4">'+main+button('new','New run',saved?'ink':'mustard')+button('runs','Past runs and saves')+'</div>'+(persistent?'':P.body('Storage blocked · cannot save here','red'))+'</div><div class="credit mut">'+GAME.credit+'</div>'
}
export const choice={who:'man',home:'puthia',seed:newSeed(),gentle:true,pickers:true}
export function setup(map:MapData){
 const c=choice
 card(big('New run')+wrap(['man','woman'].map(w=>button(w,P.spr('face_farmer_'+w,32,30)+P.title(w==='man'?'Man':'Woman'),w===c.who?'mint':'ink')).join(''))+
 P.title('Home orchard')+Object.entries(HOMES).map(([key,h])=>{const p=map.place(key);return P.panel(c.home===key?'pick':'line',[3,8],'<span class="col">'+P.title(p.en+' · '+map.place(h.haat).en+' haat')+P.body(h.note)+'</span>','row g12','','home-'+key)}).join('')+
 wrap(button('gentle',c.gentle?'Gentle year':'Random year')+button('visits',c.pickers?'Night watch on':'Quiet nights'))+
 wrap('<label>Seed <input maxlength="32" id="seed" value="'+c.seed+'"></label>'+button('random','Shuffle'))+
 wrap(button('start','Start at the orchard','mustard')+button('back','Back')))
}
export function pause(r:Run){
 card(big('Paused')+P.title(tk(r.money)+' · '+r.home)+P.body('WASD to move · Shift to run or cruise')+P.body('F to pull · E to empty, load, ride or sell')+button('play','Keep playing','mustard')+
 button('check','Gate check '+(r.check?'on':'off'))+button('visits',r.pickers?'Night watch on':'Quiet nights')+
 button('runs','Saves')+button('quit','Save and quit')+button('end','End run'),'ink','pauseCard')
}
export function history(rows:Row[],report=''){
 card(big('Past runs')+(rows.length?rows.map((a,i)=>P.panel('line',[2,6],P.title(a.score+' · '+a.home)+P.body(a.jobs+' jobs · '+Math.round(a.kgSold)+' kg')+button('replay-'+i,'Replay'),'wrap')).join(''):P.body('Finish a run to keep its score here.'))+
 P.body('Exports include the current run. Import adds past results only.')+P.body('Safari may clear saves after seven days away.')+P.body(report,'teal')+wrap(button('backup','Export')+button('restore','Import')+button('back','Back','mustard')))
}
export function result(a:Row){
 card(big('Run ended')+P.logo(4)+'<div class="t-hero">'+a.score+'</div>'+P.title(a.home+' · Season '+a.seasons)+P.body(a.jobs+' jobs · '+Math.round(a.kgSold)+' kg sold · '+a.dhaltaKg+' kg dhalta')+P.body('Seed '+a.seed)+wrap(button('quit','Title','mustard')+button('backup','Export')),'ink')
}
export function stall(r:Run){
 card(big('Tea stall · '+tk(r.money))+P.body('Strength '+Math.round(100*r.needs.strength)+'% · Van '+Math.round(100*r.needs.wear)+'%')+wrap(button('tea','Tea '+tk(CARE.tea))+button('meal','Meal '+tk(CARE.meal))+button('fix','Repair '+tk(DRIVE.repairTk)))+
 (r.gear.vehicle!=='cycle'?button('fuel','Diesel 1 L · '+tk(CARE.dieselTk)):button('motor','Motor van · '+tk(GEAR.van.price)))+button('play','Back','mustard'))
}
export function row(r:Run){
 const best=Math.max(...r.calls.slice(0,10).map(c=>c.perKg)),i=r.marketIndex,c=r.calls[i]
 card(big('The arot row')+P.body(variety(r.cargo[0].variety).en+' · '+weight(loadOf(r)).toFixed(1)+' kg · grade B rates')+
 '<div class="calls">'+r.calls.map((a,j)=>'<button data-act="call-'+j+'" class="t-body p-'+(j===i?'pick':'line')+'"><span>'+a.name+'</span><span>'+tk(a.price)+'</span><span class="'+(a.mon>=48?'red':'')+'">'+a.mon+' kg</span><span class="teal">'+tk(a.perKg)+'/kg '+(a.perKg===best?'Best':'')+'</span></button>').join('')+'</div>'+
 P.body(c.fee?'Desk fee Tk 1.50/kg included · 25 seconds':r.cool[i]>r.elapsed?'Try another buyer or return in '+Math.ceil(r.cool[i]-r.elapsed)+' s':r.pushed[i]?'New offer accepted':'Push once for a smaller maund or a higher price.')+
 wrap((r.cool[i]>r.elapsed?'':button('sell','F · Sell','mustard'))+(c.fee||r.pushed[i]?'':button('push','P · 2 kg less')+button('more','Tk 50 more'))+button('play','Leave')))
}
export function slip(r:Run,s:NonNullable<ReturnType<typeof sell>>){
 card(big('Weigh slip')+wrap(P.title(s.v.en)+bangla(s.v.bn,16))+P.rule+P.row('Weight',s.kg.toFixed(1)+' kg')+P.row('Dhalta',s.dhalta.toFixed(1)+' kg')+P.row('After grades',tk(s.amount)+' · '+tk(+(s.amount/s.kg).toFixed(2))+'/kg')+P.rule+P.row('In your pocket',tk(r.money))+button('play','Done','mustard'))
}
