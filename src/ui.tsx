import {useEffect,useLayoutEffect,useRef,useState,type ReactNode} from 'react';
import {works,type Work} from './data';
export const img=(n:string)=>`img/${n}.webp`;
export const p2=(n:number)=>String(n).padStart(2,'0');
export const still=matchMedia('(prefers-reduced-motion:reduce)').matches;
export const cx=(...a:(string|false|undefined)[])=>a.filter(Boolean).join(' ');
export const indexOf=(w:Work)=>works.indexOf(w)+1;
/** Calls fn on every frame in which the page has scrolled or resized. */
export function useScroll(fn:()=>void,deps:unknown[]=[]){useEffect(()=>{let q=0;const f=()=>{if(!q)q=requestAnimationFrame(()=>{q=0;fn()})};f();addEventListener('scroll',f,{passive:true});addEventListener('resize',f);return()=>{cancelAnimationFrame(q);removeEventListener('scroll',f);removeEventListener('resize',f)}},deps)}
export function useSeen<T extends Element>(m='0px 0px -12% 0px'){const r=useRef<T>(null),[on,set]=useState(false);useEffect(()=>{const e=r.current;if(!e)return;const o=new IntersectionObserver(x=>{if(x[0].isIntersecting){set(true);o.disconnect()}},{rootMargin:m});o.observe(e);return()=>o.disconnect()},[]);return[r,on] as const}
export function Rv({children,className,as:T='div',...p}:{children:ReactNode;className?:string;as?:any;[k:string]:any}){const[r,on]=useSeen<HTMLElement>();return<T ref={r} className={cx('rv',on&&'on',className)} {...p}>{children}</T>}
/** Section label: name, rule that draws itself, small line, number. */
export function Sec({a,b,n}:{a:string;b:string;n:number}){const[r,on]=useSeen<HTMLDivElement>();return<div ref={r} className="sec mono"><span>{a}</span><div className="rule" style={{transform:`scaleX(${on?1:0})`}}/><span className="s">{b}</span><div className="n">({p2(n)})</div></div>}
/** Digits that roll like a counter. */
export function Roll({n}:{n:number}){return<span className="roll"><span className="sr">{n}</span>{p2(n).split('').map((d,i)=><span key={i} aria-hidden="true"><span style={{transform:`translateY(${-10*+d}%)`}}>{'0123456789'.split('').map(x=><b key={x}>{x}</b>)}</span></span>)}</span>}
export const Swap=({k,children}:{k:string|number;children:ReactNode})=><span className="swap"><span key={k}>{children}</span></span>;
/** Picture that changes tile by tile, each tile opening from the top or the bottom. */
const C=8,R=3;
export function Stage({src,alt,children}:{src:string;alt:string;children?:ReactNode}){
 const[base,setBase]=useState(src),[next,setNext]=useState<{s:string;t:{d:number;u:boolean}[]}|null>(null);
 useEffect(()=>{if(src===base&&!next)return;if(still){setBase(src);return}let live=true,t=0;const i=new Image();i.src=img(src);
  const go=()=>{if(!live)return;setNext({s:src,t:Array.from({length:C*R},()=>({d:Math.random()*.6,u:Math.random()>.5}))});t=window.setTimeout(()=>{if(live){setBase(src);setNext(null)}},1350)};
  i.decode().then(go,go);return()=>{live=false;clearTimeout(t)}},[src]);
 return<div className={cx("stage",!!next&&"sw")}><img src={img(base)} alt={alt}/>{next&&<div className="tiles" key={next.s} aria-hidden="true">{next.t.map((t,i)=>{const c=i%C,r=(i/C)|0;return<i key={i} className={t.u?'u':''} style={{left:`${c*100/C}%`,top:`${r*100/R}%`,animationDelay:t.d+'s'}}><img src={img(next.s)} alt="" style={{left:`${-c*100}%`,top:`${-r*100}%`}}/></i>})}</div>}{children}</div>}
export const Pal=({w}:{w:Work})=><div className="pal" aria-hidden="true">{w.pal.map(([c,n],i)=><i key={i} style={{background:c,flexGrow:n}}/>)}</div>;
/** Orion, drawn from right ascension and declination. */
export const sx=(ra:number)=>547.289-(ra-5.2)*622.97,sy=(d:number)=>454.876-d*36.938;
export const raS=(r:number)=>`${p2(Math.floor(r))}h ${p2(Math.floor(r%1*60))}m`,decS=(d:number)=>`${d<0?'−':'+'}${p2(Math.floor(Math.abs(d)))}° ${p2(Math.floor(Math.abs(d)%1*60))}′`;
export const rad=(m:number)=>Math.max(2.6,6.6-1.35*m);
export const useFocus=(ref:{current:HTMLElement|null},on:boolean)=>useEffect(()=>{if(!on)return;const back=document.activeElement as HTMLElement;const e=ref.current!;(e.querySelector('button,a,video') as HTMLElement)?.focus({preventScroll:true});document.documentElement.classList.add('lock');
 const k=(v:KeyboardEvent)=>{if(v.key!=='Tab')return;const f=[...e.querySelectorAll<HTMLElement>('button,a[href],video,iframe')].filter(x=>x.offsetParent);if(!f.length)return;const a=f[0],z=f[f.length-1];if(v.shiftKey&&document.activeElement===a){v.preventDefault();z.focus()}else if(!v.shiftKey&&document.activeElement===z){v.preventDefault();a.focus()}};
 addEventListener('keydown',k);return()=>{removeEventListener('keydown',k);document.documentElement.classList.remove('lock');back?.focus?.({preventScroll:true})}},[on]);
/** Dark full-screen viewer for films and posters. */
export function Viewer({children,label,left,right,onClose,step}:{children:ReactNode;label:string;left:ReactNode;right:ReactNode;onClose:()=>void;step?:(d:number)=>void}){const r=useRef<HTMLDivElement>(null);useFocus(r,true);
 useEffect(()=>{const k=(e:KeyboardEvent)=>{if(e.key==='Escape'){e.stopImmediatePropagation();onClose()}else if(step&&e.key==='ArrowRight')step(1);else if(step&&e.key==='ArrowLeft')step(-1)};addEventListener('keydown',k,true);return()=>removeEventListener('keydown',k,true)});
 return<div className="viewer" role="dialog" aria-modal="true" aria-label={label} ref={r}><div className="vt mono"><span>{label}</span><button onClick={onClose}>(Esc) Close</button></div><div className="vs">{children}</div><div className="vb"><div>{left}</div><div className="vr">{right}{step&&<><button aria-label="Previous" onClick={()=>step(-1)}>←</button><button aria-label="Next" onClick={()=>step(1)}>→</button></>}</div></div></div>}
export function Film({w,onClose,src}:{w:Work;onClose:()=>void;src?:string}){const f=src??w.v;
 return<Viewer label={src?`${w.t}, how it was built`:w.t} onClose={onClose} left={<span className="mono">{src?'Breakdown':w.part}</span>} right={<span className="mono">{w.tools}</span>}>{f?<video src={f} poster={img(w.img)} controls autoPlay playsInline loop={!!src||/excerpt/i.test(w.more.join())}/>:<iframe title={w.t} src={`https://www.youtube-nocookie.com/embed/${w.yt}?autoplay=1&rel=0${w.end?`&end=${w.end}`:''}`} allow="autoplay; encrypted-media; fullscreen; picture-in-picture" allowFullScreen/>}</Viewer>}
export const Go=({href,children}:{href:string;children:ReactNode})=><a className="btn" href={href}>{children}<span aria-hidden="true">→</span></a>;
/** Sets a font size so a word fills the height (or width) of its box. */
export function useFit(run:()=>void){useLayoutEffect(()=>{run();document.fonts?.ready.then(run);addEventListener('resize',run);return()=>removeEventListener('resize',run)},[])}
