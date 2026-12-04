const switches=[...document.querySelectorAll('[data-tool]')];
const count=document.getElementById('enabled-count');
function update(){count.textContent=switches.filter(x=>x.checked).length;document.body.classList.toggle('compact',document.querySelector('[data-tool="compact"]').checked)}
switches.forEach(input=>input.addEventListener('change',update));
document.getElementById('reset').addEventListener('click',()=>{switches.forEach(x=>x.checked=x.dataset.tool==='fps');update()});
update();
