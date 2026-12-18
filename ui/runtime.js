// Loaded only by the local launcher service; the standalone HTML stays a preview.
document.querySelector('.preview').textContent='PTR LAUNCHER · EARLY TEST';
document.querySelector('footer span').textContent='The Bear Cave · PTR launcher';
document.querySelector('[data-channel="main"]').disabled=true;
document.querySelector('[data-channel="main"] small').textContent='Main Server · Not enabled yet';
document.querySelector('[data-channel="ptr"]').click();
const panels=document.querySelectorAll('.panel');
panels[0].innerHTML='<h3>PTR updates</h3><p id="runtime-status" role="status">Choose your PTR client folder.</p><p id="runtime-error" style="color:#ffbc98" role="alert"></p>';
panels[1].innerHTML='<h3>PTR client folder</h3><p id="folder">Use a dedicated PTR client copy.</p><form id="client-form"><label for="client-path">Full path to the folder containing Wow.exe</label><input id="client-path" required placeholder="D:\\Games\\Bear Cave PTR" style="width:100%;padding:9px;margin:10px 0;background:#040e19;color:#eee5d3;border:1px solid #786035"><button class="action" type="submit">Save Folder</button></form>';
const browse=document.createElement('button');browse.type='button';browse.className='action';browse.id='client-browse';browse.textContent='Browse…';browse.style.marginRight='8px';
document.querySelector('#client-form button').before(browse);
browse.addEventListener('click',()=>send('browse'));
document.querySelector('.side-note').textContent='Each realm uses its own client folder and updates. Keep PTR and Area 52 separate.';
document.querySelector('.footnote').textContent='Play checks for updates, repairs the client when needed, and launches. Close WoW before updating. Backups are retained inside your client. Recover restores an interrupted update. Use Discord to request an account.';
const footer=document.querySelector('footer');
const updateProgress=document.createElement('div');
updateProgress.id='update-progress';updateProgress.setAttribute('role','progressbar');
updateProgress.setAttribute('aria-label','Client update progress');updateProgress.setAttribute('aria-valuemin','0');updateProgress.setAttribute('aria-valuemax','100');
updateProgress.innerHTML='<div id="update-progress-fill"></div>';
footer.prepend(updateProgress);
const progressStyle=document.createElement('style');
progressStyle.textContent='footer{position:relative;border-top:0!important}#update-progress{position:absolute;top:0;left:0;right:0;height:6px;background:#192d3c;border-top:1px solid #806131;overflow:hidden}#update-progress-fill{height:100%;width:0;background:linear-gradient(90deg,#a97627,#f1cf75);transition:width .2s linear}#update-progress[data-error="true"] #update-progress-fill{background:#ce7854}';
document.head.appendChild(progressStyle);
footer.querySelectorAll('button').forEach(b=>b.remove());
const troubleshootingOpen=document.createElement('button');
troubleshootingOpen.id='troubleshooting-open';troubleshootingOpen.className='action';
troubleshootingOpen.textContent='Troubleshooting';
troubleshootingOpen.setAttribute('aria-haspopup','dialog');footer.appendChild(troubleshootingOpen);
const troubleshooting=document.createElement('dialog');
troubleshooting.id='troubleshooting-dialog';troubleshooting.setAttribute('aria-labelledby','troubleshooting-title');
troubleshooting.innerHTML='<div class="troubleshooting-heading"><h2 id="troubleshooting-title">Troubleshooting</h2><button id="troubleshooting-x" class="action" aria-label="Close Troubleshooting">×</button></div><div class="troubleshooting-content"><section id="connection-options"><h3>Server connection</h3><p>Choose where to play without replacing your local client files.</p></section><section id="update-options"><h3>Client updates</h3></section><section id="repair-options"><h3>Repair and recovery</h3><p>Check published files or recover an interrupted update.</p><div class="troubleshooting-actions"></div></section><p id="troubleshooting-status" role="status"></p><p id="troubleshooting-error" role="alert"></p></div><div class="troubleshooting-bottom"><button id="troubleshooting-close" class="action" autofocus>Close</button></div>';
document.body.appendChild(troubleshooting);
const troubleshootingStyle=document.createElement('style');
troubleshootingStyle.textContent='#troubleshooting-dialog{padding:0;width:min(640px,calc(100vw - 40px));max-height:calc(100vh - 48px);color:#eee5d3;border:2px solid #a9792d;border-radius:5px;background:radial-gradient(ellipse at 100% 0%,#15426b55,transparent 65%),#091929;box-shadow:0 18px 65px #000c;overflow:hidden}#troubleshooting-dialog[open]{display:flex;flex-direction:column}#troubleshooting-dialog::backdrop{background:#020810b8}.troubleshooting-heading{display:flex;align-items:center;justify-content:space-between;padding:16px 22px;border-bottom:1px solid #786035;background:linear-gradient(100deg,#0d2944,#06121e);flex-shrink:0}.troubleshooting-heading h2{font-size:25px;margin:0}.troubleshooting-heading button{padding:4px 12px;font-size:22px}.troubleshooting-content{padding:0 24px 14px;overflow:auto;min-height:0}.troubleshooting-content section{padding:16px 0;border-bottom:1px solid #33495b}.troubleshooting-content h3{font-family:Georgia,serif;color:#ebc67d;font-size:17px;margin:0 0 8px}.troubleshooting-content p{font-size:13px;color:#b2c1cf;margin:6px 0 12px}.troubleshooting-content label{display:block;margin:10px 0}.troubleshooting-content small{color:#a9bbcc;font-size:12px;line-height:1.5}.troubleshooting-actions{display:flex;flex-wrap:wrap;gap:10px}.troubleshooting-bottom{display:flex;justify-content:flex-end;padding:12px 22px;border-top:1px solid #786035;background:linear-gradient(#0e2235,#050e19);flex-shrink:0}#troubleshooting-error{color:#ffbc98}#troubleshooting-dialog [hidden]{display:none!important}#troubleshooting-dialog :focus-visible{outline:2px solid #ffe2a0;outline-offset:3px}';
document.head.appendChild(troubleshootingStyle);
function closeTools(){troubleshooting.close();troubleshootingOpen.focus();}
troubleshootingOpen.addEventListener('click',()=>{troubleshootingOpen.focus();troubleshooting.showModal();});
for(const id of ['troubleshooting-x','troubleshooting-close'])document.getElementById(id).addEventListener('click',closeTools);
troubleshooting.addEventListener('close',()=>troubleshootingOpen.focus());
troubleshooting.addEventListener('cancel',event=>{event.preventDefault();closeTools();});
const connectionOptions=document.getElementById('connection-options');
const updateOptions=document.getElementById('update-options');
const environmentLabel=document.createElement('label');
environmentLabel.textContent='Server environment ';
const environmentSelect=document.createElement('select');
environmentSelect.setAttribute('aria-label','Server environment');
environmentSelect.innerHTML='<option value="cloud">Cloud</option><option value="development">Development (local)</option>';
environmentSelect.style.cssText='background:#091929;color:#efd08b;padding:8px;margin:8px;border:1px solid #786035';
environmentLabel.appendChild(environmentSelect);connectionOptions.appendChild(environmentLabel);
environmentSelect.addEventListener('change',()=>send('environment',{environment:environmentSelect.value}));
const spaceLabel=document.createElement('label');
const spaceMode=document.createElement('input');spaceMode.type='checkbox';spaceMode.id='low-space';
spaceLabel.append(spaceMode,document.createTextNode(' Low-space update (this session). Replaces one verified file at a time. No full rollback. Resume with Play.'));
updateOptions.appendChild(spaceLabel);
spaceMode.addEventListener('change',()=>send('low-space',{enabled:spaceMode.checked}));
const skipLabel=document.createElement('label');
const skipUpdates=document.createElement('input');skipUpdates.type='checkbox';skipUpdates.id='skip-client-updates';
skipLabel.append(skipUpdates,document.createTextNode(' Skip client updates (preserve local test files)'));
skipLabel.style.display='block';updateOptions.appendChild(skipLabel);
const skipHelp=document.createElement('small');skipHelp.textContent='Launcher updates stay enabled. Applies to Area 52 Play; turn off to install client updates.';skipHelp.style.display='block';updateOptions.appendChild(skipHelp);
skipUpdates.addEventListener('change',()=>send('skip-client-updates',{enabled:skipUpdates.checked}));
for(const [action,label] of [['item-cache','Refresh Item Tooltips'],['connection','Apply server selection only'],['check','Check / Repair'],['recover','Recover'],['play','Play']]){
 const button=document.createElement('button');button.className='action'+(action==='play'?' primary':'');button.textContent=label;button.dataset.action=action;
 button.addEventListener('click',()=>send(action));(action==='play'?footer:action==='connection'?connectionOptions:document.querySelector('.troubleshooting-actions')).appendChild(button);
}
const alpha=document.createElement('button');alpha.className='realm';alpha.dataset.channel='area52';
alpha.innerHTML='<strong>Area 52 - Free Pick Alpha Test</strong><small id="realm-live" role="status"><span id="realm-light" aria-hidden="true"></span><span id="realm-live-text">Checking…</span></small>';
document.querySelector('.side-note').before(alpha);
for(const channel of ['ptr','area52']){
 document.querySelector('[data-channel="'+channel+'"]').addEventListener('click',()=>send('channel',{channel}));
}
const baseClient=document.createElement('button');baseClient.type='button';baseClient.className='action';baseClient.id='base-client-download';baseClient.textContent='Get COACore Client';baseClient.hidden=true;panels[1].appendChild(baseClient);baseClient.addEventListener('click',()=>send('base-client'));
let lastState=null;
function render(state){
 lastState=state;
 const live=state.realm_status||{state:'unknown'};
 const online=live.state==='online';
 document.getElementById('realm-light').style.cssText='display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:7px;background:'+(online?'#54d77a':live.state==='offline'?'#f05c5c':'#c7a751')+';box-shadow:0 0 6px currentColor';
 document.getElementById('realm-live-text').textContent=online?'Online - '+(Number.isInteger(live.players)?live.players+' Players Online':'Player count unavailable'):live.state==='offline'?'Offline':'Status unavailable';

 spaceLabel.style.display=state.channel==='area52'?'block':'none';
 spaceMode.checked=state.low_space===true;spaceMode.disabled=state.busy||state.skip_client_updates;
 skipUpdates.checked=state.skip_client_updates===true;
 skipUpdates.disabled=state.busy;skipLabel.hidden=state.channel!=='area52';
 environmentSelect.value=state.environment;
 environmentSelect.disabled=state.busy;
 environmentLabel.hidden=state.channel!=='area52';
 connectionOptions.hidden=state.channel!=='area52';updateOptions.hidden=state.channel!=='area52';
 troubleshootingOpen.disabled=!!state.launcher_updating;
 for(const id of ['troubleshooting-x','troubleshooting-close'])document.getElementById(id).disabled=false;
 const percentage=Math.max(0,Math.min(100,Number(state.progress)||0));
 document.getElementById('update-progress-fill').style.width=percentage+'%';
 updateProgress.setAttribute('aria-valuenow',String(Math.round(percentage)));
 updateProgress.setAttribute('aria-valuetext',(state.progress_phase||'Ready')+' '+Math.round(percentage)+'%');
 updateProgress.title=(state.progress_phase||'Ready')+' — '+Math.round(percentage)+'%';
 updateProgress.dataset.error=state.error?'true':'false';
 document.getElementById('account-open').disabled=!state.discord_ready;
 document.getElementById('account-open').title=state.discord_ready?'Open Discord in your browser':'Discord invitation is being configured';
 const area52=state.channel==='area52';
 document.getElementById('base-client-download').hidden=!area52;
 document.querySelectorAll('[data-channel]').forEach(b=>{b.classList.toggle('selected',b.dataset.channel===state.channel);b.disabled=state.busy||b.dataset.channel==='main';});
 document.getElementById('badge').textContent=area52?'PRIVATE ALPHA':'PUBLIC TEST REALM';
 document.getElementById('title').textContent=area52?'Area 52 - Free Pick Alpha Test':'Help shape the next adventure.';
 document.getElementById('description').textContent=area52?'Test Season 9 Free Pick progression, builds, and the shared world.':'Explore new abilities, companions and character builds.';
 panels[0].querySelector('h3').textContent=area52?'Area 52 updates':'PTR updates';
 panels[1].querySelector('h3').textContent=area52?'Area 52 client folder':'PTR client folder';
 document.querySelector('label[for="client-path"]').textContent='Full path to the folder containing '+(area52?'Ascension.exe':'Wow.exe');
 document.getElementById('folder').textContent='Use a separate client folder for this realm.';

 document.querySelector('footer span').textContent='The Bear Cave · Launcher '+(state.launcher_version||'')+(state.busy?' · '+(state.progress_phase||'Preparing')+' '+Math.floor(percentage)+'%':'');
 document.getElementById('runtime-status').textContent=state.message;
 document.getElementById('runtime-error').textContent=state.error||'';
 document.getElementById('troubleshooting-status').textContent=state.message;
 document.getElementById('troubleshooting-error').textContent=state.error||'';
 const input=document.getElementById('client-path');
 if(document.activeElement!==input)input.value=state.client||'';
 document.querySelectorAll('[data-action]').forEach(b=>{
  if(b.dataset.action==='item-cache'){b.hidden=state.channel!=='area52';b.title='Close Ascension first. Refreshes item data only; settings and addons are preserved.';}
  b.disabled=(b.dataset.action==='update'&&state.channel==='area52'&&state.skip_client_updates)||state.busy||!state.channel_ready||!state.client||(b.dataset.action==='update'&&(!state.version||!state.changes.length));
 });
 document.querySelectorAll('#client-form button').forEach(button=>button.disabled=state.busy);
 document.getElementById('client-path').disabled=state.busy;
 document.getElementById('base-client-download').disabled=state.busy;
 document.getElementById('account-open').disabled=state.busy||!state.discord_ready;
 for(const id of ['window-close','window-minimize'])document.getElementById(id).disabled=!!state.launcher_updating;
 if(state.launcher_updating){
  if(troubleshooting.open)troubleshooting.close();
  document.querySelectorAll('button').forEach(b=>b.disabled=true);
  document.getElementById('title').textContent='Updating Bear Cave Launcher';
  document.getElementById('description').textContent='Please keep this window open. The updated launcher will reopen automatically.';
 }
}
async function send(action,payload={}){
 try{
  const response=await fetch('api/'+action,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});
  const data=await response.json();if(!response.ok)throw Error(data.error);render(data);

 }catch(error){document.getElementById('runtime-error').textContent=error.message;document.getElementById('troubleshooting-error').textContent=error.message;}
}
document.getElementById('client-form').addEventListener('submit',e=>{e.preventDefault();send('select',{path:document.getElementById('client-path').value.trim()});});
let firstPoll=true;
async function poll(){
 try{
  const response=await fetch('api/status');if(!response.ok)throw Error('Launcher session unavailable');
  const data=await response.json();render(data);
  if(firstPoll&&!data.launcher_updating)firstPoll=false;
 }catch(error){
  document.getElementById('runtime-error').textContent='Launcher service disconnected. Reopen the launcher to continue.';
  document.querySelectorAll('[data-action]').forEach(b=>b.disabled=true);
 }
}
poll();setInterval(poll,1000);

function connectWindowControls(){
 for(const [id,method] of [['window-minimize','minimize'],['window-close','close']]){
  const button=document.getElementById(id);button.disabled=!!lastState?.launcher_updating;
  button.onclick=()=>window.pywebview.api[method]();
 }
}
window.addEventListener('pywebviewready',connectWindowControls);
if(window.pywebview&&window.pywebview.api)connectWindowControls();

const oldAccountButton=document.getElementById('account-open');
const discordButton=oldAccountButton.cloneNode(true);oldAccountButton.replaceWith(discordButton);
discordButton.textContent='Request Account on Discord';
discordButton.addEventListener('click',()=>send('discord'));
document.getElementById('account-dialog').remove();
document.querySelector('.account-entry p').innerHTML='<strong>Need an account?</strong>Contact the administrator directly on Discord.';

// Grow to fit both columns as channel content and status messages change.
let fitPending = false;
function fitLauncherHeight() {
 if (fitPending || !window.pywebview?.api?.fit_height) return;
 fitPending = true;
 requestAnimationFrame(async () => {
  try {
   const main = document.querySelector('main');
   const nav = document.querySelector('nav');
   const chrome = document.querySelector('.window-chrome');
   const footer = document.querySelector('footer');
   // Panel scrollHeight is at least its stretched grid height, even without overflow.
   // Measure child content instead so increasing the window does not increase the target.
   function contentHeight(panel) {
    const style = getComputedStyle(panel);
    const origin = panel.getBoundingClientRect().top;
    let bottom = parseFloat(style.paddingTop);
    for (const child of panel.children) {
     if (!child.getClientRects().length) continue;
     bottom = Math.max(bottom, child.getBoundingClientRect().bottom - origin + panel.scrollTop + parseFloat(getComputedStyle(child).marginBottom));
    }
    return bottom + parseFloat(style.paddingBottom);
   }
   const content = Math.max(contentHeight(main), contentHeight(nav) + parseFloat(getComputedStyle(nav).marginTop));
   const required = Math.ceil(content + chrome.offsetHeight + footer.offsetHeight + 4);
   await window.pywebview.api.fit_height(required, screen.availHeight, screen.availTop || 0, innerHeight);
  } finally { fitPending = false; }
 });
}
new ResizeObserver(fitLauncherHeight).observe(document.querySelector('.launcher'));
new MutationObserver(fitLauncherHeight).observe(document.querySelector('.launcher'), {childList:true, subtree:true, characterData:true});
window.addEventListener('pywebviewready', fitLauncherHeight);
window.addEventListener('load', fitLauncherHeight);
fitLauncherHeight();
