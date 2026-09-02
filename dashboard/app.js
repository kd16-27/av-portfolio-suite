const devices=[
 {name:'Core Switch',role:'AV network',ip:'10.20.10.2',vlan:10,status:'online',latency:2},
 {name:'Encoder 01',role:'BYOD video TX',ip:'10.20.20.21',vlan:20,status:'online',latency:4},
 {name:'Decoder 01',role:'Display A RX',ip:'10.20.20.31',vlan:20,status:'online',latency:5},
 {name:'Decoder 02',role:'Display B RX',ip:'10.20.20.32',vlan:20,status:'online',latency:5},
 {name:'Audio DSP',role:'AEC / mixing',ip:'10.20.30.10',vlan:30,status:'online',latency:3},
 {name:'Camera 01',role:'Presenter tracking',ip:'10.20.20.41',vlan:20,status:'online',latency:8},
 {name:'Touch Panel',role:'Room control',ip:'10.20.10.20',vlan:10,status:'online',latency:6}
];
const events=['Dashboard initialized with simulated telemetry','All critical signal-path devices responded'];
const incidents=[];
function render(){
 const online=devices.filter(d=>d.status==='online').length, warnings=devices.filter(d=>d.status==='warning').length, avg=Math.round(devices.reduce((a,d)=>a+d.latency,0)/devices.length);
 document.querySelector('#metrics').innerHTML=[['System health',Math.round((online/devices.length)*100)+'%'],['Devices online',`${online}/${devices.length}`],['Warnings',warnings],['Average latency',avg+' ms']].map(x=>`<article class="metric"><span>${x[0]}</span><strong>${x[1]}</strong></article>`).join('');
 document.querySelector('#devices').innerHTML=devices.map(d=>`<tr><td><strong>${d.name}</strong></td><td>${d.role}</td><td>${d.ip}</td><td>${d.vlan}</td><td>${d.latency} ms</td><td><span class="badge ${d.status}">${d.status}</span></td></tr>`).join('');
 document.querySelector('#signalPath').innerHTML=['BYOD','Encoder','Switch','Decoder','Display'].map((n,i)=>`<span class="node">${n}</span>${i<4?'<span class="arrow">→</span>':''}`).join('');
 document.querySelector('#incidents').innerHTML=incidents.length?incidents.map(i=>`<div class="incident"><strong>${i.title}</strong><span>${i.detail}</span></div>`).join(''):'<p>No open incidents.</p>';
 document.querySelector('#events').innerHTML=events.slice(-6).reverse().map(e=>`<li>${new Date().toISOString().slice(11,19)} — ${e}</li>`).join('');
}
document.querySelector('#inject').onclick=()=>{const d=devices[2];if(d.status==='online'){d.status='warning';d.latency=148;incidents.push({title:'INC-001 · High decoder latency',detail:'Check switch-port errors, multicast configuration, and link utilization.'});events.push('Fault injected: Decoder 01 latency threshold exceeded')}else{d.status='online';d.latency=5;incidents.length=0;events.push('Fault cleared: Decoder 01 returned to baseline')}render()};
setInterval(()=>{document.querySelector('#clock').textContent=new Date().toISOString().slice(11,19);devices.filter(d=>d.status==='online').forEach(d=>d.latency=Math.max(1,d.latency+Math.floor(Math.random()*3)-1));render()},5000);render();

