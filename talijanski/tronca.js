// Stvara skraćene (tronche) oblike iz opće baze prema pravilu troncamenta:
// završno -E iza jednog L, N ili R kojem prethodi samoglasnik (amore → amor, cane → can, vedere → veder),
// plus kratki popis provjerenih oblika na -O. Ženske množine (lune, buone) se ne skraćuju.
// Pokreni: node talijanski/tronca.js > talijanski/opce/90-tronche.txt
const S=require('./slozi.js');
const g=S.approved(),have=new Set(g.map(w=>w.a)),out=[];
const O_OK={BUONO:'BUON',QUELLO:'QUEL',BELLO:'BEL',NESSUNO:'NESSUN',ALCUNO:'ALCUN',CIASCUNO:'CIASCUN',PIANO:'PIAN',SIGNORE:'SIGNOR',FRATE:'FRA',SANTO:'SAN',GRANDE:'GRAN',QUALE:'QUAL',TALE:'TAL',UOMO:'UOM',ORA:'OR',SUORA:'SUOR'};
const NO=new Set(['APRIL','ETTOR','IREN','VENER','ERCOL','UDIN','TEVER','LIGUR','CIL','TRATTOR','CELLULAR','BAUL','OPAL','BIL','GEN','REN','IGIEN','EDIL','ORAL','OVAL','ESIL','MOL','CRATER','FORZIER','VIAL','POLVER','TEPOR','MOTOR','VIGIL','BENESSER','UTENSIL','CORTIL','GIRASOL','LEAL','ETER','AER']);
const clueOf=w=>w.a.charAt(0)+w.a.slice(1).toLowerCase();
for(const w of g){const a=w.a;let t=null;
  if(O_OK[a])t=O_OK[a];
  else if(a.length>=4&&a.length<=9&&/[AEIOU][LNR]E$/.test(a)&&!/(ONE|INE|ALE)$/.test(a.length>5?a:'')&&!have.has(a.slice(0,-1)+'A'))t=a.slice(0,-1);
  if(!t||t.length<3||have.has(t)||NO.has(t))continue;have.add(t);
  out.push(`${t}|${clueOf(w)}, troncato|${w.lv=='L'?'S':'T'}`);
}
console.log('# Forme tronche generate da tronca.js (troncamento: -E dopo vocale + L/N/R, più eccezioni note)\n'+out.join('\n'));
console.error('tronche:',out.length);
