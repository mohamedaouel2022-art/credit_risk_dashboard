import json
import streamlit as st

_JS = r"""
(() => {
    if (window.__crIntro) return;
    window.__crIntro = true;

    const o = document.createElement("div");
    o.id = "cr-intro";

    o.innerHTML = `
    <style>
    #cr-intro {
        position:fixed;
        inset:0;
        z-index:2147483647;
        display:flex;
        flex-direction:column;
        align-items:center;
        justify-content:center;
        gap:clamp(12px,2vh,22px);
        padding:30px;
        text-align:center;
        overflow:hidden;
        background:#F4F7FB;
        font-family:Inter,Arial,sans-serif;
        opacity:1;
        transition:opacity .7s ease;
    }

    #cr-intro .bg {
        position:absolute;
        inset:-15%;
        z-index:0;
        pointer-events:none;
        background:
          radial-gradient(circle at 20% 25%,rgba(0,168,143,.15),transparent 38%),
          radial-gradient(circle at 80% 75%,rgba(245,180,0,.10),transparent 35%),
          #F4F7FB;
        animation:cr-drift 24s ease-in-out infinite alternate;
    }

    @keyframes cr-drift {
        from {transform:translate(-3%,-2%) scale(1)}
        to {transform:translate(3%,3%) rotate(5deg) scale(1.12)}
    }

    #cr-intro canvas.net {
        position:absolute;
        inset:0;
        z-index:1;
        width:100%;
        height:100%;
        pointer-events:none;
    }

    #cr-intro > *:not(.bg):not(.net):not(.grain) {
        position:relative;
        z-index:2;
    }

    #cr-intro canvas.globe {
        width:min(340px,66vw,37vh);
        height:auto;
        flex:none;
    }

    #cr-intro .n {
        color:#0B2545;
        font-size:clamp(1.55rem,5.2vw,3.45rem);
        font-weight:750;
        letter-spacing:.09em;
        line-height:1.12;
        max-width:100%;
    }

    #cr-intro .n span {
        color:#F5B400;
        font-style:italic;
    }

    #cr-intro .s {
        color:#13427A;
        font-size:clamp(.8rem,1.25vw,.96rem);
        letter-spacing:.025em;
        line-height:1.5;
        max-width:760px;
        padding:0 12px;
    }

    #cr-intro .ticker {
        width:min(850px,88vw);
        height:34px;
        display:flex;
        align-items:center;
        overflow:hidden;
        white-space:nowrap;
        mask-image:linear-gradient(
            90deg,transparent,#000 8%,#000 92%,transparent
        );
    }

    #cr-intro .ticker-track {
        display:flex;
        width:max-content;
        flex:none;
        animation:cr-roll 34s linear infinite;
        will-change:transform;
    }

    #cr-intro .ticker-group {
        display:flex;
        align-items:center;
        gap:42px;
        padding-right:42px;
        flex:none;
    }

    #cr-intro .ticker span {
        display:inline-flex;
        align-items:center;
        gap:10px;
        color:#13427A;
        font-size:11px;
        font-weight:700;
        letter-spacing:2px;
        text-transform:uppercase;
    }

    #cr-intro .ticker span:before {
        content:"◆";
        color:#00A88F;
        font-size:8px;
    }

    @keyframes cr-roll {
        from {transform:translateX(0)}
        to {transform:translateX(-50%)}
    }

    #cr-intro .bar {
        width:min(520px,80vw);
        height:3px;
        background:#C9D3E0;
        flex:none;
    }

    #cr-intro .bar i {
        display:block;
        height:100%;
        width:0;
        background:linear-gradient(90deg,#13427A,#00A88F,#F5B400);
    }

    #cr-intro .m {
        color:#5B6B82;
        font-size:12px;
        min-height:18px;
        letter-spacing:1.2px;
        text-transform:uppercase;
    }

    #cr-intro .enter {
        margin-top:5px;
        padding:11px 27px;
        border:1px solid #00A88F;
        border-radius:5px;
        background:transparent;
        color:#13427A;
        font-size:11px;
        font-weight:700;
        letter-spacing:2px;
        cursor:pointer;
        transition:all .25s ease;
    }

    #cr-intro .enter:hover {
        background:#13427A;
        color:white;
        border-color:#13427A;
        transform:translateY(-2px);
    }

    #cr-intro .n {font-weight:800;letter-spacing:-.02em}
    #cr-intro .n span {font-style:normal;background:linear-gradient(100deg,#13427A,#00A88F);-webkit-background-clip:text;background-clip:text;color:transparent}
    #cr-intro .s {color:#5B6B82;font-size:clamp(.9rem,1.4vw,1.08rem)}
    #cr-intro .bar {border-radius:999px;overflow:hidden;height:5px;width:min(420px,76vw);background:#DCE4EF}
    #cr-intro .m {text-transform:none;letter-spacing:.02em;font-size:13px}
    #cr-intro .enter {border:0;border-radius:12px;color:#fff;font-size:14px;letter-spacing:.02em;padding:12px 30px;background:linear-gradient(120deg,#13427A,#00A88F);box-shadow:0 8px 22px rgba(11,37,69,.22)}
    #cr-intro .enter:hover {background:linear-gradient(120deg,#0B2545,#0B8F7B)}

    /* film grain */
    #cr-intro > .grain {position:absolute;inset:-200px;z-index:3;pointer-events:none;opacity:.18;animation:cr-grain .5s steps(5) infinite}
    @keyframes cr-grain {0%,100%{transform:translate(0,0)}20%{transform:translate(-70px,40px)}40%{transform:translate(50px,-90px)}60%{transform:translate(-30px,-50px)}80%{transform:translate(90px,30px)}}
    #cr-curtain {position:fixed;inset:0;z-index:2147483647;display:flex;pointer-events:none}
    #cr-curtain i {flex:1;margin-right:-1px;transform:translateY(101%)}
    /* pieces arrive one after another */
    @keyframes cr-in {from{opacity:0;transform:translateY(26px) scale(.96);filter:blur(10px)}to{opacity:1;transform:none;filter:none}}
    #cr-intro .globe,#cr-intro .n,#cr-intro .s,#cr-intro .ticker,#cr-intro .bar,#cr-intro .m,#cr-intro .enter {animation:cr-in .9s cubic-bezier(.2,.8,.2,1) backwards}
    #cr-intro .n {animation-delay:.25s}
    #cr-intro .s {animation-delay:.45s}
    #cr-intro .ticker {animation-delay:.65s}
    #cr-intro .bar,#cr-intro .m {animation-delay:.85s}
    #cr-intro .enter {position:relative;overflow:hidden;min-width:170px;animation:cr-in .9s cubic-bezier(.2,.8,.2,1) 1.05s backwards,cr-pulse 2.2s ease-out 2s infinite}
    #cr-intro .enter::after {content:"";position:absolute;top:0;bottom:0;width:45%;left:-60%;transform:skewX(-20deg);
        background:linear-gradient(90deg,transparent,rgba(255,255,255,.45),transparent);animation:cr-shine 2.8s ease-in-out 2s infinite}
    @keyframes cr-pulse {0%{box-shadow:0 0 0 0 rgba(0,168,143,.45)}70%,100%{box-shadow:0 0 0 14px rgba(0,168,143,0)}}
    @keyframes cr-shine {45%,100%{left:120%}}
    /* same moving shine as the dashboard banner title, in navy for the light background */
    #cr-intro .n {
        background:linear-gradient(100deg,#0B2545 0%,#0B2545 38%,rgba(11,37,69,.3) 50%,#0B2545 62%,#0B2545 100%);
        background-size:250% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-fill-color:transparent;
        animation:cr-in .9s cubic-bezier(.2,.8,.2,1) .25s backwards,cr-title 6s linear infinite}
    #cr-intro .n span {background:none;color:inherit}
    @keyframes cr-title {from{background-position:150% 0}to{background-position:-150% 0}}

    @media(max-width:600px) {
        #cr-intro {gap:13px;padding:18px}
        #cr-intro .ticker {width:92vw}
        #cr-intro .ticker-group {gap:25px;padding-right:25px}
        #cr-intro .n {letter-spacing:.04em}
    }

    @media(max-height:700px) {
        #cr-intro {gap:9px}
        #cr-intro canvas.globe {width:min(240px,27vh,50vw)}
    }

    @media(prefers-reduced-motion:reduce) {
        #cr-intro .bg,
        #cr-intro .ticker-track,
        #cr-intro > .grain,
        #cr-intro > *,
        #cr-intro .enter,
        #cr-intro .enter::after {animation:none}
    }
    </style>

    <div class="bg"></div>
    <div class="grain"></div>
    <canvas class="net"></canvas>
    <canvas class="globe" width="680" height="680"></canvas>

    <div class="n">CREDIT RISK <span>DASHBOARD</span></div>

    <div class="s">
        Understand borrower risk. Compare models. Make better lending decisions.
    </div>

    <div class="ticker">
        <div class="ticker-track">
            <div class="ticker-group">
                <span>Credit Scoring</span>
                <span>Default Probability</span>
                <span>Logistic Regression</span>
                <span>Gradient Boosting</span>
                <span>Risk Segmentation</span>
                <span>Model Performance</span>
                <span>Loan Decision Support</span>
            </div>
            <div class="ticker-group" aria-hidden="true">
                <span>Credit Scoring</span>
                <span>Default Probability</span>
                <span>Logistic Regression</span>
                <span>Gradient Boosting</span>
                <span>Risk Segmentation</span>
                <span>Model Performance</span>
                <span>Loan Decision Support</span>
            </div>
        </div>
    </div>

    <div class="bar"><i></i></div>
    <div class="m">Initializing dashboard...</div>
    <button class="enter">Enter</button>
    `;

    document.body.appendChild(o);

    // Noise tile drawn in the browser, so it looks the same everywhere
    const tile=document.createElement("canvas");
    tile.width=tile.height=200;
    const tc=tile.getContext("2d"), px=tc.createImageData(200,200);
    for(let i=0;i<px.data.length;i+=4) {
        px.data[i]=px.data[i+1]=px.data[i+2]=Math.random()*255;
        px.data[i+3]=255;
    }
    tc.putImageData(px,0,0);
    const grain=o.querySelector(".grain");
    grain.style.backgroundImage="url("+tile.toDataURL()+")";
    grain.style.mixBlendMode="multiply";

    // EARTH GLOBE
    const canvas = o.querySelector(".globe");
    const c = canvas.getContext("2d");
    const C = 340;
    const R = 190;
    const rad = Math.PI / 180;

    const reduced = matchMedia(
        "(prefers-reduced-motion: reduce)"
    ).matches;

    function dot(x,y,r,color) {
        c.fillStyle = color;
        c.beginPath();
        c.arc(x,y,r,0,Math.PI*2);
        c.fill();
    }

    function draw(ms) {
        if (!o.isConnected) return;

        const t = reduced ? 0 : ms/1000;
        c.clearRect(0,0,680,680);

        const glow = c.createRadialGradient(
            C,C,R*.7,C,C,R*1.3
        );
        glow.addColorStop(0,"rgba(0,168,143,.22)");
        glow.addColorStop(1,"rgba(0,168,143,0)");

        dot(C,C,R*1.3,glow);
        dot(C,C,R,"#0B2545");

        const tilt = 18*rad;

        // Procedural dotted globe
        for(let lat=-78;lat<=78;lat+=4) {
            for(let lon=-180;lon<=180;lon+=4) {
                const l=(lon+t*14)*rad;
                const p=lat*rad;

                const x=Math.cos(p)*Math.sin(l);
                const y0=Math.sin(p);
                const z0=Math.cos(p)*Math.cos(l);

                const y=y0*Math.cos(tilt)-z0*Math.sin(tilt);
                const z=y0*Math.sin(tilt)+z0*Math.cos(tilt);

                if(z>0) {
                    dot(
                        C+R*x,
                        C-R*y,
                        1.1+1.5*z,
                        `rgba(95,225,205,${.25+.75*z})`
                    );
                }
            }
        }

        // Orbital rings
        [
            [232,.5,"#13427A"],
            [272,-.32,"#00A88F"],
            [312,.2,"#F5B400"]
        ].forEach(([r,v,color],i)=>{
            c.strokeStyle=color;
            c.globalAlpha=.35;
            c.lineWidth=2;
            c.beginPath();
            c.arc(C,C,r,0,Math.PI*2);
            c.stroke();
            c.globalAlpha=1;

            const a=t*v+i*2.1;
            c.shadowColor=color;
            c.shadowBlur=18;
            dot(
                C+r*Math.cos(a),
                C+r*Math.sin(a),
                8,
                color
            );
            c.shadowBlur=0;
        });

        requestAnimationFrame(draw);
    }

    requestAnimationFrame(draw);

    // LIVE PARTICLE NETWORK BACKGROUND
    const net=o.querySelector(".net");
    const n=net.getContext("2d");
    const mouse={x:-999,y:-999};

    const particles=Array.from(
        {length:innerWidth<768?30:75},
        ()=>({
            x:Math.random()*innerWidth,
            y:Math.random()*innerHeight,
            vx:(Math.random()-.5)*.55,
            vy:(Math.random()-.5)*.55
        })
    );

    o.addEventListener("mousemove",e=>{
        mouse.x=e.clientX;
        mouse.y=e.clientY;
    });

    function resize() {
        const dpr=window.devicePixelRatio||1;
        net.width=Math.round(innerWidth*dpr);
        net.height=Math.round(innerHeight*dpr);
        net.style.width=innerWidth+"px";
        net.style.height=innerHeight+"px";
        n.setTransform(dpr,0,0,dpr,0,0);
    }

    resize();
    window.addEventListener("resize",resize);

    function network() {
        if(!o.isConnected) return;

        n.clearRect(0,0,innerWidth,innerHeight);

        particles.forEach((p,i)=>{
            if(!reduced) {
                p.x+=p.vx;
                p.y+=p.vy;
            }

            if(p.x<0||p.x>innerWidth) p.vx*=-1;
            if(p.y<0||p.y>innerHeight) p.vy*=-1;

            n.fillStyle="rgba(0,168,143,.75)";
            n.beginPath();
            n.arc(p.x,p.y,3,0,Math.PI*2);
            n.fill();

            for(let j=i+1;j<particles.length;j++) {
                const q=particles[j];
                const d=Math.hypot(p.x-q.x,p.y-q.y);

                if(d<135) {
                    n.strokeStyle=
                        `rgba(19,66,122,${.3*(1-d/135)})`;
                    n.beginPath();
                    n.moveTo(p.x,p.y);
                    n.lineTo(q.x,q.y);
                    n.stroke();
                }
            }

            const d=Math.hypot(p.x-mouse.x,p.y-mouse.y);
            if(d<170) {
                n.strokeStyle=
                    `rgba(0,168,143,${.4*(1-d/170)})`;
                n.beginPath();
                n.moveTo(p.x,p.y);
                n.lineTo(mouse.x,mouse.y);
                n.stroke();
            }
        });

        requestAnimationFrame(network);
    }

    requestAnimationFrame(network);

    // LOADING BAR AND STATUS
    const bar=o.querySelector(".bar i");
    const msg=o.querySelector(".m");

    const steps=[
        "Loading loan data",
        "Preparing the risk models",
        "Building the acceptance strategy",
        "Your dashboard is ready"
    ];

    let closed=false;
    const duration=8000;
    const start=performance.now();

    function close() {
        if(closed) return;
        closed=true;

        clearInterval(timer);
        if(reduced) {
            o.remove();
            window.__crIntro=false;
            return;
        }

        // Columns rise one by one, cover the intro, then lift to show the dashboard
        const curtain=document.createElement("div");
        curtain.id="cr-curtain";
        const colors=["#0B2545","#0E305A","#13427A","#0F5F80","#0B7B7F","#00A88F"];
        colors.forEach(color=>{
            const strip=document.createElement("i");
            strip.style.background=color;
            curtain.appendChild(strip);
        });
        o.appendChild(curtain);
        document.body.appendChild(curtain);

        const sweep=(from,to)=>[...curtain.children].map((strip,i)=>strip.animate(
            [{transform:from},{transform:to}],
            {duration:600,delay:i*90,easing:"cubic-bezier(.7,0,.2,1)",fill:"both"}
        ).finished);

        Promise.all(sweep("translateY(101%)","translateY(0)")).then(()=>{
            o.remove();
            return Promise.all(sweep("translateY(0)","translateY(-101%)"));
        }).then(()=>{
            curtain.remove();
            window.__crIntro=false;
        });
    }

    const timer=setInterval(()=>{
        const progress=Math.min(
            (performance.now()-start)/duration,1
        );

        bar.style.width=(progress*100)+"%";

        msg.textContent=
            steps[Math.min(3,Math.floor(progress*4))];

        if(progress>=1) {
            clearInterval(timer);
            msg.textContent="Your dashboard is ready";
        }
    },50);

    o.querySelector(".enter").addEventListener("click",()=>{
        if(closed) return;
        msg.textContent="Opening your dashboard...";
        bar.style.width="100%";
        close();
    });

(function guide(){
  const g=document.createElement('button'); g.type='button'; g.setAttribute('aria-label','Open the controls');
  g.innerHTML=`<style>
#cr-guide{position:fixed;left:30px;top:44px;z-index:999990;display:none;flex-direction:column;align-items:center;gap:6px;border:0;background:none;padding:0;cursor:pointer;animation:cr-bob 1.6s ease-in-out infinite}
#cr-guide b{position:absolute;left:52px;top:8px;color:#0B2545;border-radius:16px;padding:8px 13px;font:700 12px/1.2 Inter,sans-serif;white-space:nowrap;background:radial-gradient(circle at 35% 20%,#fff 0%,#eef3f9 60%,#cfdaea 100%);border:1px solid #d7e1ee;box-shadow:inset 0 -3px 6px rgba(120,145,180,.22),inset 0 2px 3px #fff,0 6px 14px rgba(11,37,69,.14)}
#cr-guide b::before{content:"";position:absolute;left:-3px;bottom:-4px;width:11px;height:11px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#cfdaea);box-shadow:0 3px 6px rgba(11,37,69,.14)}
#cr-guide b::after{content:"";position:absolute;left:-8px;bottom:-11px;width:6px;height:6px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#c3d0e3);box-shadow:0 2px 4px rgba(11,37,69,.14)}
#cr-guide .arm{transform-origin:18px 49px;animation:cr-wave 1.1s ease-in-out infinite}
@keyframes cr-bob{50%{transform:translateY(-3px)}}
@keyframes cr-wave{50%{transform:translateY(-4px)}}
@media (prefers-reduced-motion:reduce){#cr-guide,#cr-guide .arm{animation:none}}
</style><svg width="64" height="76" viewBox="0 0 64 76" style="overflow:visible" aria-hidden="true"><defs>
<radialGradient id="cr-w" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff"/><stop offset=".65" stop-color="#e6edf6"/><stop offset="1" stop-color="#a9b9d0"/></radialGradient>
<linearGradient id="cr-v" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b3a63"/><stop offset="1" stop-color="#050d1c"/></linearGradient></defs>
<ellipse cx="32" cy="73" rx="15" ry="2.5" fill="#0B2545" opacity=".15"/>
<g class="arm"><path d="M18 50Q2 45 6 18" stroke="#0B2545" stroke-width="3" fill="none"/><ellipse cx="7" cy="14" rx="7" ry="6.5" fill="url(#cr-w)" transform="rotate(-25 7 14)"/></g>
<path d="M46 49q9 3 9 11" stroke="#0B2545" stroke-width="3" fill="none"/><circle cx="55" cy="62" r="5" fill="url(#cr-w)"/>
<path d="M17 46h30q0 22-15 22T17 46z" fill="url(#cr-w)"/><circle cx="32" cy="55" r="3.5" fill="#00A88F"/>
<rect x="8" y="10" width="48" height="36" rx="17" fill="url(#cr-w)"/><rect x="14" y="17" width="36" height="22" rx="10" fill="url(#cr-v)"/>
<path d="M19 22q6-4 16-3" stroke="#fff" stroke-width="1.5" opacity=".35" fill="none" stroke-linecap="round"/>
<path d="M22 28q3-5 6 0M36 28q3-5 6 0M28 33q4 3 8 0" stroke="#6ff0ff" stroke-width="2.4" fill="none" stroke-linecap="round"/>
<path d="M32 10V5" stroke="#0B2545" stroke-width="2"/><circle cx="32" cy="4" r="3.5" fill="#00A88F"/></svg><b>Click here</b>`;
  g.id='cr-guide'; document.body.appendChild(g);
  const find=()=>document.querySelector('[data-testid="stExpandSidebarButton"],[data-testid="stSidebarCollapsedControl"] button,[data-testid="collapsedControl"] button');
  g.onclick=()=>{const b=find(); b && b.click();};
  setInterval(()=>{const b=find(); g.style.display = b && b.getClientRects().length && !document.getElementById('cr-intro') ? 'flex' : 'none';},300);
})();

})();
"""


def show_intro():
    # The frame only runs a script, so take its container out of the page layout.
    st.html("<style>.st-key-cr_intro_frame{position:absolute;width:0;height:0;overflow:hidden}</style>")
    st.container(key="cr_intro_frame").iframe(
        "<script>"
        "const s=parent.document.createElement('script');"
        "s.textContent=" + json.dumps(_JS).replace("</", "<\\/") + ";"
        "parent.document.body.appendChild(s);"
        "</script>",
        height=1,
    )
