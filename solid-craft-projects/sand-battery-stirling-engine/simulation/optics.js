// uses the user's own mirror-field model; geometry scales, so suns are scale-free
const K=require('./kin_data.js');
const doy0=79;
function power(n,m,hour,doy,recvFrac){const c=K.config({preset:'full',mode:'point',n,m,lat:35,slope:2,dni:900,rho:.92});
 if(c.slope===undefined)c.slope=2; c.point.recvSize=recvFrac*.5; const g=K.build(c); const su=K.sun(35,doy,hour); const S=su.S||su.dir||su; 
 const sol=K.solve(g,S); return K.trace(c,g,sol,S,{});}
module.exports={power,K};
if(require.main===module){
 console.log(Object.keys(K), K.sun(35,79,12));
 for(const [n,m] of [[4,3],[6,4],[6,6],[8,8],[10,8],[10,10]]) for(const r of [1.2,1.6]){const t=power(n,m,12,79,r); console.log(n,m,'recv/mirror',r,'kW full',(t.pRecv/1e3).toFixed(1),'avg suns',t.avgSuns.toFixed(1),'peak',t.peakSuns.toFixed(0),'intercept',t.intercept.toFixed(2));}
 const day=[];for(const d of [79,172,355]){const r=[];for(let h=5;h<=19;h+=.5){let p=0;try{if(K.sun(35,d,h).alt>5)p=power(8,8,h,d,1.33).pRecv;}catch(e){} r.push([h,+(p*.09).toFixed(0)]);} day.push(r);console.log(d,JSON.stringify(r),'kWh',(r.reduce((a,b)=>a+b[1],0)*.5/1e3).toFixed(1));}
 require('fs').writeFileSync('field.json',JSON.stringify(day));
}
