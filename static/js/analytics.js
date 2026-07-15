fetch('/api/analytics/overview').then(r=>r.json()).then(d=>{
 const make=(id,type,rows,colors)=>new Chart(document.getElementById(id),{type,data:{labels:rows.map(x=>x.label),datasets:[{data:rows.map(x=>x.value),backgroundColor:colors,borderRadius:7}]},options:{plugins:{legend:{position:'bottom'}},scales:type==='bar'?{y:{beginAtZero:true,ticks:{precision:0}}}:{}}});
 make('dept','bar',d.department,'#246bfe'); make('status','doughnut',d.status,['#246bfe','#38b66b','#ef6262']); make('risk','pie',d.risk,['#41b883','#f1b847','#ef6262']);
});
