<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 340" width="840" height="340">
  <defs>
    <filter id="boltGlow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="4.5" result="blur1" />
      <feGaussianBlur stdDeviation="11" result="blur2" />
      <feMerge>
        <feMergeNode in="blur2" />
        <feMergeNode in="blur1" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>
    <radialGradient id="impactGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.95" />
      <stop offset="25%" stop-color="#38bdf8" stop-opacity="0.75" />
      <stop offset="60%" stop-color="#2563eb" stop-opacity="0.25" />
      <stop offset="100%" stop-color="#0d1117" stop-opacity="0" />
    </radialGradient>
    <clipPath id="winClip">
      <rect x="1" y="1" width="838" height="338" rx="12" />
    </clipPath>
  </defs>

  <style>
    .mono { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 13.5px; }
    .tab  { font-size: 12.5px; fill: #e6edf3; }
    .ln   { fill: #484f58; font-size: 12.5px; }
    .cm   { fill: #8b949e; font-style: italic; }
    .kw   { fill: #ff7b72; font-weight: 600; }
    .sym  { fill: #d2a8ff; }
    .lbl  { fill: #79c0ff; }
    .str  { fill: #a5d6ff; }
    .num  { fill: #ffa657; }

    /* Calm blinking cursor */
    .cursor { animation: cur 1s steps(1, end) infinite; }
    @keyframes cur {
      0%, 49% { opacity: 1; }
      50%, 100% { opacity: 0; }
    }

    /* Sudden double-flicker lightning strike */
    .bolt {
      opacity: 0;
      animation: strike 5.5s linear infinite;
    }
    @keyframes strike {
      0%, 51%   { opacity: 0; }
      52%       { opacity: 1; }
      53.2%     { opacity: 0.15; }
      54.5%     { opacity: 1; }
      56.5%     { opacity: 0.7; }
      59%       { opacity: 0; }
      100%      { opacity: 0; }
    }

    /* Screen flash on strike */
    .flash {
      opacity: 0;
      animation: flashAnim 5.5s linear infinite;
    }
    @keyframes flashAnim {
      0%, 51%   { opacity: 0; }
      52%       { opacity: 0.28; }
      53.2%     { opacity: 0.05; }
      54.5%     { opacity: 0.36; }
      58%       { opacity: 0; }
      100%      { opacity: 0; }
    }

    /* Impact explosion &amp; sparks */
    .impact {
      opacity: 0;
      transform-box: fill-box;
      transform-origin: center;
      animation: impactAnim 5.5s ease-out infinite;
    }
    @keyframes impactAnim {
      0%, 51.5% { opacity: 0; transform: scale(0.3); }
      52.2%     { opacity: 1; transform: scale(1.1); }
      54.5%     { opacity: 1; transform: scale(1.35); }
      61%       { opacity: 0; transform: scale(1.7); }
      100%      { opacity: 0; transform: scale(0.3); }
    }

    /* Code shakes when struck */
    .code-main {
      animation: shake 5.5s linear infinite;
    }
    @keyframes shake {
      0%, 51.5% { transform: translate(0, 0); }
      52%       { transform: translate(-4px, 2px); }
      53%       { transform: translate(5px, -2px); }
      54%       { transform: translate(-5px, -1px); }
      55%       { transform: translate(4px, 2px); }
      56.5%     { transform: translate(-2px, 0); }
      58%, 100% { transform: translate(0, 0); }
    }

    /* Electric cyan glitch duplicate of the code */
    .code-glitch {
      opacity: 0;
      animation: glitch 5.5s linear infinite;
    }
    @keyframes glitch {
      0%, 51.5% { opacity: 0; transform: translate(0, 0); }
      52%       { opacity: 0.85; transform: translate(7px, -2px); }
      53.5%     { opacity: 0.4; transform: translate(-6px, 2px); }
      55%       { opacity: 0.9; transform: translate(5px, 1px); }
      58%       { opacity: 0; transform: translate(0, 0); }
      100%      { opacity: 0; }
    }

    /* Struck line highlight */
    .hit-line {
      opacity: 0;
      animation: hitGlow 5.5s linear infinite;
    }
    @keyframes hitGlow {
      0%, 51.5% { opacity: 0; }
      52.5%     { opacity: 0.35; }
      55%       { opacity: 0.45; }
      64%       { opacity: 0; }
      100%      { opacity: 0; }
    }
  </style>

  <g clip-path="url(#winClip)">
    
    <rect x="0" y="0" width="840" height="340" fill="#0d1117" />

    
    <rect x="0" y="0" width="840" height="38" fill="#161b22" />
    <line x1="0" y1="38" x2="840" y2="38" stroke="#30363d" stroke-width="1" />
    <circle cx="22" cy="19" r="5.5" fill="#ff5f56" />
    <circle cx="42" cy="19" r="5.5" fill="#ffbd2e" />
    <circle cx="62" cy="19" r="5.5" fill="#27c93f" />

    
    <rect x="92" y="6" width="142" height="32" rx="6" fill="#0d1117" stroke="#30363d" stroke-width="1" />
    <rect x="93" y="34" width="140" height="6" fill="#0d1117" />
    <text x="112" y="26" class="mono tab">⚡ ari_segal.asm</text>

    
    <rect x="0" y="148" width="840" height="48" fill="#38bdf8" class="hit-line" />

    
    <g class="code-glitch" transform="translate(24, 68)">
      <text x="38" y="96" class="mono" fill="#38bdf8">    research  db "Physics Thesis: Lightning &amp; Epilepsy", 0</text>
      <text x="38" y="120" class="mono" fill="#e0f2fe">    projects  db "PreBolt | FinDuo | UnderCooked", 0</text>
      <text x="38" y="144" class="mono" fill="#38bdf8">    sport     db "Israel National Ultimate Frisbee Team", 0</text>
    </g>

    
    <g class="code-main" transform="translate(24, 68)">
      
      <text x="0" y="0" class="mono ln">01</text>
      <text x="0" y="24" class="mono ln">02</text>
      <text x="0" y="48" class="mono ln">03</text>
      <text x="0" y="72" class="mono ln">04</text>
      <text x="0" y="96" class="mono ln">05</text>
      <text x="0" y="120" class="mono ln">06</text>
      <text x="0" y="144" class="mono ln">07</text>
      <text x="0" y="168" class="mono ln">08</text>
      <text x="0" y="192" class="mono ln">09</text>
      <text x="0" y="216" class="mono ln">10</text>
      <text x="0" y="240" class="mono ln">11</text>

      
      <text x="38" y="0" class="mono cm">; Ari Segal — 12th Grade STEM (10u Software Eng. · 5u Physics)</text>
      <text x="38" y="24" class="mono"><tspan class="kw">section</tspan> <tspan class="sym">.data</tspan></text>
      <text x="38" y="48" class="mono">    <tspan class="lbl">languages</tspan> <tspan class="kw">db</tspan> <tspan class="str">"Assembly, Python, Java, C#, SQL"</tspan>, <tspan class="num">0</tspan></text>
      <text x="38" y="72" class="mono">    <tspan class="lbl">stack</tspan>     <tspan class="kw">db</tspan> <tspan class="str">"Machine Learning, Databases, Android Studio, Git"</tspan>, <tspan class="num">0</tspan></text>
      <text x="38" y="96" class="mono">    <tspan class="lbl">research</tspan>  <tspan class="kw">db</tspan> <tspan class="str">"5u Physics Thesis: Lightning &amp; Epilepsy"</tspan>, <tspan class="num">0</tspan></text>
      <text x="38" y="120" class="mono">    <tspan class="lbl">projects</tspan>  <tspan class="kw">db</tspan> <tspan class="str">"PreBolt | FinDuo | UnderCooked"</tspan>, <tspan class="num">0</tspan></text>
      <text x="38" y="144" class="mono">    <tspan class="lbl">sport</tspan>     <tspan class="kw">db</tspan> <tspan class="str">"Israel National Ultimate Frisbee Team"</tspan>, <tspan class="num">0</tspan></text>
      <text x="38" y="168" class="mono">    <tspan class="lbl">discord</tspan>   <tspan class="kw">db</tspan> <tspan class="str">"plasterari"</tspan>, <tspan class="num">0</tspan></text>
      <text x="38" y="192" class="mono"><tspan class="kw">section</tspan> <tspan class="sym">.text</tspan></text>
      <text x="38" y="216" class="mono">    <tspan class="kw">global</tspan> <tspan class="lbl">_start</tspan></text>
      <text x="38" y="240" class="mono cm">    ; low-level systems, ML &amp; physics <tspan class="cursor" fill="#38bdf8" font-style="normal">█</tspan></text>
    </g>

    
    <g class="impact">
      <circle cx="540" cy="174" r="78" fill="url(#impactGlow)" />
      
      <path d="M540 174 L505 152 L492 158" fill="none" stroke="#7dd3fc" stroke-width="2" stroke-linecap="round" />
      <path d="M540 174 L582 160 L598 168" fill="none" stroke="#e0f2fe" stroke-width="2" stroke-linecap="round" />
      <path d="M540 174 L518 202 L504 210" fill="none" stroke="#38bdf8" stroke-width="1.8" stroke-linecap="round" />
      <path d="M540 174 L568 198 L585 204" fill="none" stroke="#7dd3fc" stroke-width="1.8" stroke-linecap="round" />
      <circle cx="486" cy="148" r="2.2" fill="#e0f2fe" />
      <circle cx="606" cy="158" r="2" fill="#7dd3fc" />
      <circle cx="592" cy="212" r="2.2" fill="#38bdf8" />
      <circle cx="496" cy="216" r="1.8" fill="#e0f2fe" />
    </g>

    
    <g class="bolt" filter="url(#boltGlow)">
      
      <path d="M618 -10 L590 36 L608 42 L566 96 L584 102 L540 174" fill="none" stroke="#38bdf8" stroke-width="8" stroke-linejoin="round" stroke-linecap="round" />
      
      <path d="M590 36 L552 62 L542 78" fill="none" stroke="#38bdf8" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round" />
      <path d="M566 96 L612 118 L630 140" fill="none" stroke="#38bdf8" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" />
      <path d="M578 112 L528 134" fill="none" stroke="#7dd3fc" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round" />

      
      <path d="M618 -10 L590 36 L608 42 L566 96 L584 102 L540 174" fill="none" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round" />
      <path d="M590 36 L552 62 L542 78" fill="none" stroke="#e0f2fe" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" />
      <path d="M566 96 L612 118 L630 140" fill="none" stroke="#e0f2fe" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" />
    </g>

    
    <rect x="0" y="0" width="840" height="340" fill="#bae6fd" class="flash" />
  </g>

  
  <rect x="1" y="1" width="838" height="338" rx="12" fill="none" stroke="#30363d" stroke-width="1.5" />
</svg>
