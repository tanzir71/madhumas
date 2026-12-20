// From ../sylhet/src/main.ts
import './ui/style.css'
import {Timer} from 'three'
import {panelCss} from './ui/pixel.js'
import {axis,controls,held,tapped,pressed,element,pollPad,stickRun,clearInput} from './ui/input'
import {cover,hud,pause} from './ui/screens'
import {loadMap} from './world/map'
import {startView,region,draw} from './render/view'
import {walk} from './sim/walk'
import {begin,stepPick,under} from './sim/picking'
import {MOVE} from './tuning'
const style=document.createElement('style');style.textContent=panelCss();document.head.append(style)
const map=await loadMap()
let r=begin(map.place('puthia')),prev={...r.pose},screen='title'
await Promise.all([startView(map,r),document.fonts.load('700 18px "Anek Bangla"')])
function play(){screen='play';element('menu').innerHTML='';clearInput();hud(r,region)}
function action(k:string){
 if(k==='new'||k==='play'||k==='escape'&&screen==='pause')play()
 else if(k==='escape'&&screen==='play'){screen='pause';pause()}
 else if(k==='quit'){screen='title';cover()}
}
controls(action)
addEventListener('pointermove',e=>{if(screen==='play'&&e.target===element('world'))r.aim=(e.clientX/innerWidth-.5)*1.3})
cover()
const timer=new Timer();timer.connect(document)
let bank=0,hudS=0
function loop(ms:number){
 timer.update(ms)
 const delta=Math.min(.15,timer.getDelta())
 pollPad(screen==='play',action)
 bank+=delta
 while(bank>=MOVE.stepS){
 bank-=MOVE.stepS
 Object.assign(prev,r.pose)
 if(screen==='play'){
 const [h,v]=axis(),dt=MOVE.stepS
 walk(r,region,h,v,held('shift')||stickRun(),dt,under(r)?MOVE.treeFactor:1,r.trees)
 stepPick(r,under(r),tapped('f'),tapped('e'),dt)
 if((hudS-=dt)<=0||pressed.size){hud(r,region);hudS=.08}
 }
 pressed.clear()
 }
 draw(map,r,prev,bank/MOVE.stepS,delta,screen==='title')
 requestAnimationFrame(loop)
}
requestAnimationFrame(loop)
