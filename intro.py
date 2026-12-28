import json
import streamlit.components.v1 as components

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

    #cr-intro > *:not(.bg):not(.net) {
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
        #cr-intro .ticker-track {animation:none}
    }
    </style>

    <div class="bg"></div>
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
                <span>XGBoost</span>
                <span>Risk Segmentation</span>
                <span>Model Performance</span>
                <span>Loan Decision Support</span>
            </div>
            <div class="ticker-group" aria-hidden="true">
                <span>Credit Scoring</span>
                <span>Default Probability</span>
                <span>Logistic Regression</span>
                <span>XGBoost</span>
                <span>Risk Segmentation</span>
                <span>Model Performance</span>
                <span>Loan Decision Support</span>
            </div>
        </div>
    </div>

    <div class="bar"><i></i></div>
    <div class="m">Initializing dashboard...</div>
    <button class="enter">ENTER →</button>
    `;

    document.body.appendChild(o);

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
                5,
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
            n.arc(p.x,p.y,2,0,Math.PI*2);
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
        o.style.opacity="0";

        setTimeout(()=>{
            o.remove();
            window.__crIntro=false;
        },700);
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
