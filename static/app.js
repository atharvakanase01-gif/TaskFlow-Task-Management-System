const $ = id => document.getElementById(id);
let tasks = [];
async function api(url, method='GET', data) {
  const res = await fetch(url, {method, ...(data === undefined ? {} : {headers:{'Content-Type':'application/json'}, body:JSON.stringify(data)})});
  if (res.status === 204) return;
  const result = await res.json();
  if (!res.ok) throw new Error(result.error || 'Request failed');
  return result;
}
async function refresh() { tasks = await api('/api/tasks'); render(); }
async function action(fn) { $('error').textContent = ''; try { await fn(); await refresh(); } catch(e) { $('error').textContent = e.message; render(); } }
function render() {
  $('total').textContent = tasks.length;
  $('completed').textContent = tasks.filter(t=>t.done).length;
  $('pending').textContent = tasks.filter(t=>!t.done).length;
  const done = tasks.filter(t=>t.done).length;
  const percent = tasks.length ? Math.round(done / tasks.length * 100) : 0;
  $('progress').style.setProperty('--progress', percent + '%');
  $('percent').textContent = percent + '%';
  $('wins').textContent = done + ' small wins';
  $('progress').setAttribute('aria-label', percent + '% complete');
  $('encourage').textContent = tasks.length && done === tasks.length ? 'All goals achieved. Enjoy a break!' : 'Small steps make meaningful progress.';
  const filter = $('filter').value;
  const visible = tasks.filter(t=>filter==='all' || (filter==='done' ? t.done : !t.done));
  $('tasks').replaceChildren();
  if (!visible.length) { const li = document.createElement('li'); li.textContent='No tasks to show.'; $('tasks').append(li); }
  for (const t of visible) {
    const li = document.createElement('li'); if(t.done) li.className='done';
    const check = document.createElement('input'); check.type='checkbox'; check.checked=!!t.done; check.setAttribute('aria-label', `Mark ${t.title} as ${t.done?'pending':'completed'}`); check.onchange=()=>action(()=>api(`/api/tasks/${t.id}`,'PATCH',{done:check.checked}));
    const title=document.createElement('span'); title.className='task-title'; title.textContent=t.title;
    const tag=document.createElement('span'); tag.className='tag '+t.priority; tag.textContent=t.priority;
    const del=document.createElement('button'); del.className='delete'; del.textContent='Delete'; del.onclick=()=>action(()=>api(`/api/tasks/${t.id}`,'DELETE'));
    li.append(check,title,tag,del); $('tasks').append(li);
  }
}
$('form').onsubmit=e=>{e.preventDefault(); action(async()=>{await api('/api/tasks','POST',{title:$('title').value,priority:$('priority').value}); $('form').reset();});};
$('filter').onchange=render;
action(async()=>{});
