import os
svg = """<svg xmlns="http://www.w3.org/2000/svg" width="430" height="170" viewBox="185 0 430 170">
<defs>
<linearGradient id="g" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#2563eb"><animate attributeName="stop-color" values="#2563eb;#3b82f6;#38bdf8;#2563eb" dur="6s" repeatCount="indefinite"/></stop>
<stop offset="1" stop-color="#38bdf8"><animate attributeName="stop-color" values="#38bdf8;#2563eb;#3b82f6;#38bdf8" dur="6s" repeatCount="indefinite"/></stop>
</linearGradient>
<filter id="glow"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<rect x="185" width="430" height="170" rx="16" fill="#000000"/>
<g fill="#93c5fd">
<circle cx="215" cy="40" r="2"><animate attributeName="opacity" values="0;1;0" dur="2s" repeatCount="indefinite"/></circle>
<circle cx="580" cy="120" r="2.5"><animate attributeName="opacity" values="0;1;0" dur="2.6s" begin=".5s" repeatCount="indefinite"/></circle>
<circle cx="560" cy="35" r="1.8"><animate attributeName="opacity" values="0;1;0" dur="1.7s" begin="1s" repeatCount="indefinite"/></circle>
<circle cx="230" cy="135" r="2.2"><animate attributeName="opacity" values="0;1;0" dur="2.3s" begin=".3s" repeatCount="indefinite"/></circle>
<circle cx="400" cy="20" r="1.6"><animate attributeName="opacity" values="0;1;0" dur="2.1s" begin=".8s" repeatCount="indefinite"/></circle>
</g>
<text x="400" y="95" text-anchor="middle" font-family="Segoe UI,sans-serif" font-weight="800" font-size="72" fill="url(#g)" filter="url(#glow)">VCX
<animate attributeName="y" values="95;89;95" dur="3s" repeatCount="indefinite"/></text>
<text x="400" y="135" text-anchor="middle" font-family="monospace" font-size="13" fill="#dbeafe">hooking Minecraft Bedrock · from a phone · no PC</text>
</svg>"""
os.makedirs("dist", exist_ok=True)
open("dist/header.svg", "w").write(svg)