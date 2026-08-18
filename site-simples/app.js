'use strict';
document.querySelectorAll('.canal button').forEach(botao=>botao.addEventListener('click',()=>{botao.classList.toggle('seguindo');botao.textContent=botao.classList.contains('seguindo')?'Seguindo':'Seguir'}));
document.querySelector('.pesquisa').addEventListener('submit',evento=>evento.preventDefault());
document.querySelector('.hub-topo').querySelectorAll('.icone')[0].innerHTML='<i class="fa-regular fa-circle-question"></i>';
document.querySelector('.hub-topo').querySelectorAll('.icone')[1].innerHTML='<i class="fa-solid fa-gear"></i>';
document.querySelector('.pesquisa span').innerHTML='<i class="fa-solid fa-magnifying-glass"></i>';
document.querySelector('.sino').innerHTML='<i class="fa-regular fa-bell"></i><i></i>';
