const fs=require('fs');const G=require('../stranica/gen.js');
// opce/*.txt: ODGOVOR|pitanje|L/S/T (osnovno pitanje i težina riječi)
// opce/pitanja/*.txt: ODGOVOR|srednje pitanje|teško pitanje (teža pitanja za iste riječi)
function load(){const m=new Map(),d=__dirname+'/opce';
 for(const f of fs.readdirSync(d).sort()){if(!f.endsWith('.txt'))continue;for(const l of fs.readFileSync(d+'/'+f,'utf8').split('\n')){if(!l.trim()||l.startsWith('#'))continue;const [a,q,lv]=l.split('|');if(!q)continue;m.set(a,{a,q,lv})}}
 const pd=d+'/pitanja';if(fs.existsSync(pd))for(const f of fs.readdirSync(pd).sort()){if(!f.endsWith('.txt'))continue;for(const l of fs.readFileSync(pd+'/'+f,'utf8').split('\n')){if(!l.trim()||l.startsWith('#'))continue;const [a,S,T]=l.split('|');const e=m.get(a);if(e)e.qs={S:S&&S.trim(),T:T&&T.trim()}}}
 return m}
// pitanje prema težini križaljke: opca = lagana, teska = srednja, strucna = teška
function clue(e,d){if(!e.qs||d=='opca')return e.q;return d=='teska'?(e.qs.S||e.q):(e.qs.T||e.qs.S||e.q)}
module.exports={load,clue};
