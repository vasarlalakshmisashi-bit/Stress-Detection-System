const video = document.getElementById('video');
const canvas = document.getElementById('canvas');
const output = document.getElementById('output');

navigator.mediaDevices.getUserMedia({video:true})
.then(stream => video.srcObject = stream);

function analyze(){
 const ctx = canvas.getContext('2d');
 canvas.width = 320; canvas.height = 240;
 ctx.drawImage(video,0,0,320,240);
 const img = canvas.toDataURL('image/jpeg');

 fetch('http://127.0.0.1:5000/analyze',{
  method:'POST',
  headers:{'Content-Type':'application/json'},
  body:JSON.stringify({image:img})
 })
 .then(r=>r.json())
 .then(d=>{
   output.innerHTML = `Emotion: ${d.emotion}<br>Stress: ${d.stress}`;
 });
}

setInterval(analyze,5000);
