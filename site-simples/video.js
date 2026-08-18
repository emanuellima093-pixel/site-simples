'use strict';
const params=new URLSearchParams(location.search),id=params.get('id')||'video-demo',titulo=params.get('titulo')||'Vídeo';
document.querySelector('h1').textContent=titulo;document.title=`${titulo} | VídeoHub`;document.querySelector('video').src='https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4';document.querySelector('.voltar').innerHTML='<i class="fa-solid fa-arrow-left"></i> Voltar';
const approvalStyle=document.createElement('link');approvalStyle.rel='stylesheet';approvalStyle.href='approval.css';document.head.append(approvalStyle);
fetch(`/api/videos/${id}/view`,{method:'POST'}).then(r=>r.json()).then(d=>document.querySelector('.views').textContent=d.views).catch(()=>{});
const playerScript=document.createElement('script');playerScript.src='player.js';document.body.append(playerScript);
