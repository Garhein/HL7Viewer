from pathlib import Path
import re
p=Path('index.html');s=p.read_text(encoding='utf-8-sig')
# Header control order and visual sizing.
s=s.replace('<span class="profile">Profil actif <b>IHE France PAM 2.11.2</b></span><button class="theme" id="theme">☾</button>','<button class="theme" id="theme" aria-label="Basculer le mode sombre ou clair">☾</button><span class="profile">Profil actif <b>IHE France PAM 2.11.2</b></span>')
# File-list heading first, with controls in its header block.
s=s.replace('<aside class="panel"><div class="file-actions"><button class="btn" id="example">Charger un exemple</button><button class="btn" id="clear">Vider la liste</button></div><div class="panelhead">Messages <span class="badge" id="count">0 message</span></div>', '<aside class="panel"><div class="panelhead"><div class="messages-title">Messages <span class="badge" id="count">0 message</span></div><div class="file-actions"><button class="btn" id="example">Charger un exemple</button><button class="btn" id="clear">Vider la liste</button></div></div>')
# Replace search row with structure heading toolbar, then place search in the four-badge row.
s=re.sub(r'<div class="searchrow">.*?</div><div class="toolbar">','<div class="toolbar">',s,count=1)
s=s.replace('<label class="switch"><input id="filled" type="checkbox">Afficher uniquement les champs renseignés</label>','<label class="switch"><input id="filled" type="checkbox"><span class="switch-track"></span><span>Afficher uniquement les champs renseignés</span></label>')
s=s.replace('<b>Repères</b>','<b>Repères :</b>')
s=s.replace('<span class="badge">Encodage ${esc(chars.comp+chars.rep+chars.esc+chars.sub)}</span>','<span class="badge">Séparateurs : ${esc(chars.field+chars.comp+chars.rep+chars.esc+chars.sub)}</span>')
# Add search UI after the four overview chips.
needle='''<span class="badge">ID contrôle ${esc(ctrl)}</span>`;issues=validate(f.parsed);'''
search='''<span class="badge">ID contrôle ${esc(ctrl)}</span><div class="searchbox"><input id="search" placeholder="Rechercher : PID · PID-5 · PID-5[2] · PID-5.1 ou valeur" aria-label="Recherche HL7"><span class="help"><button aria-label="Aide sur la recherche">?</button><span class="tooltip"><b>Recherche HL7</b><p>Entrez un code de segment, champ, répétition, composant ou sous-composant : PID, PID-5, PID-5[2], PID-5.1, PID-5.1.3. La recherche accepte aussi le contenu. Entrée passe à l’occurrence suivante ; Échap efface.</p></span></span><span class="result" id="result"></span></div>`;issues=validate(f.parsed);'''
if needle not in s:raise SystemExit('overview insertion point not found')
s=s.replace(needle,search,1)
# Remove-list row controls and event handling.
old='''files.map((x,i)=>`<button class="file-row ${i===active?'active':''}" data-i="${i}"><span class="filename">${esc(x.name)}</span></button>`).join('')'''
new='''files.map((x,i)=>`<div class="file-item"><button class="file-row ${i===active?'active':''}" data-i="${i}"><span class="filename">${esc(x.name)}</span></button><button class="remove-file" data-remove="${i}" aria-label="Retirer ${esc(x.name)}" title="Retirer ce message">×</button></div>`).join('')'''
if old not in s:raise SystemExit('file row template not found')
s=s.replace(old,new,1)
old='''$('#filelist').querySelectorAll('[data-i]').forEach(b=>b.onclick=()=>{active=+b.dataset.i;render()});$('#scroll').innerHTML='';'''
new='''$('#filelist').querySelectorAll('[data-i]').forEach(b=>b.onclick=()=>{active=+b.dataset.i;render()});$('#filelist').querySelectorAll('[data-remove]').forEach(b=>b.onclick=e=>{e.stopPropagation();let index=+b.dataset.remove;files.splice(index,1);if(active===index)active=Math.min(index,files.length-1);else if(index<active)active--;render()});$('#scroll').innerHTML='';'''
if old not in s:raise SystemExit('file event point not found')
s=s.replace(old,new,1)
# Delegate search keyboard handling so it survives re-rendered message headers.
old="$('#search').onkeydown=e=>{if(e.key==='Escape'){$('#search').value='';$('#result').textContent='';document.querySelectorAll('.match').forEach(x=>x.classList.remove('match'))}else if(e.key==='Enter'){e.preventDefault();find()}};"
new="document.addEventListener('keydown',e=>{if(e.target.id!=='search')return;if(e.key==='Escape'){e.target.value='';$('#result').textContent='';document.querySelectorAll('.match').forEach(x=>x.classList.remove('match'))}else if(e.key==='Enter'){e.preventDefault();find()}});"
if old not in s:raise SystemExit('search handler not found')
s=s.replace(old,new,1)
# Muted light surfaces, dashed aligned file drop, compact spacing and row alignment.
css=''':root{--panel:#f9fbfa}.theme{height:34px;width:38px;display:grid;place-items:center;padding:0}.profile{height:34px;display:flex;align-items:center;padding:0 11px}.drop{width:calc(100% - 32px);margin:6px 16px 0;border:1px dashed var(--line);border-radius:9px}.panelhead{flex-wrap:wrap;gap:8px}.messages-title{display:flex;align-items:center;gap:8px}.panelhead .file-actions{padding:0;border:0;flex:1;min-width:100%;}.file-actions .btn{min-width:0;padding:7px 8px}.file-item{display:flex;align-items:center;gap:4px}.file-item .file-row{flex:1;min-width:0;text-align:left}.remove-file{border:0;background:transparent;color:var(--muted);font-size:18px;border-radius:5px;width:27px;height:30px;flex:none}.remove-file:hover{background:var(--bad);color:var(--badline)}.toolbar strong{margin-right:0}.switch{margin-left:10px;position:relative;cursor:pointer;white-space:nowrap}.switch input{position:absolute;opacity:0;width:1px;height:1px}.switch-track{width:34px;height:19px;border-radius:10px;background:var(--line);display:inline-block;position:relative;transition:.15s;flex:none}.switch-track:after{content:"";position:absolute;left:2px;top:2px;width:15px;height:15px;border-radius:50%;background:var(--panel);transition:.15s}.switch input:checked+.switch-track{background:var(--main)}.switch input:checked+.switch-track:after{transform:translateX(15px)}.switch input:focus-visible+.switch-track{outline:2px solid var(--main);outline-offset:2px}.toolbar #issueBadge{margin-left:auto}.contextrow#overview{gap:7px}.searchbox{width:min(48%,680px);margin-left:auto;display:flex;align-items:center;gap:7px;min-width:240px}.searchbox input{height:34px}.searchbox .help{display:flex;align-items:center;flex:none}.searchbox .help button{display:grid;place-items:center}.searchbox .result{min-width:85px}.filelist{padding-top:8px}@media(max-width:850px){.drop{width:calc(100% - 16px);margin:5px 8px 0}.contextrow#overview{flex-wrap:wrap}.searchbox{width:100%;min-width:0;margin:4px 0 0}.toolbar #issueBadge{margin-left:0}.switch{white-space:normal}}'''
s=s.replace('</style>',css+'</style>',1)
p.write_text(s,encoding='utf-8')
