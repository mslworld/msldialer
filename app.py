"""Practice Dialer - agent training simulator, hosted with Streamlit.

Run locally:  streamlit run app.py
No real calls are made and all customers are made up.
To change dispositions or scenarios, search for "EDIT HERE" below.
"""
import streamlit as st

st.set_page_config(page_title="Practice Dialer", page_icon="🎧", layout="wide")

DIALER_HTML = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Practice Dialer - Agent Training</title>
<style>
:root{--bg:#fafaf8;--panel:#fafaf8;--card:#fff;--soft:#f3f3f1;--line:#e4e3df;--text:#1c1917;--mute:#66615c;--btn:#1c1917;--btnt:#fff;--blue:#eef3ff;--blueline:#b9c8fb;--bluet:#3730a3;--redbg:#fff0f1;--redt:#a30d3a;--warn:#b45309;--coach:#fff8e6;--coachline:#e5b84b}
.dark{--bg:#1c1917;--panel:#262322;--card:#292524;--soft:#33302e;--line:#44403c;--text:#f5f5f4;--mute:#aaa39d;--btn:#e7e5e4;--btnt:#1c1917;--blue:#23263d;--blueline:#454d86;--bluet:#c7d2fe;--redbg:#3d1a22;--redt:#fda4af;--warn:#fbbf24;--coach:#332b17;--coachline:#a07a22}
*{box-sizing:border-box}
[hidden]{display:none!important}
body{margin:0;height:100vh;display:flex;flex-direction:column;background:var(--bg);color:var(--text);font:14px/1.45 "DM Sans","Segoe UI",system-ui,sans-serif;overflow:hidden}
button,input,textarea,select{font:inherit;color:inherit}
button{cursor:pointer;background:none;border:1px solid transparent;border-radius:8px}
button:disabled{cursor:not-allowed;opacity:.42}
:focus-visible{outline:2px solid #4f6ef7;outline-offset:2px}
svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round;flex:none}
#bar{display:flex;align-items:center;gap:8px;padding:7px 14px;background:#7c4a03;color:#fff;flex-wrap:wrap}
#bar b{margin-right:auto}
#bar button{border-color:#ffffff66;padding:4px 11px}
#bar button:hover{background:#ffffff22}
#app{flex:1;display:flex;min-height:0}
#side{width:250px;border-right:1px solid var(--line);background:var(--panel);display:flex;flex-direction:column;flex:none}
#side>div{border-bottom:1px solid var(--line);padding:12px}
.brand{display:flex;align-items:center;gap:10px;font-weight:600;font-size:15px}
.logo{width:32px;height:32px;border-radius:8px;background:var(--btn);color:var(--btnt);display:grid;place-items:center;flex:none}
.brand button{margin-left:auto;padding:5px;display:flex}
.small{font-size:12px;color:var(--mute)}
#status{position:relative}
#statusBtn{display:flex;align-items:center;gap:9px;border-color:var(--line);background:var(--card);padding:7px 12px}
.dot{width:8px;height:8px;border-radius:50%;background:#10b981;flex:none}.dot.p{background:#f0ab00}
#statusMenu{position:absolute;left:12px;top:52px;z-index:20;width:150px;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:4px;box-shadow:0 8px 24px #0003}
#statusMenu button{display:flex;align-items:center;gap:9px;width:100%;padding:7px 9px;text-align:left}
#statusMenu button:hover,nav button:hover{background:var(--soft)}
nav{flex:1;padding:12px 8px;overflow:auto}
nav button{display:flex;align-items:center;gap:10px;width:100%;padding:7px 10px;margin-bottom:3px;text-align:left;font-size:15px}
nav button.on{background:var(--soft)}
#side.min{width:52px}
#side.min .t{display:none}
#side.min>div{padding:10px 6px}
#side.min .logo{display:none}#side.min .brand button{margin:auto}
#side.min #statusBtn{padding:7px 5px;gap:4px}
#side.min nav{padding:12px 6px}
#user{border-top:1px solid var(--line);border-bottom:0!important}
main{flex:1;min-width:0;overflow:auto;padding:14px 18px}
.center{min-height:100%;display:grid;place-items:center}
.box{width:min(448px,100%);background:var(--card);border:1px solid var(--line);border-radius:12px;padding:24px;box-shadow:0 1px 4px #0001}
.box h1{font-size:20px;margin:12px 0 4px;text-align:center}
.box p{text-align:center;color:var(--mute);margin:0 0 14px}
.round{width:40px;height:40px;border-radius:50%;background:var(--soft);display:grid;place-items:center;margin:auto}
label{display:block;font-weight:500;font-size:13px}
input,textarea,select{width:100%;margin-top:3px;border:1px solid var(--line);border-radius:7px;background:var(--card);padding:6px 11px}
input[type=checkbox]{width:16px;height:16px;margin:0}
.primary{background:var(--btn);color:var(--btnt);padding:9px 22px;font-weight:600}
.tabs{display:flex;background:var(--soft);border-radius:9px;padding:3px;margin-bottom:20px}
.tabs button{flex:1;padding:6px;font-size:15px}
.tabs .on{background:var(--card);border-color:var(--line)}
#form{display:grid;grid-template-columns:repeat(12,1fr);gap:11px 9px}
.phone{display:flex;gap:4px}.phone input:first-child{width:58px;text-align:center}
.empty{text-align:center;padding:60px 20px;color:var(--mute)}
.empty strong{color:var(--text)}
#coach{margin-top:18px;border:2px dashed var(--coachline);background:var(--coach);border-radius:10px;padding:12px 14px}
#coach h2{font-size:14px;margin:0 0 6px}
#coach p{margin:5px 0}
.line{background:var(--card);border-radius:8px;padding:7px 11px;margin:5px 0}
.row{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.sec{border-color:var(--line)!important;background:var(--card);padding:6px 13px}
#phone{width:282px;border-left:1px solid var(--line);background:var(--panel);flex:none;overflow:auto}
.ph{padding:12px 14px;border-bottom:1px solid var(--line)}
.pill{font-size:11px;font-weight:600;border-radius:20px;background:var(--btn);color:var(--btnt);padding:4px 9px;white-space:nowrap}
.pill.o{background:var(--card);color:var(--text);border:1px solid var(--line)}
.pb{padding:20px 16px;text-align:center}
.big{font-size:18px;font-weight:600}.time{font-size:25px;font-weight:600}
.ctl{display:grid;grid-template-columns:repeat(4,1fr);gap:7px;margin:16px 0}
.ctl.live{grid-template-columns:58px 58px;}
.ctl button{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:5px;font-size:11px;padding:9px 0;background:var(--card);border-color:var(--line);min-height:56px}
.ctl .bad{background:var(--redbg);color:var(--redt)}
.ctl .end,.endw{background:#fb2c36!important;color:#fff;border-radius:28px}
.wide{width:100%;padding:10px;margin-top:9px;border-radius:28px;display:flex;justify-content:center;gap:9px;font-weight:600}
.dialp{background:var(--blue);border-color:var(--blueline);color:var(--bluet)}
.legs{border:1px solid var(--blueline);background:var(--blue);border-radius:9px;padding:11px;text-align:left}
.legs h3{margin:0 0 8px;font-size:14px;color:var(--bluet);display:flex;gap:8px}
.leg{background:var(--card);border-radius:7px;padding:8px;margin-top:6px;font-size:13px}
.tag{font-size:10px;border:1px solid var(--line);border-radius:9px;padding:1px 6px}
.dead{border:1px solid #f58fa8;background:var(--redbg);color:var(--redt);border-radius:8px;padding:12px;margin-top:20px}
.dead .n{font:20px Consolas,monospace}
.warn{color:var(--warn);font-size:12px;margin:14px 0 6px}
.keys{display:grid;grid-template-columns:repeat(3,1fr);gap:5px;margin:14px 0}
.keys button{padding:8px 0;font-size:17px}
.keys small{display:block;font-size:9px;min-height:13px}
.pulse{width:44px;height:44px;border-radius:50%;background:#dcfce9;display:grid;place-items:center;margin:14px auto}
.shade{position:fixed;inset:0;background:#000a;z-index:50;display:grid;place-items:center;padding:14px;overflow:auto}
.modal{background:var(--bg);border-radius:9px;border:1px solid var(--line);padding:24px;width:min(512px,100%);max-height:96vh;overflow:auto}
.modal h2{margin:0 0 6px;font-size:18px}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:18px 0}
.grid button{border-color:var(--line);background:var(--card);padding:8px 5px;min-height:38px}
.grid button:hover{background:var(--soft)}
.grid button.on{background:var(--btn);color:var(--btnt)}
.modal .primary{width:100%;margin-top:14px}
#transfer{position:fixed;left:262px;bottom:14px;width:min(576px,calc(100vw - 30px));z-index:30;background:var(--bg);border:1px solid var(--line);border-radius:10px;box-shadow:0 12px 40px #0004}
#transfer header{display:flex;justify-content:space-between;padding:12px 16px;border-bottom:1px solid var(--line)}
#transfer section{padding:14px 16px;display:grid;gap:11px}
#toast{position:fixed;right:300px;bottom:18px;z-index:80;display:grid;gap:8px;width:320px;pointer-events:none}
#toast div{padding:13px 16px;border-radius:8px;background:#eaf5ff;color:#0b62a8;border:1px solid #b5dcfb;font-weight:600}
#toast .g{background:#eafaf2;color:#08754a;border-color:#a9e6cb}
#block{position:fixed;inset:0;z-index:90}
#ring{position:fixed;z-index:91;border-radius:9px;box-shadow:0 0 0 3px #f0ab00,0 0 0 9999px #0009;pointer-events:none}
#tip{position:fixed;z-index:92;width:320px;background:#fff;color:#1c1917;border-radius:10px;padding:16px}
#tip h3{margin:0 0 5px}#tip p{margin:0 0 12px}
#tip button{border-color:#ccc;padding:5px 12px}#tip #tn{background:#1c1917;color:#fff}
table{width:100%;border-collapse:collapse;font-size:13px}td,th{padding:7px;border-bottom:1px solid var(--line);text-align:left}
@media(max-width:900px){#phone{width:236px}#toast{right:14px}}
</style>
</head>
<body>
<div id="bar"><b>TRAINING SIMULATOR: no real calls, no real customers</b>
<button id="bTour">Guided tour</button><button id="bNext">Choose a scenario</button><button id="bRes">My results</button><button id="bVoice">Voice: on</button><button id="bTheme">Dark / light</button></div>
<div id="app"><aside id="side"></aside><main id="main"></main><aside id="phone"></aside></div>
<div id="transfer" hidden></div><div id="modal"></div><div id="toast" role="status"></div><div id="tour"></div>
<script>
/* ===== EDIT HERE: dispositions and practice scenarios =====
   "want" is the disposition counted as correct. Change it to match your team's rules.
   need: 'transfer' = must use Transfer, 'comment' = must write a comment.
   hangup: customer hangs up after the last line. */
const DISPOS=["ACA200","Customer Hangup","Decline Sale","Employ coverage","Medcaid","No Answers Human Disposed","CALL BACK","Federal DNC","Dead Air","Language Barrier","Busy","AE Already Enrolled","Disconnected","Answering Machine","Fax Detected","Wrong Number","Not Interested","No Pitch","Do Not Qualify","Business Number","Call Transferred","Do Not Call"];
const PRESETS=["Practice closer line (555-0190)"];
const SCENARIOS=[
{name:"Not interested",first:"Dana",last:"Example",phone:"2025550101",state:"OH",zip:"43004",city:"Sampletown",lines:["Hello?","Oh, health insurance? I'm happy with the plan I have.","No thank you, I'm not interested. Bye now."],want:"Not Interested"},
{name:"Wants a callback",first:"Chris",last:"Sample",phone:"2025550102",state:"TX",zip:"75001",city:"Testville",lines:["Hi, who's this?","I'm driving right now, I can't talk.","Can you call me tomorrow at 3 PM?"],want:"CALL BACK",need:"comment"},
{name:"Ready for transfer",first:"Morgan",last:"Practice",phone:"2025550103",state:"FL",zip:"33101",city:"Demo City",lines:["Hello, yes?","Yes, I'm looking for health coverage. I don't have any right now.","Sure, you can connect me with the specialist."],want:"Call Transferred",need:"transfer"},
{name:"Asks not to be called",first:"Pat",last:"Trainer",phone:"2025550104",state:"GA",zip:"30301",city:"Sampletown",lines:["Hello?","You people keep calling me. Take me off your list and do not call me again."],want:"Do Not Call"},
{name:"Voicemail",first:"Alex",last:"Demo",phone:"2025550105",state:"NC",zip:"27601",city:"Testville",lines:["You have reached the voicemail box of 2 0 2, 5 5 5, 0 1 0 5. Please leave a message after the tone."],want:"Answering Machine"},
{name:"Customer hangs up",first:"",last:"",phone:"2025550106",state:"",zip:"",city:"",lines:["Hello?","Not now."],hangup:true,want:"Customer Hangup"},
{name:"Wrong number",first:"Jamie",last:"Example",phone:"2025550107",state:"TN",zip:"37201",city:"Demo City",lines:["Hello?","Jamie? There's nobody here by that name. You have the wrong number."],want:"Wrong Number"},
{name:"Has Medicaid",first:"Robin",last:"Sample",phone:"2025550108",state:"WV",zip:"25301",city:"Sampletown",lines:["Hi there.","I already have Medicaid, so I'm covered."],want:"Medcaid"},
{name:"Covered through work",first:"Taylor",last:"Practice",phone:"2025550109",state:"SC",zip:"29201",city:"Testville",lines:["Yes, hello?","I get my health insurance through my employer."],want:"Employ coverage"},
{name:"Speaks another language",first:"Sam",last:"Demo",phone:"2025550110",state:"AZ",zip:"85001",city:"Demo City",lang:"es-ES",lines:["¿Hola? ¿Quién habla?","Lo siento, no hablo inglés."],want:"Language Barrier"},
{name:"Silent line",first:"",last:"",phone:"2025550111",state:"",zip:"",city:"",lines:["(No sound at all)","(Still silent)"],want:"Dead Air"},
{name:"Business answers",first:"",last:"",phone:"2025550112",state:"MO",zip:"63101",city:"Testville",lines:["Good morning, Sample Auto Repair, how can I help you?","No, this is a business line."],want:"Business Number"}
];
/* ===== END OF EDIT AREA ===== */
const $=s=>document.querySelector(s);
const P={panel:'<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M9 3v18"/>',head:'<path d="M4 14v-2a8 8 0 0 1 16 0v5a3 3 0 0 1-3 3h-4"/><rect x="3" y="12" width="4" height="6" rx="1.5"/><rect x="17" y="12" width="4" height="6" rx="1.5"/>',home:'<path d="M3 10l9-7 9 7v10H3zM9 20v-7h6v7"/>',msg:'<path d="M4 4h16v13H8l-4 4z"/>',cam:'<rect x="2" y="6" width="13" height="12" rx="2"/><path d="M15 11l7-4v10l-7-4"/>',bars:'<path d="M3 3v18h18M8 17v-5M13 17V7M18 17v-8"/>',vm:'<circle cx="6" cy="12" r="4"/><circle cx="18" cy="12" r="4"/><path d="M6 16h12"/>',users:'<circle cx="9" cy="8" r="4"/><path d="M2 21c0-9 14-9 14 0M17 4a4 4 0 0 1 0 8M22 21c0-4-1-6-4-7"/>',phone:'<path d="M6 3h3l2 5-2 2a12 12 0 0 0 5 5l2-2 5 2v3c0 2-2 3-4 3C9 20 3 13 3 6c0-2 1-3 3-3z"/>',cal:'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 2v5M16 2v5"/>',gear:'<circle cx="12" cy="12" r="3"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4M5 5l3 3M16 16l3 3M19 5l-3 3M8 16l-3 3"/>',mic:'<rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v4"/>',micx:'<rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v4M3 3l18 18"/>',swap:'<path d="M4 8h16l-4-4M20 16H4l4 4"/>',hold:'<circle cx="12" cy="12" r="9"/><path d="M10 9v6M14 9v6"/>',end:'<path d="M6 3h3l2 5-2 2a12 12 0 0 0 5 5l2-2 5 2v3c0 2-2 3-4 3C9 20 3 13 3 6c0-2 1-3 3-3zM3 21L21 3"/>',down:'<path d="M6 9l6 6 6-6"/>',script:'<path d="M6 3h13v15a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3v-1h10v2M6 3v14M10 8h5M10 12h5"/>',radio:'<circle cx="12" cy="12" r="2"/><path d="M8 8a6 6 0 0 0 0 8M16 8a6 6 0 0 1 0 8M5 5a10 10 0 0 0 0 14M19 5a10 10 0 0 1 0 14"/>'};
const ic=n=>`<svg viewBox="0 0 24 24" aria-hidden="true">${P[n]}</svg>`;
const fmt=s=>String(Math.floor(s/60)).padStart(2,0)+":"+String(s%60).padStart(2,0);
const S={phase:"login",status:"Active",reason:"",page:"Home",tab:"Customer Details",min:false,voice:true,call:null,dispo:false,pick:null,joined:false,results:[],queue:[],last:null,tour:-1};
let landing=null,clock=Date.now();

function side(){
 const ses=S.phase==="session",paused=S.status==="Paused";
 const items=ses?[["Home","home"],["Leads","users"]]:[["Home","home"],["Messages","msg"],["Meetings","cam"],["Dashboard","bars"],["Voicemail","vm"],["Leads","users"],["Call Logs","phone"],["Schedule","cal"],["Settings","gear"]];
 $("#side").hidden=S.phase==="login";$("#phone").hidden=!ses;
 $("#side").className=S.min?"min":"";
 $("#side").innerHTML=`<div class="brand"><span class="logo">${ic("head")}</span><span class="t">Morpheus Pulse<br><span class="small">Training copy</span></span><button data-a="min" aria-label="Toggle sidebar">${ic("panel")}</button></div>
 <div id="camp" class="t"><b>${ses?"ACA CAMP 2027":"No Campaign"}</b>${ses?'<br><span class="small">Ratio Mode</span>':""}</div>
 <div id="status"><button id="statusBtn" data-a="menu" aria-label="Status: ${S.status}"><span class="dot ${paused?"p":""}"></span><span class="t">${S.status}${paused?" — "+S.reason:""}</span>${ic("down")}</button>
 <div id="statusMenu" hidden><button data-a="active"><span class="dot"></span>Active</button><button data-a="pause"><span class="dot p"></span>Paused</button></div></div>
 <nav>${items.map(([n,i])=>`<button data-page="${n}" title="${n}" class="${S.page===n?"on":""}">${ic(i)}<span class="t">${n}</span></button>`).join("")}</nav>
 <div id="user"><span class="t"><b>Trainee</b><br></span><button class="sec" data-a="logout" title="Log out">${S.min?"⏻":"Log out"}</button></div>`;
}
function field(l,k,span,extra=""){return `<label style="grid-column:span ${span}">${l}<input data-f="${k}" autocomplete="off" ${extra}></label>`}
function main(){
 const m=$("#main");
 if(S.phase==="login"){m.innerHTML=`<div class="center"><form class="box" id="loginF"><div class="round">${ic("head")}</div><h1>Morpheus Pulse</h1><p>Training copy: sign in to start practising</p>
 <label>Username<input value="trainee" readonly></label><br><label>Password<input value="Not needed for practice" disabled></label><p style="margin-top:10px"><b>Never type your real dialer password here.</b></p><button class="primary" style="width:100%">Sign In</button></form></div>`;return}
 if(S.page!=="Home"){m.innerHTML=`<div class="empty"><strong>${S.page}</strong><br>This page has not been added to the training copy yet.</div>`;return}
 if(S.phase==="start"){m.innerHTML=`<div class="center"><form class="box" id="startF"><div class="round">${ic("radio")}</div><h1>Start Your Session</h1><p>Pick a campaign to log in.</p><label>CAMPAIGN<select><option>ACA CAMP 2027 · ratio</option></select></label><p class="small" style="text-align:left;margin:12px 0">Ratio dialer — calls are auto-placed to leads; no inbound queues.</p><div style="text-align:right"><button class="primary">Start Session</button></div></form></div>`;return}
 m.innerHTML=`<div class="tabs" role="tablist">${["Customer Details","Script","Parked Calls"].map(t=>`<button role="tab" aria-selected="${S.tab===t}" data-tab="${t}">${t}</button>`).join("")}</div>
 <div id="form">${field("Title","title",2,'placeholder="Mr."')}${field("First Name","first",4)}${field("Middle Name","mid",3)}${field("Last Name","last",3)}
 <label style="grid-column:span 6">Phone<span class="phone"><input value="+ 1" readonly aria-label="Country code"><input data-f="phone" readonly></span></label>${field("Mobile","mobile",6)}
 ${field("State","state",4)}${field("ZIP Code","zip",4)}${field("Age","age",4)}${field("Address 1","a1",12)}${field("Address 2","a2",6)}${field("Address 3","a3",6)}${field("City","city",4)}${field("Email","email",4)}${field("Province","prov",4)}
 <label style="grid-column:span 3">Gender<select data-f="gender"><option value="">Select</option><option>Male</option><option>Female</option><option>Other</option></select></label>
 <label style="grid-column:span 12">Comments<textarea data-f="comments" rows="3"></textarea></label></div>
 <div id="script" class="empty">${ic("script")}<br>No script is set for this campaign</div>
 <div id="parked" class="empty"><strong>No parked calls</strong><br>Calls you park will appear here to unpark.</div><div id="coach"></div>`;
 tabs();fill();
}
function tabs(){document.querySelectorAll("[data-tab]").forEach(b=>{const on=b.dataset.tab===S.tab;b.className=on?"on":"";b.setAttribute("aria-selected",on)});
 if(!$("#form"))return;$("#form").hidden=S.tab!=="Customer Details";$("#script").hidden=S.tab!=="Script";$("#parked").hidden=S.tab!=="Parked Calls"}
function fill(){document.querySelectorAll("[data-f]").forEach(e=>e.value=S.call?(S.call.sc[e.dataset.f]||""):"")}
function keys(dis){const L=["","ABC","DEF","GHI","JKL","MNO","PQRS","TUV","WXYZ","","+",""];return `<div class="keys">${[..."123456789*0#"].map((k,i)=>`<button ${dis?"disabled":""}>${k}<small>${L[i]}</small></button>`).join("")}</div>`}
function phone(){
 if(S.phase!=="session")return;const c=S.call;
 let h=`<div class="ph"><div class="row" style="gap:6px;flex-wrap:nowrap">${ic("phone")}<b>PHONE</b><span class="pill">Registered</span><span class="pill ${S.joined?"":"o"}">${S.joined?"In conference":"Joining audio…"}</span></div><div>Ext: 0000</div>${c?`<div class="small">CID: ${c.sc.phone}</div>`:""}<div class="small">Session: practice</div></div><div class="pb">`;
 const dtmf='<div class="row" style="flex-wrap:nowrap"><input disabled placeholder="Digits, e.g. 1#" aria-label="Digits"><button class="primary" style="padding:7px 9px;white-space:nowrap" disabled>Send DTMF</button></div>';
 const idle=`${keys(1)}<div class="small">Manual dialing is not enabled for this campaign.</div><div class="ctl" id="idleCtl"><button data-a="mute">${ic("mic")}Mute</button><button disabled>${ic("head")}Park</button><button disabled>${ic("swap")}Transfer</button><button disabled>${ic("cal")}Schedule</button></div>`;
 const who=c?`<div class="big">${c.sc.first} ${c.sc.last}</div><div class="big">${c.sc.phone}</div>`:"";
 if(!c)h+=`<div class="pulse"><span class="dot"></span></div><b>Ratio dialer active</b><p class="small">Calls are being placed automatically. Stay on Active to receive the next one.</p>${idle}`;
 else if(S.dispo)h+=`${who}<div class="small">Talk ${fmt(c.talk)}</div>${idle}`;
 else if(c.dead)h+=`${who}<div class="time">${fmt(c.talk)}</div><div class="small">Talk ${fmt(c.talk)}</div><div class="dead" id="deadBox"><b>● ON DEAD CALL</b><div class="n" data-t="dead">${fmt(c.deadT)}</div><small>Customer hung up · NORMAL_CLEARING</small></div><button class="wide dialp" data-a="transfer">Dial / Transfer a party</button><button class="wide endw" id="endD" data-a="end">${ic("end")}End &amp; Dispose</button><div class="warn">The customer has hung up, so tones cannot be sent.</div>${keys(1)}${dtmf}`;
 else h+=`${who}<div class="time" data-t="talk">${fmt(c.talk)}</div><div class="small">${c.hold?"ON HOLD":"TALKING"}</div><div class="ctl live" id="liveCtl"><button data-a="mute" class="${c.muted?"bad":""}">${ic(c.muted?"micx":"mic")}${c.muted?"Unmute":"Mute"}</button><button data-a="transfer" id="trB">${ic("swap")}Transfer</button><button data-a="hold" class="${c.hold?"bad":""}">${ic("hold")}${c.hold?"Resume":"Hold"}</button><button class="end" data-a="end" id="endB">${ic("end")}End</button></div>
 <div class="legs" id="legs"><h3>${ic("users")}Call legs (2)</h3><div class="leg">${c.sc.phone} <span class="tag">Customer</span> <span class="small" data-t="talk">${fmt(c.talk)}</span></div><div class="leg">♛ Trainee (ext 0000) <span class="tag">Host</span> <span class="small" data-t="talk">${fmt(c.talk)}</span></div></div><div class="warn">Keypad tones are turned off for your campaign.</div>${keys(1)}${dtmf}`;
 $("#phone").innerHTML=h+"</div>";
}
function coach(){
 const e=$("#coach");if(!e)return;const c=S.call;let h="<h2>Practice coach (not part of the real dialer)</h2>";
 if(c){const last=c.line>=c.sc.lines.length-1;
  h+=c.sc.lines.slice(0,c.line+1).map(l=>`<div class="line"><b>Customer:</b> ${l}</div>`).join("");
  if(c.dead)h+="<p>The customer hung up. Click <b>End &amp; Dispose</b> to open the disposition page.</p>";
  else if(c.muted)h+="<p>You are <b>muted</b>, so the customer can't hear you. Click Unmute before you speak.</p>";
  else if(c.hold)h+="<p>The customer is <b>on hold</b>. Click Resume to continue.</p>";
  else if(!last||c.sc.hangup)h+='<p>Say your reply out loud, then continue.</p><button class="sec" data-a="next">I replied, continue</button>';
  else h+="<p>Finish the call the right way: write any notes, transfer if needed, then click <b>End</b> to open the disposition page.</p>";
 }else{
  if(S.last)h+=`<div class="line"><b>${S.last.ok?"✓ Correct":"✗ Needs work"}: ${S.last.name}</b><br>You chose <b>${S.last.got}</b>. ${S.last.ok?"":"Expected <b>"+S.last.want+"</b>. "}${S.last.note}</div>`;
  h+=S.status==="Active"?"<p>Waiting for the next call. It will land by itself in a few seconds.</p>":"<p>You are paused, so no calls will land. Open the status menu and choose <b>Active</b> to receive a call.</p>";
 }
 e.innerHTML=h;
}
function dispoView(){
 const live=S.dispo;
 if(!live){if($("#dispoM"))$("#modal").innerHTML="";return}
 $("#modal").innerHTML=`<div class="shade"><div class="modal" id="dispoM" role="dialog" aria-modal="true" aria-label="Dispose the Call"><h2>Dispose the Call</h2><div class="small" style="font-size:14px">Select a disposition to continue — this call cannot be closed without one. Double-click one to submit it straight away, skipping Pause After Disposition.</div><div class="grid">${DISPOS.map((d,i)=>`<button data-d="${i}">${d}</button>`).join("")}</div><label class="row"><input type="checkbox" id="pad"> Pause After Disposition</label><button class="primary" id="doD" disabled>Dispose</button></div></div>`;
 $("#dispoM button").focus();
}
function render(all){side();if(all)main();phone();coach();dispoView();if(!S.call||S.dispo)$("#transfer").hidden=true}
function toast(t,g){const d=document.createElement("div");d.textContent=t;if(g)d.className="g";$("#toast").append(d);while($("#toast").children.length>2)$("#toast").firstChild.remove();setTimeout(()=>d.remove(),3200)}
let ac;function beep(){if(!S.voice)return;try{ac=ac||new AudioContext();[0,.25].forEach(t=>{const o=ac.createOscillator(),g=ac.createGain();o.frequency.value=660;g.gain.value=.08;o.connect(g).connect(ac.destination);o.start(ac.currentTime+t);o.stop(ac.currentTime+t+.15)})}catch(e){}}
function hush(){if(window.speechSynthesis)speechSynthesis.cancel()}
function speak(){const c=S.call;if(!c||!S.voice||S.tour>=0||!window.speechSynthesis)return;const t=c.sc.lines[c.line];if(t[0]==="(")return;hush();const u=new SpeechSynthesisUtterance(t);u.lang=c.sc.lang||"en-US";speechSynthesis.speak(u)}
function schedule(){clearTimeout(landing);if(S.phase==="session"&&S.status==="Active"&&!S.call&&S.tour<0)landing=setTimeout(()=>land(),2500+Math.random()*2500)}
function nextSc(){if(!S.queue.length)S.queue=SCENARIOS.map((_,i)=>i).sort(()=>Math.random()-.5);return S.queue.pop()}
function land(i){
 clearTimeout(landing);if(S.call)return;
 const sc=SCENARIOS[i===undefined?nextSc():i];S.page="Home";S.tab="Customer Details";S.last=null;S.joined=true;
 S.call={sc,talk:0,deadT:0,line:0,muted:false,hold:false,dead:false,moved:false};
 render(true);if(S.tour<0){toast("Incoming call — "+sc.phone);beep();setTimeout(speak,700)}
}
function endCall(){if(!S.call||S.dispo)return;S.call.comment=($('[data-f="comments"]')||{}).value||"";hush();S.dispo=true;S.pick=null;render()}
function submit(dbl){
 if(S.pick===null)return;const c=S.call,got=DISPOS[S.pick],pause=!dbl&&$("#pad").checked,notes=[];let ok=got===c.sc.want;
 if(c.sc.need==="transfer"&&!c.moved){ok=false;notes.push("Use Transfer to connect this customer before you dispose the call.")}
 if(c.sc.need==="comment"&&!c.comment.trim()){ok=false;notes.push("Write the callback day and time in Comments.")}
 S.last={name:c.sc.name,got,want:c.sc.want,ok,note:notes.join(" "),talk:c.talk};S.results.push(S.last);
 S.call=null;S.dispo=false;if(pause){S.status="Paused";S.reason="BREAK"}
 render(true);toast("Call disposed: "+got,1);schedule();
}
function openTransfer(){
 const t=$("#transfer");t.hidden=false;
 t.innerHTML=`<header><div><b>Transfer Call</b><div class="small">Pick a direction, choose a target, then the transfer action.</div></div><button data-a="closeT" aria-label="Close" style="padding:4px 9px">✕</button></header><section><b class="small">EXTERNAL</b><label>Phone<span class="phone"><input value="1" readonly aria-label="Country code"><input id="tNum" placeholder="Number" inputmode="tel"></span></label><label>Campaign Numbers<select id="tPre"><option value="">— select a preset —</option>${PRESETS.map(p=>`<option>${p}</option>`).join("")}</select></label><div class="row"><button class="primary" data-a="doT">Transfer (practice)</button><span class="small">The real transfer buttons may look different.</span></div></section>`;
}
function results(){
 const r=S.results,ok=r.filter(x=>x.ok).length;
 $("#modal").innerHTML=`<div class="shade"><div class="modal" role="dialog" aria-modal="true"><h2>My results: ${ok} of ${r.length} correct</h2>${r.length?`<table><tr><th>Call</th><th>You chose</th><th>Expected</th><th></th></tr>${r.map(x=>`<tr><td>${x.name}</td><td>${x.got}</td><td>${x.want}</td><td>${x.ok?"✓":"✗"}</td></tr>`).join("")}</table>`:"<p>No calls finished yet.</p>"}<p class="small">Results are cleared when this page is closed or refreshed.</p><button class="primary" data-a="closeM">Close</button></div></div>`;
}
function chooser(){
 $("#modal").innerHTML=`<div class="shade"><div class="modal" role="dialog" aria-modal="true"><h2>Choose a practice call</h2><div class="grid">${SCENARIOS.map((s,i)=>`<button data-sc="${i}">${s.name}</button>`).join("")}</div><button class="primary" data-a="closeM">Cancel</button></div></div>`;
}
/* Tour */
const idleT=()=>{S.call=null;S.dispo=false;render(true)},liveT=()=>{S.call=null;S.dispo=false;land(0)};
const TOUR=[
["#camp","Campaign","Shows the campaign you are logged in to and its mode. In Ratio Mode the dialer places the calls for you.",idleT],
["#statusBtn","Your status","Active means calls can land. Paused means no new calls. Right after login you are on “Paused — LOGIN”, so switch to Active when you are ready.",idleT],
["#main .tabs","Main tabs","Customer Details shows the lead. Script shows the campaign script if one is set. Parked Calls lists the calls you have parked.",idleT],
["#phone .ph","Phone connection","“Registered” and “In conference” mean your phone is connected. If you see “No audio”, fix your headset or microphone before going Active.",idleT],
["#idleCtl","Buttons between calls","Park, Transfer and Schedule are greyed out until they can be used.",idleT],
["#form","A call lands","You don't click answer. The call connects by itself and the customer's details fill in here. Check them and type notes in Comments.",liveT],
["#liveCtl","Call controls","Mute stops the customer hearing you. Hold makes them wait. Transfer sends them to someone else. End finishes the call.",liveT],
["#legs","Call legs","Everyone on the call. You are the Host, and the other line is the Customer.",liveT],
["#deadBox","Dead call","If the customer hangs up first you see this red box. You are not free for the next call until you dispose this one.",()=>{liveT();S.call.dead=true;render()}],
["#endD","End & Dispose","Click this to close a dead call and open the disposition page.",()=>{liveT();S.call.dead=true;render()}],
["#dispoM","Disposition page","Pick the result that matches the call, then click Dispose. Double-clicking a result submits it at once. Tick “Pause After Disposition” first if you need a break.",()=>{liveT();S.dispo=true;render()}]];
function tour(n){
 S.tour=n;clearTimeout(landing);const t=$("#tour");
 if(n<0||n>=TOUR.length){t.innerHTML="";S.tour=-1;S.call=null;S.dispo=false;S.status="Paused";S.reason="LOGIN";render(true);return}
 const [sel,h,p,go]=TOUR[n];$("#modal").innerHTML="";go();const el=$(sel);el.scrollIntoView({block:"nearest"});const r=el.getBoundingClientRect();
 t.innerHTML=`<div id="block"></div><div id="ring" style="left:${r.left-4}px;top:${r.top-4}px;width:${r.width+8}px;height:${r.height+8}px"></div><div id="tip" role="dialog" aria-label="Tour"><h3>${h}</h3><p>${p}</p><div class="row"><span style="margin-right:auto">${n+1} / ${TOUR.length}</span><button id="tx">Exit</button>${n?'<button id="tb">Back</button>':""}<button id="tn">${n===TOUR.length-1?"Finish":"Next"}</button></div></div>`;
 const b=$("#tip"),w=320,H=b.offsetHeight;let x=r.right+16,y=r.top;if(x+w>innerWidth-8)x=r.left-w-16;if(x<8){x=innerWidth-w-24;y=innerHeight-H-20}
 b.style.left=x+"px";b.style.top=Math.max(8,Math.min(y,innerHeight-H-12))+"px";
 $("#tx").onclick=()=>tour(-1);$("#tn").onclick=()=>tour(n+1);if(n)$("#tb").onclick=()=>tour(n-1);$("#tn").focus();
}
function ready(){if(S.phase!=="session"){S.phase="session";S.status="Paused";S.reason="LOGIN";S.joined=true;S.page="Home"}}
const busy=()=>{if(S.call){toast("Finish and dispose the current call first");return true}};
const A={
 min(){S.min=!S.min;side()},
 menu(){const m=$("#statusMenu");m.hidden=!m.hidden},
 active(){S.status="Active";S.reason="";side();coach();schedule()},
 pause(){S.status="Paused";S.reason="BREAK";clearTimeout(landing);side();coach()},
 logout(){if(busy())return;clearTimeout(landing);Object.assign(S,{phase:"login",page:"Home",status:"Active",joined:false,last:null});render(true)},
 mute(){const c=S.call;if(!c||S.dispo){toast("Mute works during a call in this training copy");return}c.muted=!c.muted;toast(c.muted?"Muted":"Unmuted");phone();coach()},
 hold(){S.call.hold=!S.call.hold;hush();toast(S.call.hold?"Call on hold":"Call resumed");phone();coach()},
 transfer:openTransfer,closeT(){$("#transfer").hidden=true},
 doT(){if(!$("#tPre").value&&$("#tNum").value.replace(/\D/g,"").length<10){toast("Choose a preset or type a 10-digit number");return}
  if(S.call.dead){toast("The customer has already hung up");return}
  if(S.call.line<S.call.sc.lines.length-1){toast("Hear the customer out before you transfer");return}S.call.moved=true;toast("Call transferred",1);endCall()},
 end:endCall,
 next(){const c=S.call;if(c.line<c.sc.lines.length-1){c.line++;speak()}else if(c.sc.hangup){c.dead=true;hush();phone()}coach()},
 closeM(){$("#modal").innerHTML="";schedule()}
};
document.addEventListener("click",e=>{
 const b=e.target.closest("button");if(!e.target.closest("#status")&&$("#statusMenu"))$("#statusMenu").hidden=true;if(!b)return;const d=b.dataset;
 if(d.a){A[d.a]();return}
 if(d.page){S.page=d.page;if(S.call&&d.page!=="Home"){S.page="Home";toast("Finish the call before leaving Home")}else{side();main();coach()}}
 if(d.tab){S.tab=d.tab;tabs()}
 if(d.d!==undefined){S.pick=+d.d;document.querySelectorAll("[data-d]").forEach(x=>x.className=x===b?"on":"");$("#doD").disabled=false}
 if(d.sc!==undefined){$("#modal").innerHTML="";S.status="Active";S.reason="";land(+d.sc)}
 if(b.id==="doD")submit(false);
});
document.addEventListener("dblclick",e=>{const b=e.target.closest("[data-d]");if(b){S.pick=+b.dataset.d;submit(true)}});
document.addEventListener("submit",e=>{e.preventDefault();
 if(e.target.id==="loginF"){S.phase="start";render(true);toast("Softphone registered",1)}
 else if(e.target.id==="startF"){ready();S.joined=false;render(true);toast("Logged into ACA CAMP 2027",1);setTimeout(()=>{S.joined=true;phone()},1500)}});
$("#bTour").onclick=()=>{if(busy())return;ready();tour(0)};
$("#bNext").onclick=()=>{if(busy())return;clearTimeout(landing);ready();render(true);chooser()};
$("#bRes").onclick=()=>{if(S.dispo){toast("Dispose the call first");return}if(!S.call)clearTimeout(landing);results()};
$("#bVoice").onclick=e=>{S.voice=!S.voice;hush();e.target.textContent="Voice: "+(S.voice?"on":"off")};
$("#bTheme").onclick=()=>document.body.classList.toggle("dark");
setInterval(()=>{const c=S.call;if(!c||S.dispo||S.tour>=0)return;if(c.dead)c.deadT++;else c.talk++;document.querySelectorAll("[data-t]").forEach(e=>e.textContent=fmt(e.dataset.t==="dead"?c.deadT:c.talk))},1000);
render(true);
</script>
</body>
</html>
"""

# Hide Streamlit's own spacing and header so the dialer fills the whole window.
st.markdown(
    """
    <style>
    header[data-testid="stHeader"], footer {display: none;}
    .stMainBlockContainer, .block-container {padding: 0 !important; max-width: 100% !important;}
    [data-testid="stVerticalBlock"] {gap: 0 !important;}
    .stApp, [data-testid="stMain"] {overflow: hidden;}
    iframe {display: block; width: 100% !important; height: 100vh !important; border: 0;}
    </style>
    """,
    unsafe_allow_html=True,
)

st.iframe(DIALER_HTML, height=900)
