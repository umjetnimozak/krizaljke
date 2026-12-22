// Talijanske križaljke (mojekrizaljke.eu/it/): isto slaganje kao hrvatske (klasicna/gen2.js),
// ali s talijanskim riječima (talijanski/opce, talijanski/pojmovi) i bez dvoslova; naglasci se u mreži ne pišu (PERCHÉ → PERCHE).
const fs=require('fs'),path=require('path');
const G2=require('../klasicna/gen2.js');
// više crnih polja nego na hrvatskom: talijanske riječi gotovo uvijek završavaju samoglasnikom
const SIZES={mala:{N:11,ratio:+process.env.R_MALA||0.24,maxRun:7},srednja:{N:13,ratio:+process.env.R_SREDNJA||0.26,maxRun:7},velika:{N:15,ratio:+process.env.R_VELIKA||0.28,maxRun:7}};
const DIFF={opca:{lv:'LS'},teska:{lv:'LST'},strucna:{lv:'LST'}};
const BONUS={opca:{S:-1},teska:{S:1.2,T:0.8},strucna:{S:1.5,T:2}};
// o Cultura generale, f Cinema e TV, r Musica italiana, p Storia e arte, a Calcio e sport, m Cucina e vini, k Geografia d'Italia
const THEMES=['o','f','r','p','a','m','k'];
const DATA=path.join(__dirname,'../stranica/it/data');
const FREQ={L:5,S:3.5,T:2.5}; // log10 „čestotnosti” prema težini riječi (nema talijanskog popisa čestotnosti)

// velika slova, bez naglasaka, razmaka, crtica i apostrofa
const norm=s=>String(s).normalize('NFD').replace(/[\u0300-\u036f]/g,'').toUpperCase().replace(/[^A-Z]/g,'');
const tok=s=>[...s];
const BLOCK=/^(CAZZ|MINCHI|FIGA|FIGHE|STRONZ|MERD|PUTTAN|TROI|FROCI|NEGR|ZINGAR|VAFFANCUL|COGLION|CULO|TETTE|POMPIN|SCOPA[RT]|RITARDAT|MONGOL|DROGA|COCAIN|EROINA|NAZI|FASCIST|PEDOFIL|STUPR|AMMAZZ|UCCID)/;

function lines(f){return fs.readFileSync(f,'utf8').split('\n').filter(l=>l.trim()&&!l.startsWith('#'))}
function rejected(){const f=path.join(__dirname,'opce/rifiutate.lst');return new Set(fs.existsSync(f)?lines(f).map(x=>norm(x)):[])}
// opce/*.txt: RISPOSTA|definizione|L/S/T ; opce/domande/*.txt: RISPOSTA|definizione media|definizione difficile
function approved(){
  const m=new Map(),d=path.join(__dirname,'opce'),rej=rejected();
  for(const f of fs.readdirSync(d).sort())if(f.endsWith('.txt'))for(const l of lines(path.join(d,f))){
    const[a0,q,lv]=l.split('|');if(!q||!lv)continue;const a=norm(a0);if(a.length<3||rej.has(a)||BLOCK.test(a))continue;
    const L=lv.trim();if(!'LST'.includes(L))continue;m.set(a,{a,q:q.trim(),lv:L,f:10**FREQ[L]})}
  const pd=path.join(d,'domande');
  if(fs.existsSync(pd))for(const f of fs.readdirSync(pd).sort())if(f.endsWith('.txt'))for(const l of lines(path.join(pd,f))){
    const[a0,S,T]=l.split('|');const e=m.get(norm(a0));if(e)e.qs={S:S&&S.trim(),T:T&&T.trim()}}
  return [...m.values()];
}
function clue(e,d){if(!e.qs||d=='opca')return e.q;return d=='teska'?(e.qs.S||e.q):(e.qs.T||e.qs.S||e.q)}
// pojmovi tema: pojmovi/{slovo}*.txt s odjeljcima [opca] [teska] [strucna]; RISPOSTA|definizione
function themeWords(t,d){
  const out=[],seen=new Set(),dir=path.join(__dirname,'pojmovi'),rej=rejected();
  for(const th of t){let cur;
    for(const f of fs.readdirSync(dir).filter(f=>new RegExp('^'+th+'\\d*\\.txt$').test(f)).sort())
      for(const l of fs.readFileSync(path.join(dir,f),'utf8').split('\n')){
        const m=l.match(/^\[(\w+)\]/);if(m){cur=m[1];continue}
        if(cur!=d||!l.trim()||l.startsWith('#'))continue;const[a0,q]=l.split('|');const a=norm(a0);
        if(a.length<3||!q||seen.has(a)||rej.has(a)||BLOCK.test(a))continue;seen.add(a);
        out.push({a,t:tok(a),key:a,score:+process.env.TEMA_BOD||12,q:q.trim(),theme:th});
      }}
  return out;
}
function themeSets(){const T=THEMES,out=[];for(let i=0;i<T.length;i++){out.push(T[i]);for(let j=i+1;j<T.length;j++){out.push(T[i]+T[j]);for(let k=j+1;k<T.length;k++)out.push(T[i]+T[j]+T[k])}}return out}
const file=(d,s,t)=>path.join(DATA,`${d}-${s}-${t}.json`);
const readCombo=(d,s,t)=>fs.existsSync(file(d,s,t))?JSON.parse(fs.readFileSync(file(d,s,t))):[];

function make({d,s,t,seed,limit=240000,general,recent=new Set()}){
  const D=DIFF[d],S=SIZES[s];
  const th=themeWords(t,d),keys=new Set(th.map(x=>x.key)),B=BONUS[d];
  const words=general.filter(w=>!keys.has(w.a)&&D.lv.includes(w.lv)).map(w=>({a:w.a,t:tok(w.a),key:w.a,q:clue(w,d),score:Math.log10(w.f)+(B[w.lv]||0)+(w.qs&&d!='opca'?0.7:0)-(recent.has(w.a)?2:0)}));
  const rr=G2.rng(seed),idx=G2.buildIndex([...th,...words]),t0=Date.now();let res=null;
  while(!res&&Date.now()-t0<limit){const P=G2.pattern(S.N,S.ratio,S.maxRun,rr,3);if(!P)continue;res=G2.fill(P,S.N,idx,{noise:3,branch:30,nodeLimit:2000,lenPow:2},rr);if(res)res.B=P}
  if(!res)return null;
  const N=S.N,slots=res.slots,starts=new Map();let n=0;
  for(let r=0;r<N;r++)for(let c=0;c<N;c++){const k=r*N+c;if(!res.B[k]&&slots.some(x=>x.cells[0]==k))starts.set(k,++n)}
  const ws=slots.map(x=>({n:starts.get(x.cells[0]),r:(x.cells[0]/N)|0,c:x.cells[0]%N,d:x.d,a:x.word.a,q:x.word.q,theme:x.word.theme||null}))
    .sort((a,b)=>a.n-b.n||(a.d<b.d?-1:1));
  return {w:N,h:N,ms:Date.now()-t0,words:ws};
}
function check(p){
  const g=Array.from({length:p.h},()=>Array(p.w).fill(null)),seen=new Set(),set=new Set();
  for(const w of p.words){if(seen.has(w.a)||!w.q||!/^[A-Z]+$/.test(w.a))return false;seen.add(w.a);set.add(w.d+w.r+','+w.c);
    for(const[i,ch]of tok(w.a).entries()){const r=w.r+(w.d=='D'?i:0),c=w.c+(w.d=='A'?i:0);if(g[r][c]&&g[r][c]!=ch)return false;g[r][c]=ch}}
  for(const d of['A','D'])for(let r=0;r<p.h;r++)for(let c=0;c<p.w;c++){if(!g[r][c])continue;
    if(d=='A'?(c>0&&g[r][c-1]):(r>0&&g[r-1][c]))continue;let L=0;while(d=='A'?(c+L<p.w&&g[r][c+L]):(r+L<p.h&&g[r+L][c]))L++;
    if(L>=2&&!set.has(d+r+','+c))return false}
  return true;
}
function add(d,s,t,p,extra={}){
  const list=readCombo(d,s,t),v=list.length+1;
  list.push({id:`it-${d}-${s}-${t}-${v}`,v,datum:extra.datum||new Date().toISOString().slice(0,10),w:p.w,h:p.h,words:p.words.map(w=>[w.n,w.r,w.c,w.d,w.a,w.q])});
  fs.mkdirSync(DATA,{recursive:true});fs.writeFileSync(file(d,s,t),JSON.stringify(list));return v;
}
module.exports={SIZES,DIFF,THEMES,themeSets,approved,themeWords,readCombo,make,check,add,file,norm};
