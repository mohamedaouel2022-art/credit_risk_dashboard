
"""Credit Risk Dashboard introduction screen."""
import json
import streamlit.components.v1 as components

_JS = r"""(() => {
if (window.__crIntro) return;
window.__crIntro = true;

const D = [[-72,-53],[-75,-50],[-70,-50],[-72,-48],[-68,-48],[-73,-45],[-70,-45],[-66,-45],[171,-45],[-71,-42],[-67,-42],[148,-42],[-72,-39],[-68,-39],[-64,-39],[174,-39],[-72,-36],[-69,-36],[-65,-36],[-62,-36],[-58,-36],[140,-36],[144,-36],[147,-36],[-69,-34],[-66,-34],[-62,-34],[-59,-34],[-56,-34],[18,-34],[22,-34],[25,-34],[116,-34],[119,-34],[123,-34],[136,-34],[139,-34],[143,-34],[146,-34],[149,-34],[-69,-31],[-66,-31],[-63,-31],[-59,-31],[-56,-31],[-53,-31],[19,-31],[22,-31],[25,-31],[29,-31],[117,-31],[120,-31],[123,-31],[126,-31],[130,-31],[133,-31],[136,-31],[139,-31],[143,-31],[146,-31],[149,-31],[152,-31],[-69,-28],[-66,-28],[-63,-28],[-59,-28],[-56,-28],[-53,-28],[-50,-28],[17,-28],[20,-28],[23,-28],[26,-28],[29,-28],[32,-28],[115,-28],[118,-28],[121,-28],[124,-28],[128,-28],[131,-28],[134,-28],[137,-28],[140,-28],[143,-28],[147,-28],[150,-28],[153,-28],[-69,-25],[-66,-25],[-62,-25],[-59,-25],[-56,-25],[-53,-25],[-50,-25],[15,-25],[18,-25],[21,-25],[24,-25],[27,-25],[30,-25],[46,-25],[114,-25],[117,-25],[120,-25],[123,-25],[126,-25],[129,-25],[133,-25],[136,-25],[139,-25],[142,-25],[145,-25],[148,-25],[151,-25],[-68,-22],[-65,-22],[-62,-22],[-59,-22],[-56,-22],[-53,-22],[-50,-22],[-47,-22],[-44,-22],[17,-22],[20,-22],[23,-22],[26,-22],[29,-22],[32,-22],[35,-22],[44,-22],[47,-22],[117,-22],[120,-22],[123,-22],[126,-22],[129,-22],[132,-22],[135,-22],[138,-22],[141,-22],[144,-22],[147,-22],[-70,-20],[-67,-20],[-64,-20],[-61,-20],[-58,-20],[-55,-20],[-52,-20],[-49,-20],[-46,-20],[-43,-20],[-40,-20],[13,-20],[16,-20],[19,-20],[22,-20],[25,-20],[28,-20],[31,-20],[34,-20],[46,-20],[49,-20],[123,-20],[126,-20],[129,-20],[132,-20],[135,-20],[138,-20],[141,-20],[144,-20],[147,-20],[-72,-17],[-69,-17],[-66,-17],[-63,-17],[-60,-17],[-57,-17],[-54,-17],[-51,-17],[-48,-17],[-45,-17],[-43,-17],[-40,-17],[13,-17],[16,-17],[19,-17],[22,-17],[25,-17],[28,-17],[31,-17],[34,-17],[36,-17],[45,-17],[48,-17],[124,-17],[127,-17],[130,-17],[133,-17],[136,-17],[142,-17],[145,-17],[-76,-14],[-73,-14],[-70,-14],[-67,-14],[-65,-14],[-62,-14],[-59,-14],[-56,-14],[-53,-14],[-50,-14],[-47,-14],[-44,-14],[-41,-14],[13,-14],[16,-14],[19,-14],[22,-14],[25,-14],[28,-14],[31,-14],[34,-14],[36,-14],[39,-14],[132,-14],[135,-14],[143,-14],[-77,-11],[-74,-11],[-72,-11],[-69,-11],[-66,-11],[-63,-11],[-60,-11],[-57,-11],[-54,-11],[-52,-11],[-49,-11],[-46,-11],[-43,-11],[-40,-11],[-37,-11],[14,-11],[17,-11],[20,-11],[23,-11],[26,-11],[28,-11],[31,-11],[34,-11],[37,-11],[40,-11],[143,-11],[-78,-8],[-75,-8],[-72,-8],[-70,-8],[-67,-8],[-64,-8],[-61,-8],[-58,-8],[-55,-8],[-53,-8],[-50,-8],[-47,-8],[-44,-8],[-41,-8],[-38,-8],[-36,-8],[15,-8],[18,-8],[21,-8],[24,-8],[27,-8],[29,-8],[32,-8],[35,-8],[38,-8],[114,-8],[143,-8],[-79,-6],[-76,-6],[-73,-6],[-70,-6],[-67,-6],[-65,-6],[-62,-6],[-59,-6],[-56,-6],[-53,-6],[-51,-6],[-48,-6],[-45,-6],[-42,-6],[-39,-6],[-37,-6],[14,-6],[17,-6],[20,-6],[23,-6],[25,-6],[28,-6],[31,-6],[34,-6],[37,-6],[141,-6],[144,-6],[149,-6],[155,-6],[-79,-3],[-76,-3],[-73,-3],[-71,-3],[-68,-3],[-65,-3],[-62,-3],[-59,-3],[-57,-3],[-54,-3],[-51,-3],[-48,-3],[-45,-3],[-43,-3],[11,-3],[13,-3],[16,-3],[19,-3],[22,-3],[25,-3],[27,-3],[30,-3],[33,-3],[36,-3],[39,-3],[103,-3],[112,-3],[114,-3],[120,-3],[134,-3],[137,-3],[140,-3],[-79,0],[-76,0],[-74,0],[-71,0],[-68,0],[-65,0],[-62,0],[-60,0],[-57,0],[-54,0],[-51,0],[10,0],[13,0],[16,0],[19,0],[22,0],[24,0],[27,0],[30,0],[33,0],[36,0],[38,0],[41,0],[100,0],[103,0],[111,0],[114,0],[117,0],[128,0],[-76,3],[-73,3],[-71,3],[-68,3],[-65,3],[-62,3],[-59,3],[-57,3],[-54,3],[-51,3],[11,3],[13,3],[16,3],[19,3],[22,3],[25,3],[27,3],[30,3],[33,3],[36,3],[39,3],[41,3],[44,3],[98,3],[103,3],[114,3],[117,3],[-76,6],[-73,6],[-70,6],[-67,6],[-65,6],[-62,6],[-59,6],[-56,6],[-8,6],[-6,6],[-3,6],[0,6],[6,6],[8,6],[11,6],[14,6],[17,6],[20,6],[23,6],[25,6],[28,6],[31,6],[34,6],[37,6],[39,6],[42,6],[45,6],[48,6],[101,6],[118,6],[-81,8],[-78,8],[-75,8],[-72,8],[-70,8],[-67,8],[-64,8],[-61,8],[-13,8],[-10,8],[-7,8],[-5,8],[-2,8],[1,8],[4,8],[7,8],[10,8],[12,8],[15,8],[18,8],[21,8],[24,8],[27,8],[29,8],[32,8],[35,8],[38,8],[41,8],[44,8],[46,8],[49,8],[78,8],[80,8],[100,8],[126,8],[-86,11],[-69,11],[-14,11],[-12,11],[-9,11],[-6,11],[-3,11],[0,11],[3,11],[6,11],[8,11],[11,11],[14,11],[17,11],[20,11],[23,11],[26,11],[28,11],[31,11],[34,11],[37,11],[40,11],[43,11],[48,11],[77,11],[80,11],[105,11],[108,11],[123,11],[125,11],[-91,14],[-88,14],[-85,14],[-16,14],[-13,14],[-10,14],[-7,14],[-4,14],[-1,14],[2,14],[5,14],[8,14],[10,14],[13,14],[16,14],[19,14],[22,14],[25,14],[28,14],[31,14],[34,14],[36,14],[39,14],[45,14],[77,14],[80,14],[100,14],[103,14],[106,14],[109,14],[123,14],[-98,17],[-95,17],[-92,17],[-89,17],[-16,17],[-13,17],[-10,17],[-7,17],[-5,17],[-2,17],[1,17],[4,17],[7,17],[10,17],[13,17],[16,17],[19,17],[22,17],[25,17],[28,17],[31,17],[34,17],[36,17],[45,17],[48,17],[51,17],[74,17],[77,17],[80,17],[95,17],[98,17],[101,17],[104,17],[107,17],[121,17],[-103,20],[-100,20],[-97,20],[-88,20],[-73,20],[-70,20],[-14,20],[-11,20],[-8,20],[-5,20],[-2,20],[1,20],[4,20],[7,20],[10,20],[13,20],[16,20],[19,20],[22,20],[25,20],[28,20],[31,20],[34,20],[37,20],[43,20],[46,20],[49,20],[52,20],[55,20],[76,20],[79,20],[82,20],[85,20],[96,20],[99,20],[102,20],[105,20],[-104,22],[-101,22],[-98,22],[-80,22],[-13,22],[-10,22],[-7,22],[-4,22],[-1,22],[2,22],[5,22],[8,22],[11,22],[14,22],[17,22],[20,22],[23,22],[26,22],[29,22],[32,22],[35,22],[41,22],[44,22],[47,22],[50,22],[53,22],[56,22],[59,22],[71,22],[74,22],[77,22],[80,22],[83,22],[87,22],[90,22],[93,22],[96,22],[99,22],[102,22],[105,22],[108,22],[111,22],[-112,25],[-106,25],[-103,25],[-100,25],[-81,25],[-13,25],[-10,25],[-7,25],[-4,25],[-1,25],[3,25],[6,25],[9,25],[12,25],[15,25],[18,25],[21,25],[24,25],[27,25],[30,25],[34,25],[40,25],[43,25],[46,25],[49,25],[55,25],[61,25],[68,25],[71,25],[74,25],[77,25],[80,25],[83,25],[86,25],[89,25],[92,25],[95,25],[99,25],[102,25],[105,25],[108,25],[111,25],[114,25],[117,25],[-113,28],[-110,28],[-107,28],[-104,28],[-101,28],[-98,28],[-82,28],[-12,28],[-9,28],[-6,28],[-2,28],[1,28],[4,28],[7,28],[10,28],[13,28],[17,28],[20,28],[23,28],[26,28],[29,28],[32,28],[36,28],[39,28],[42,28],[45,28],[48,28],[51,28],[55,28],[58,28],[61,28],[64,28],[67,28],[71,28],[74,28],[77,28],[80,28],[83,28],[86,28],[90,28],[93,28],[96,28],[99,28],[102,28],[105,28],[109,28],[112,28],[115,28],[118,28],[-115,31],[-112,31],[-108,31],[-105,31],[-102,31],[-99,31],[-95,31],[-92,31],[-89,31],[-85,31],[-82,31],[-7,31],[-4,31],[-1,31],[3,31],[6,31],[9,31],[12,31],[16,31],[22,31],[25,31],[29,31],[32,31],[35,31],[38,31],[42,31],[45,31],[48,31],[51,31],[55,31],[58,31],[61,31],[64,31],[68,31],[71,31],[74,31],[78,31],[81,31],[84,31],[87,31],[91,31],[94,31],[97,31],[100,31],[104,31],[107,31],[110,31],[113,31],[117,31],[120,31],[-116,34],[-113,34],[-109,34],[-106,34],[-103,34],[-99,34],[-96,34],[-93,34],[-89,34],[-86,34],[-83,34],[-79,34],[-5,34],[-2,34],[2,34],[5,34],[8,34],[39,34],[42,34],[45,34],[49,34],[52,34],[55,34],[59,34],[62,34],[65,34],[69,34],[72,34],[75,34],[79,34],[82,34],[86,34],[89,34],[92,34],[96,34],[99,34],[102,34],[106,34],[109,34],[112,34],[116,34],[119,34],[133,34],[-121,36],[-117,36],[-114,36],[-110,36],[-107,36],[-103,36],[-100,36],[-97,36],[-93,36],[-90,36],[-86,36],[-83,36],[-79,36],[-6,36],[1,36],[4,36],[8,36],[32,36],[39,36],[43,36],[46,36],[50,36],[53,36],[57,36],[60,36],[64,36],[67,36],[70,36],[74,36],[77,36],[81,36],[84,36],[88,36],[91,36],[95,36],[98,36],[102,36],[105,36],[109,36],[112,36],[116,36],[119,36],[137,36],[140,36],[-122,39],[-119,39],[-115,39],[-111,39],[-108,39],[-104,39],[-101,39],[-97,39],[-93,39],[-90,39],[-86,39],[-82,39],[-79,39],[-7,39],[-3,39],[22,39],[30,39],[33,39],[37,39],[40,39],[44,39],[48,39],[55,39],[58,39],[62,39],[66,39],[69,39],[73,39],[77,39],[80,39],[84,39],[87,39],[91,39],[95,39],[98,39],[102,39],[105,39],[109,39],[113,39],[116,39],[127,39],[142,39],[-123,42],[-120,42],[-116,42],[-112,42],[-108,42],[-105,42],[-101,42],[-97,42],[-93,42],[-90,42],[-86,42],[-82,42],[-78,42],[-75,42],[-71,42],[-7,42],[-3,42],[1,42],[12,42],[20,42],[23,42],[27,42],[35,42],[42,42],[46,42],[57,42],[61,42],[65,42],[69,42],[72,42],[76,42],[80,42],[84,42],[88,42],[91,42],[95,42],[99,42],[103,42],[106,42],[110,42],[114,42],[118,42],[121,42],[125,42],[129,42],[140,42],[-121,45],[-117,45],[-113,45],[-109,45],[-105,45],[-101,45],[-97,45],[-93,45],[-89,45],[-85,45],[-81,45],[-77,45],[-73,45],[-70,45],[2,45],[5,45],[9,45],[17,45],[21,45],[25,45],[41,45],[45,45],[53,45],[57,45],[61,45],[65,45],[69,45],[73,45],[76,45],[80,45],[84,45],[88,45],[92,45],[96,45],[100,45],[104,45],[108,45],[112,45],[116,45],[120,45],[124,45],[128,45],[132,45],[136,45],[-122,48],[-118,48],[-114,48],[-109,48],[-105,48],[-101,48],[-97,48],[-93,48],[-89,48],[-84,48],[-80,48],[-76,48],[-72,48],[-68,48],[-55,48],[-1,48],[3,48],[7,48],[11,48],[15,48],[19,48],[23,48],[28,48],[32,48],[36,48],[40,48],[44,48],[48,48],[53,48],[57,48],[61,48],[65,48],[69,48],[73,48],[77,48],[82,48],[86,48],[90,48],[94,48],[98,48],[102,48],[107,48],[111,48],[115,48],[119,48],[123,48],[127,48],[131,48],[136,48],[-127,50],[-123,50],[-119,50],[-114,50],[-110,50],[-105,50],[-101,50],[-97,50],[-92,50],[-88,50],[-83,50],[-79,50],[-75,50],[-70,50],[-66,50],[-61,50],[-57,50],[-4,50],[4,50],[9,50],[13,50],[18,50],[22,50],[26,50],[31,50],[35,50],[40,50],[44,50],[48,50],[53,50],[57,50],[62,50],[66,50],[70,50],[75,50],[79,50],[84,50],[88,50],[92,50],[97,50],[101,50],[106,50],[110,50],[114,50],[119,50],[123,50],[127,50],[132,50],[136,50],[-129,53],[-124,53],[-119,53],[-115,53],[-110,53],[-105,53],[-101,53],[-96,53],[-91,53],[-87,53],[-77,53],[-72,53],[-68,53],[-63,53],[-58,53],[-7,53],[-2,53],[7,53],[12,53],[16,53],[21,53],[26,53],[30,53],[35,53],[40,53],[44,53],[49,53],[54,53],[58,53],[63,53],[68,53],[73,53],[78,53],[83,53],[88,53],[93,53],[98,53],[103,53],[108,53],[113,53],[118,53],[123,53],[128,53],[133,53],[138,53],[-162,62],[-156,62],[-151,62],[-145,62],[-139,62],[-133,62],[-127,62],[-121,62],[-115,62],[-109,62],[-103,62],[-98,62],[-74,62],[-45,62],[8,62],[14,62],[26,62],[32,62],[38,62],[44,62],[50,62],[55,62],[61,62],[67,62],[73,62],[79,62],[85,62],[91,62],[97,62],[103,62],[108,62],[114,62],[120,62],[126,62],[132,62],[138,62],[144,62],[150,62],[156,62],[161,62],[167,62],[173,62],[-174,64],[-161,64],[-154,64],[-148,64],[-141,64],[-135,64],[-128,64],[-122,64],[-115,64],[-109,64],[-102,64],[-96,64],[-89,64],[-83,64],[-76,64],[-70,64],[-50,64],[-44,64],[-18,64],[14,64],[21,64],[27,64],[34,64],[40,64],[47,64],[53,64],[60,64],[66,64],[73,64],[79,64],[86,64],[92,64],[99,64],[105,64],[112,64],[118,64],[125,64],[131,64],[138,64],[144,64],[150,64],[157,64],[163,64],[170,64],[176,64],[-173,67],[-166,67],[-79,67],[-57,67],[-28,67],[-21,67],[-14,67],[-7,67],[1,67],[8,67],[73,67],[-155,70],[-147,70],[-131,70],[-115,70],[-106,70],[-98,70],[-82,70],[-74,70],[-49,70],[-41,70],[-33,70],[-24,70],[25,70],[82,70],[90,70],[98,70],[107,70],[115,70],[123,70],[131,70],[139,70],[147,70],[156,70],[-123,73],[-95,73],[-85,73],[-47,73],[-38,73],[-28,73],[85,73],[95,73],[104,73],[114,73],[123,73],[-113,76],[-90,76],[-57,76],[-46,76],[-34,76],[-23,76],[100,76],[111,76],[145,76],[-102,78],[-90,78],[-79,78],[-68,78],[-57,78],[-46,78],[-34,78],[-23,78],[-79,81],[-68,81],[-57,81],[-46,81],[-34,81],[-23,81]];

const o = document.createElement('div');
o.id = 'cr-intro';
o.setAttribute('role','dialog');
o.setAttribute('aria-label','Introduction');

o.innerHTML = `<style>
#cr-intro{position:fixed;inset:0;z-index:2147483647;display:flex;flex-direction:column;align-items:center;justify-content:safe center;gap:2.2vh;padding:16px;text-align:center;overflow:auto;background:#F4F7FB;font-family:Inter,sans-serif;transition:opacity .7s}
#cr-intro>*{position:relative}
#cr-intro>.bg{position:fixed;inset:-15%;filter:blur(30px);animation:cr-drift 24s ease-in-out infinite alternate;background:radial-gradient(circle at 20% 25%,rgba(0,168,143,.20),transparent 38%),radial-gradient(circle at 80% 70%,rgba(19,66,122,.22),transparent 40%),radial-gradient(circle at 60% 15%,rgba(245,180,0,.12),transparent 30%)}
@keyframes cr-drift{from{transform:translate(-3%,-2%) scale(1)}to{transform:translate(3%,3%) rotate(8deg) scale(1.12)}}
@media(prefers-reduced-motion:reduce){#cr-intro>.bg{animation:none}}
#cr-intro>.net{position:fixed;inset:0;width:100%;height:100%;pointer-events:none}
#cr-intro canvas.globe{width:min(340px,80vw,40vh);aspect-ratio:1;flex:none}
#cr-intro .n{color:#0B2545;font-size:clamp(1.7rem,6vw,3.6rem);font-weight:700;letter-spacing:.28em;padding-left:.28em}
#cr-intro .s{color:#13427A;font-size:clamp(.78rem,1.2vw,.92rem);letter-spacing:.035em;line-height:1.5;max-width:760px;padding:0 12px}
#cr-intro .ticker{width:min(850px,88vw);height:32px;overflow:hidden;white-space:nowrap;display:flex;align-items:center;mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent)}
#cr-intro .ticker-track{display:flex;width:max-content;flex:none;animation:cr-roll 34s linear infinite;will-change:transform}
#cr-intro .ticker-group{display:flex;align-items:center;gap:38px;padding-right:38px;flex:none}
#cr-intro .ticker span{display:inline-flex;align-items:center;gap:9px;color:#13427A;font-size:11px;font-weight:700;letter-spacing:1.7px;text-transform:uppercase}
#cr-intro .ticker span:before{content:'◆';color:#00A88F;font-size:8px}
@keyframes cr-roll{from{transform:translateX(0)}to{transform:translateX(-50%)}}
#cr-intro .bar{width:min(520px,80vw);height:3px;background:#C9D3E0;flex:none}
#cr-intro .bar i{display:block;height:100%;width:0;background:linear-gradient(90deg,#13427A,#00A88F)}
#cr-intro .m{color:#5B6B82;font-size:.9rem;min-height:1.3em}
#cr-intro .enter{margin-top:4px;padding:10px 25px;border:1px solid #00A88F;border-radius:5px;background:transparent;color:#13427A;font-size:11px;font-weight:700;letter-spacing:2px;cursor:pointer;transition:all .2s ease}
#cr-intro .enter:hover{background:#13427A;color:#fff;border-color:#13427A;transform:translateY(-2px)}
@media(max-width:600px){#cr-intro .ticker{width:92vw}#cr-intro .ticker-group{gap:24px;padding-right:24px}}
@media(prefers-reduced-motion:reduce){#cr-intro .ticker-track{animation:none}}
</style>
<div class="bg"></div>
<canvas class="net"></canvas>
<canvas class="globe" width="680" height="680"></canvas>
<div class="n">CREDIT RISK DASHBOARD</div>
<div class="s">Understand borrower risk. Compare models. Make better lending decisions.</div>
<div class="ticker"><div class="ticker-track">
<div class="ticker-group"><span>Credit Scoring</span><span>Default Probability</span><span>Logistic Regression</span><span>XGBoost</span><span>Risk Segmentation</span><span>Model Performance</span><span>Loan Decision Support</span></div>
<div class="ticker-group" aria-hidden="true"><span>Credit Scoring</span><span>Default Probability</span><span>Logistic Regression</span><span>XGBoost</span><span>Risk Segmentation</span><span>Model Performance</span><span>Loan Decision Support</span></div>
</div></div>
<div class="bar"><i></i></div>
<div class="m" aria-live="polite">Initializing dashboard...</div>
<button class="enter" type="button">ENTER →</button>`;

document.body.appendChild(o);

const c = o.querySelector('.globe').getContext('2d');
const R = 190, C = 340, rad = Math.PI/180;
const still = matchMedia('(prefers-reduced-motion: reduce)').matches;

function dot(x,y,r,col){
    c.fillStyle=col;
    c.beginPath();
    c.arc(x,y,r,0,7);
    c.fill();
}

function draw(ms){
    if(!o.isConnected)return;
    const t=still?0:ms/1000;
    c.clearRect(0,0,680,680);

    const g=c.createRadialGradient(C,C,R*.8,C,C,R*1.25);
    g.addColorStop(0,'rgba(0,168,143,.25)');
    g.addColorStop(1,'rgba(0,168,143,0)');
    dot(C,C,R*1.25,g);
    dot(C,C,R,'#0B2545');

    const tilt=18*rad;
    for(const [lo,la] of D){
        const l=(lo+t*14)*rad,p=la*rad;
        const x=Math.cos(p)*Math.sin(l);
        const y0=Math.sin(p),z0=Math.cos(p)*Math.cos(l);
        const y=y0*Math.cos(tilt)-z0*Math.sin(tilt);
        const z=y0*Math.sin(tilt)+z0*Math.cos(tilt);
        if(z>0){
            dot(C+R*x,C-R*y,1.3+1.6*z,
                `rgba(95,225,205,${.25+.75*z})`);
        }
    }

    [[232,.5,'#13427A'],[272,-.32,'#00A88F'],[312,.2,'#F5B400']]
    .forEach(([r,v,col],i)=>{
        c.strokeStyle=col;
        c.globalAlpha=.35;
        c.lineWidth=2;
        c.beginPath();
        c.arc(C,C,r,0,7);
        c.stroke();
        c.globalAlpha=1;
        const a=t*v+i*2.1;
        c.shadowColor=col;
        c.shadowBlur=22;
        dot(C+r*Math.cos(a),C+r*Math.sin(a),8,col);
        c.shadowBlur=0;
    });
    requestAnimationFrame(draw);
}
requestAnimationFrame(draw);

// Interactive live particle network
const nv=o.querySelector('.net');
const n=nv.getContext('2d');
const mouse={x:-999,y:-999};

o.addEventListener('mousemove',e=>{
    mouse.x=e.clientX;
    mouse.y=e.clientY;
});

const P=Array.from(
    {length:innerWidth<768?28:60},
    ()=>({
        x:Math.random()*innerWidth,
        y:Math.random()*innerHeight,
        vx:(Math.random()-.5)*.6,
        vy:(Math.random()-.5)*.6
    })
);

function line(a,b,max,rgb,al){
    const d=Math.hypot(a.x-b.x,a.y-b.y);
    if(d<max){
        n.strokeStyle=`rgba(${rgb},${al*(1-d/max)})`;
        n.beginPath();
        n.moveTo(a.x,a.y);
        n.lineTo(b.x,b.y);
        n.stroke();
    }
}

(function net(){
    if(!o.isConnected)return;
    if(nv.width!==innerWidth||nv.height!==innerHeight){
        nv.width=innerWidth;
        nv.height=innerHeight;
    }
    n.clearRect(0,0,nv.width,nv.height);
    P.forEach((a,i)=>{
        if(!still){a.x+=a.vx;a.y+=a.vy;}
        if(a.x<0||a.x>nv.width)a.vx*=-1;
        if(a.y<0||a.y>nv.height)a.vy*=-1;
        n.fillStyle='rgba(0,168,143,.7)';
        n.beginPath();
        n.arc(a.x,a.y,2,0,7);
        n.fill();
        for(let j=i+1;j<P.length;j++){
            line(a,P[j],130,'19,66,122',.35);
        }
        line(a,mouse,170,'0,168,143',.55);
    });
    requestAnimationFrame(net);
})();

// Loading completes, but the intro stays until ENTER is clicked.
const bar=o.querySelector('.bar i');
const msg=o.querySelector('.m');
const steps=[
    'Loading loan data',
    'Preparing the risk models',
    'Building the acceptance strategy',
    'Your dashboard is ready'
];

let closing=false;
const start=performance.now();

function close(){
    if(closing)return;
    closing=true;
    clearInterval(id);
    o.style.opacity=0;
    setTimeout(()=>{
        o.remove();
        window.__crIntro=false;
    },700);
}

const id=setInterval(()=>{
    const f=Math.min((performance.now()-start)/8000,1);
    bar.style.width=f*100+'%';
    msg.textContent=steps[Math.min(3,Math.floor(f*4))];

    if(f>=1){
        clearInterval(id);
        msg.textContent='Your dashboard is ready';
    }
},50);

o.querySelector('.enter').addEventListener('click',()=>{
    if(closing)return;
    msg.textContent='Opening your dashboard...';
    bar.style.width='100%';
    close();
});

// Original small animated robot avatar and sidebar guide
(function guide(){
    const g=document.createElement('button');
    g.type='button';
    g.setAttribute('aria-label','Open the controls');

    g.innerHTML=`<style>
#cr-guide{position:fixed;left:30px;top:44px;z-index:999990;display:none;flex-direction:column;align-items:center;gap:6px;border:0;background:none;padding:0;cursor:pointer;animation:cr-bob 1.6s ease-in-out infinite}
#cr-guide b{position:absolute;left:52px;top:8px;color:#0B2545;border-radius:16px;padding:8px 13px;font:700 12px/1.2 Inter,sans-serif;white-space:nowrap;background:radial-gradient(circle at 35% 20%,#fff 0%,#eef3f9 60%,#cfdaea 100%);border:1px solid #d7e1ee;box-shadow:inset 0 -3px 6px rgba(120,145,180,.22),inset 0 2px 3px #fff,0 6px 14px rgba(11,37,69,.14)}
#cr-guide b::before{content:"";position:absolute;left:-3px;bottom:-4px;width:11px;height:11px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#cfdaea);box-shadow:0 3px 6px rgba(11,37,69,.14)}
#cr-guide b::after{content:"";position:absolute;left:-8px;bottom:-11px;width:6px;height:6px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#c3d0e3);box-shadow:0 2px 4px rgba(11,37,69,.14)}
#cr-guide .arm{transform-origin:18px 49px;animation:cr-wave 1.1s ease-in-out infinite}
@keyframes cr-bob{50%{transform:translateY(-3px)}}
@keyframes cr-wave{50%{transform:translateY(-4px)}}
@media(prefers-reduced-motion:reduce){#cr-guide,#cr-guide .arm{animation:none}}
</style>
<svg width="64" height="76" viewBox="0 0 64 76" style="overflow:visible" aria-hidden="true">
<defs>
<radialGradient id="cr-w" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff"/><stop offset=".65" stop-color="#e6edf6"/><stop offset="1" stop-color="#a9b9d0"/></radialGradient>
<linearGradient id="cr-v" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b3a63"/><stop offset="1" stop-color="#050d1c"/></linearGradient>
</defs>
<ellipse cx="32" cy="73" rx="15" ry="2.5" fill="#0B2545" opacity=".15"/>
<g class="arm"><path d="M18 50Q2 45 6 18" stroke="#0B2545" stroke-width="3" fill="none"/><ellipse cx="7" cy="14" rx="7" ry="6.5" fill="url(#cr-w)" transform="rotate(-25 7 14)"/></g>
<path d="M46 49q9 3 9 11" stroke="#0B2545" stroke-width="3" fill="none"/><circle cx="55" cy="62" r="5" fill="url(#cr-w)"/>
<path d="M17 46h30q0 22-15 22T17 46z" fill="url(#cr-w)"/><circle cx="32" cy="55" r="3.5" fill="#00A88F"/>
<rect x="8" y="10" width="48" height="36" rx="17" fill="url(#cr-w)"/><rect x="14" y="17" width="36" height="22" rx="10" fill="url(#cr-v)"/>
<path d="M19 22q6-4 16-3" stroke="#fff" stroke-width="1.5" opacity=".35" fill="none" stroke-linecap="round"/>
<path d="M22 28q3-5 6 0M36 28q3-5 6 0M28 33q4 3 8 0" stroke="#6ff0ff" stroke-width="2.4" fill="none" stroke-linecap="round"/>
<path d="M32 10V5" stroke="#0B2545" stroke-width="2"/>
<circle cx="32" cy="4" r="3.5" fill="#00A88F"/>
</svg><b>Click here</b>`;

    g.id='cr-guide';
    document.body.appendChild(g);

    const find=()=>document.querySelector(
        '[data-testid="stExpandSidebarButton"],' +
        '[data-testid="stSidebarCollapsedControl"] button,' +
        '[data-testid="collapsedControl"] button'
    );

    g.onclick=()=>{
        const b=find();
        if(b)b.click();
    };

    setInterval(()=>{
        const b=find();
        g.style.display=
            b && b.getClientRects().length &&
            !document.getElementById('cr-intro')
            ?'flex':'none';
    },300);
})();
})();
"""


def show_intro():
    components.html(
        "<script>"
        "const s=parent.document.createElement('script');"
        "s.textContent=" + json.dumps(_JS).replace("</", "<\\/") + ";"
        "parent.document.body.appendChild(s);"
        "</script>",
        height=0,
    )
