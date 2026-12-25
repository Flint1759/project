const form=document.getElementById("checkout"),hint=document.getElementById('hint');
const lat=form.elements.lat,lon=form.elements.lon;
const valid=(x,y)=>x>=43.14&&x<=43.36&&y>=76.76&&y<=77.09;
let map,mark;
function pin(x,y){
 form.dispatchEvent(new Event('input'));
 if(!valid(x,y)){
  hint.textContent="Outside the delivery area. Choose a location in Almaty.";
  lat.value=lon.value="";
  if(mark)mark.remove();
  return;
 }
 lat.value=x.toFixed(6);lon.value=y.toFixed(6);
 hint.textContent="Pin placed · "+lat.value+", "+lon.value;
 if(map){
   if(mark)mark.remove();
   mark=L.circleMarker([x,y],{radius:11,color:"#fff",weight:4,fillColor:"#08763c",fillOpacity:1}).addTo(map);
 }
}
map=L.map("map",{minZoom:11,maxZoom:19,maxBounds:[[43.08,76.66],[43.43,77.2]]}).setView([43.233,76.91],12);
const layer=L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png",{
 attribution:'&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
}).addTo(map);
layer.on("tileerror",()=>{if(!lat.value)hint.textContent="Street maps require internet access. Mark the approximate location and enter your full address."});
map.on("click",e=>pin(e.latlng.lat,e.latlng.lng));
if(valid(+lat.value,+lon.value)){pin(+lat.value,+lon.value);map.panTo([+lat.value,+lon.value])}

// Show a simplified street guide when the online street layer is unavailable.
const guide=L.layerGroup();
// Approximate reference lines for the offline district diagram only.
for (const [name,coords] of [
 ["Abay",[[43.226,76.82],[43.235,76.88],[43.242,76.945],[43.243,76.957]]],
 ["Al-Farabi",[[43.195,76.881],[43.203,76.91],[43.219,76.936],[43.224,76.966],[43.236,76.98]]],
 ["Tole Bi",[[43.243,76.82],[43.251,76.90],[43.257,76.96]]],
 ["Sain",[[43.197,76.876],[43.233,76.861],[43.268,76.851]]],
 ["Seifullin",[[43.216,76.934],[43.25,76.932],[43.29,76.928]]],
 ["Dostyk",[[43.207,76.979],[43.24,76.958],[43.264,76.954]]]
]){
 L.polyline(coords,{color:"white",weight:7,interactive:false}).addTo(guide);
 L.polyline(coords,{color:"#adc99f",weight:2}).bindTooltip(name).addTo(guide);
}
function checkLayer(){
 const offline=!document.querySelector("#map .leaflet-tile-loaded");
 document.getElementById("map").classList.toggle("schematic",offline);
 if(offline){
   guide.addTo(map);
   if(!lat.value)hint.textContent="Street map unavailable. Mark the approximate location on this guide and type your exact address below.";
 }else{
   guide.remove();
   if(!lat.value)hint.textContent="Zoom in and mark your building.";
 }
}
layer.on("load",checkLayer);
checkLayer();
