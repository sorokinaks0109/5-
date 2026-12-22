const fs=require('fs');const s=fs.readFileSync('praktika.js','utf8');
const g=n=>{const i=s.search(new RegExp('(const|let) '+n+'=\\['));let j=s.indexOf('[',i),d=0,k=j,q=0;for(;;k++){const c=s[k];if(c==="'")q^=1;if(!q){if(c==='[')d++;if(c===']'&&!--d)break}}return eval(s.slice(j,k+1))};
console.log(JSON.stringify({V:g('V'),S:g('S'),QS:g('QS'),AN:g('AN'),PL:g('PL'),PQ:g('PQ'),SIX:g('SIX'),ST:g('ST')}))
