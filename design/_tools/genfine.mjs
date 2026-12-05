import fs from "fs";
import {geoConicEqualArea, geoPath, geoCentroid, geoBounds} from "d3-geo";
import {feature} from "topojson-client";
import {presimplify, simplify, quantile} from "topojson-simplify";
let topo = JSON.parse(fs.readFileSync("node_modules/us-atlas/states-10m.json"));
topo = presimplify(topo);
topo = simplify(topo, quantile(topo, 0.85));
const fc = feature(topo, topo.objects.states);
const AB={"Alabama":"AL","Alaska":"AK","Arizona":"AZ","Arkansas":"AR","California":"CA","Colorado":"CO","Connecticut":"CT","Delaware":"DE","Florida":"FL","Georgia":"GA","Hawaii":"HI","Idaho":"ID","Illinois":"IL","Indiana":"IN","Iowa":"IA","Kansas":"KS","Kentucky":"KY","Louisiana":"LA","Maine":"ME","Maryland":"MD","Massachusetts":"MA","Michigan":"MI","Minnesota":"MN","Mississippi":"MS","Missouri":"MO","Montana":"MT","Nebraska":"NE","Nevada":"NV","New Hampshire":"NH","New Jersey":"NJ","New Mexico":"NM","New York":"NY","North Carolina":"NC","North Dakota":"ND","Ohio":"OH","Oklahoma":"OK","Oregon":"OR","Pennsylvania":"PA","Rhode Island":"RI","South Carolina":"SC","South Dakota":"SD","Tennessee":"TN","Texas":"TX","Utah":"UT","Vermont":"VT","Virginia":"VA","Washington":"WA","West Virginia":"WV","Wisconsin":"WI","Wyoming":"WY"};
const out={}; const EXT=[[2,2],[398,398]];
for (let f of fc.features){
  const n=f.properties.name; if(!AB[n]) continue;
  let [lon,lat]=geoCentroid(f);
  if(n==="Alaska"){lon=-152;lat=62}
  const b=geoBounds(f); const la0=Math.min(b[0][1],b[1][1]), la1=Math.max(b[0][1],b[1][1]);
  const proj=geoConicEqualArea().rotate([-lon,0]).center([0,lat]).parallels([la0+(la1-la0)/6, la1-(la1-la0)/6]).fitExtent([[2,2],[398,398]],f);
  const gp=geoPath(proj).digits(1);
  let polys = f.geometry.type==="MultiPolygon"? f.geometry.coordinates : [f.geometry.coordinates];
  if(n==="Alaska"){ polys = polys.filter(p=>{const c=geoCentroid({type:"Polygon",coordinates:p}); return c[0]>-169 && c[0]<0;}); f={...f,geometry:{type:"MultiPolygon",coordinates:polys}}; proj.fitExtent(EXT,f); }
  const areas = polys.map(p=>gp.area({type:"Polygon",coordinates:p}));
  const mx=Math.max(...areas);
  polys = polys.filter((p,i)=>areas[i] >= (n==="Alaska"? mx*0.004 : 0) && areas[i] >= Math.min(4, mx*0.5));
  const d=gp({type:"MultiPolygon",coordinates:polys});
  out[n]={abbr:AB[n],d};
}
console.log(Object.keys(out).length);
fs.writeFileSync("states-outlines-fine.json",JSON.stringify(out));
