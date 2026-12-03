#!/usr/bin/env python3
"""Pattern-2 REVISION (build6): same winner-#2 grammar + content as build5/candG,
but scene bands ENLARGED and redrawn richer (Mr Venis: 'gambar di berita nya kekecilan').
Grid scenes 32px -> 68px (2.1x), lead scenes 80px -> 112px. Space paid by tighter
decks, tighter briefs, and small trims to header bands. NO content removed."""
import pathlib
W = pathlib.Path("/home/hatch/workspace/makefun/news-image-20261203-work")

def chip(s):
    cls = {"OFFICIAL": "c-off", "CONFIRMED": "c-conf", "REPORTED": "c-rep", "CLAIM": "c-claim"}[s]
    return f'<span class="chip {cls}">{s}</span>'

def num(n):
    return f'<span class="pnum">{n}</span>'

def svg(inner, vb="0 0 200 68"):
    return f'<svg viewBox="{vb}" preserveAspectRatio="xMidYMid slice">{inner}</svg>'

def lsvg(inner):
    return f'<svg viewBox="0 0 260 92" preserveAspectRatio="xMidYMid slice">{inner}</svg>'

OL = 'stroke="#3a3f4a" stroke-width="1.3"'

# ---------- RICH FLAT SCENES — GRID PANELS (200x68) ----------
SC = {}
SC["hormuz"] = svg(f'''<rect width="200" height="68" fill="#f2d8a8"/>
<circle cx="176" cy="12" r="8" fill="#e8873a"/>
<path d="M14 10 q4 -4 8 0 M28 7 q4 -4 8 0" stroke="#3a3f4a" stroke-width="1.4" fill="none"/>
<rect x="0" y="40" width="200" height="28" fill="#4d7fa8"/>
<path d="M0 46 Q25 42 50 46 T100 46 T150 46 T200 46" fill="none" stroke="#7ba7c9" stroke-width="2"/>
<path d="M0 58 Q25 55 50 58 T100 58 T150 58 T200 58" fill="none" stroke="#7ba7c9" stroke-width="1.6" opacity=".7"/>
<path d="M22 42 L34 32 L158 32 L170 42 Z" fill="#39404e"/>
<path d="M22 42 L170 42 L164 50 L30 50 Z" fill="#a33327"/>
<rect x="44" y="22" width="17" height="10" fill="#2e7d4f" {OL}/><rect x="63" y="22" width="17" height="10" fill="#c8a93a" {OL}/><rect x="82" y="22" width="17" height="10" fill="#2e5e8c" {OL}/>
<rect x="44" y="12" width="17" height="10" fill="#a33327" {OL}/><rect x="63" y="12" width="17" height="10" fill="#2e5e8c" {OL}/><rect x="82" y="12" width="17" height="10" fill="#e8e2d2" {OL}/>
<rect x="126" y="14" width="22" height="18" fill="#e8e2d2" {OL}/><rect x="130" y="18" width="6" height="5" fill="#7fa3c4"/><rect x="139" y="18" width="6" height="5" fill="#7fa3c4"/>
<rect x="118" y="8" width="5" height="10" fill="#5a6070"/>
<path d="M170 40 L188 34 L190 42 L176 46Z" fill="#5a6070" {OL}/><rect x="180" y="30" width="4" height="6" fill="#39404e"/>
<path d="M8 52 q6 -3 12 0 t12 0" stroke="#dfe9f2" stroke-width="1.6" fill="none" opacity=".8"/>''')
SC["kimxi"] = svg(f'''<rect width="200" height="68" fill="#e6ddc8"/>
<rect x="0" y="56" width="200" height="12" fill="#8a4a3a"/>
<rect x="0" y="54" width="200" height="3" fill="#c8a93a"/>
<rect x="24" y="4" width="3" height="34" fill="#3a3f4a"/><rect x="27" y="4" width="34" height="20" fill="#2e5e8c" {OL}/>
<rect x="27" y="4" width="34" height="5" fill="#c0392b"/><rect x="27" y="19" width="34" height="5" fill="#c0392b"/><circle cx="44" cy="14" r="4.6" fill="#f4d03f" {OL}/>
<rect x="174" y="20" width="3" height="36" fill="#3a3f4a"/><rect x="142" y="20" width="34" height="19" fill="#de2910" {OL}/>
<circle cx="150" cy="26" r="2.6" fill="#f4d03f"/><circle cx="157" cy="30" r="1.8" fill="#f4d03f"/><circle cx="150" cy="34" r="1.8" fill="#f4d03f"/><circle cx="144" cy="30" r="1.8" fill="#f4d03f"/>
<path d="M62 56 L66 34 Q78 28 88 33 L92 56Z" fill="#2b2f38"/>
<circle cx="77" cy="24" r="7.5" fill="#f0c8a0" {OL}/><path d="M69.5 22 Q77 13 84.5 22 L84.5 18 Q77 12 69.5 18Z" fill="#191a1f"/>
<path d="M108 56 L112 33 Q122 28 134 34 L138 56Z" fill="#2b2f38"/>
<circle cx="123" cy="24" r="7.5" fill="#f0c8a0" {OL}/><path d="M115.5 22 Q123 14 130.5 22 L130.5 19 Q123 13 115.5 19Z" fill="#3a3f4a"/>
<path d="M88 36 Q96 44 100 45 Q104 44 112 36" fill="none" stroke="#2b2f38" stroke-width="4.4" stroke-linecap="round"/>
<circle cx="100" cy="45" r="3.4" fill="#f0c8a0" {OL}/>
<rect x="74" y="38" width="3" height="7" fill="#e8e2d2"/><rect x="123" y="38" width="3" height="7" fill="#e8e2d2"/>''')
SC["huang"] = svg(f'''<rect width="200" height="68" fill="#dfe9f2"/>
<path d="M16 30 Q48 8 80 30Z" fill="#e8e2d2" {OL}/>
<rect x="46" y="2" width="4" height="9" fill="#3a3f4a"/><circle cx="48" cy="2" r="2" fill="#c8a93a"/>
<rect x="10" y="30" width="76" height="4" fill="#3a3f4a"/>
<rect x="17" y="34" width="6" height="20" fill="#e8e2d2" {OL}/><rect x="31" y="34" width="6" height="20" fill="#e8e2d2" {OL}/><rect x="45" y="34" width="6" height="20" fill="#e8e2d2" {OL}/><rect x="59" y="34" width="6" height="20" fill="#e8e2d2" {OL}/><rect x="73" y="34" width="6" height="20" fill="#e8e2d2" {OL}/>
<rect x="10" y="54" width="76" height="4" fill="#3a3f4a"/><rect x="6" y="58" width="84" height="4" fill="#5a6070"/>
<rect x="112" y="14" width="72" height="42" rx="4" fill="#2e7d4f" stroke="#1d4d31" stroke-width="1.5"/>
<rect x="132" y="26" width="32" height="18" fill="#173d27"/><rect x="137" y="30" width="22" height="3" fill="#7fd08f"/><rect x="137" y="36" width="22" height="3" fill="#7fd08f"/>
<path d="M120 8 v6 M136 8 v6 M152 8 v6 M168 8 v6 M120 56 v6 M136 56 v6 M152 56 v6 M168 56 v6 M106 22 h6 M106 35 h6 M106 48 h6 M184 22 h6 M184 35 h6 M184 48 h6" stroke="#c8a93a" stroke-width="2.4"/>
<path d="M112 62 L96 62 M184 62 L196 62" stroke="#2e7d4f" stroke-width="1.6"/><circle cx="94" cy="62" r="2" fill="#2e7d4f"/><circle cx="198" cy="62" r="2" fill="#2e7d4f"/>''')
SC["fed"] = svg(f'''<rect width="200" height="68" fill="#e9e4d2"/>
<path d="M14 20 L82 6 L150 20Z" fill="#3a3f4a"/>
<circle cx="82" cy="14" r="3" fill="#e9e4d2"/>
<rect x="10" y="21" width="148" height="4" fill="#3a3f4a"/>
<rect x="20" y="28" width="10" height="26" fill="#e8e2d2" {OL}/><rect x="42" y="28" width="10" height="26" fill="#e8e2d2" {OL}/><rect x="64" y="28" width="10" height="26" fill="#e8e2d2" {OL}/><rect x="86" y="28" width="10" height="26" fill="#e8e2d2" {OL}/><rect x="108" y="28" width="10" height="26" fill="#e8e2d2" {OL}/><rect x="130" y="28" width="10" height="26" fill="#e8e2d2" {OL}/>
<rect x="10" y="55" width="148" height="4" fill="#3a3f4a"/><rect x="4" y="60" width="160" height="4" fill="#5a6070"/>
<path d="M96 50 L168 18" stroke="#a33327" stroke-width="4"/><path d="M168 18 L156 19 L164 30Z" fill="#a33327"/>
<circle cx="180" cy="52" r="11" fill="#c8a93a" {OL}/><text x="180" y="57" text-anchor="middle" font-family="Noto Serif Display,serif" font-weight="900" font-size="13" fill="#191a1f">%</text>''')
SC["tokyo"] = svg(f'''<rect width="200" height="68" fill="#f2e3c2"/>
<path d="M0 44 L26 22 L52 44Z" fill="#b9c8b4"/><path d="M20 28 L26 22 L33 28 L30 28 L30 25 L22 25 L22 28Z" fill="#fff"/>
<circle cx="168" cy="14" r="9" fill="#c0392b"/>
<rect x="56" y="26" width="17" height="30" fill="#5a6070"/><rect x="78" y="16" width="15" height="40" fill="#39404e"/><rect x="98" y="30" width="19" height="26" fill="#6b7285"/><rect x="122" y="22" width="16" height="34" fill="#39404e"/><rect x="143" y="32" width="18" height="24" fill="#5a6070"/>
<path d="M60 32 h4 M60 39 h4 M60 46 h4 M82 23 h4 M82 30 h4 M82 37 h4 M82 44 h4 M103 36 h4 M103 43 h4 M127 29 h4 M127 36 h4 M127 43 h4 M148 38 h4 M148 45 h4" stroke="#f4d03f" stroke-width="2"/>
<circle cx="34" cy="52" r="12" fill="#c8a93a" {OL}/><text x="34" y="58" text-anchor="middle" font-family="Noto Serif Display,serif" font-weight="900" font-size="14" fill="#191a1f">&yen;</text>
<path d="M0 62 L52 62 L78 46 L104 54 L132 34 L164 46 L200 28" fill="none" stroke="#a33327" stroke-width="3"/>
<path d="M200 28 L189 29 L196 38Z" fill="#a33327"/><circle cx="132" cy="34" r="3.6" fill="#a33327"/>''')
SC["kharkiv"] = svg(f'''<rect width="200" height="68" fill="#ccd3de"/>
<rect x="0" y="50" width="200" height="18" fill="#6b7285"/>
<path d="M148 16 Q156 4 168 8 Q178 0 186 8 Q194 2 198 10" fill="none" stroke="#8b8fa0" stroke-width="5" stroke-linecap="round" opacity=".85"/>
<rect x="58" y="16" width="92" height="34" fill="#e8e2d2" {OL}/>
<path d="M52 16 L104 5 L156 16Z" fill="#39404e"/>
<circle cx="104" cy="24" r="5" fill="#f4f1e6" {OL}/><path d="M104 21 v3 l2 2" stroke="#3a3f4a" stroke-width="1.2" fill="none"/>
<rect x="66" y="32" width="12" height="10" fill="#7fa3c4"/><rect x="84" y="32" width="12" height="10" fill="#7fa3c4"/><rect x="114" y="32" width="12" height="10" fill="#7fa3c4"/><rect x="132" y="32" width="12" height="10" fill="#7fa3c4"/>
<rect x="97" y="38" width="14" height="12" fill="#8a4a3a"/>
<rect x="6" y="36" width="48" height="18" rx="4" fill="#c8a93a" {OL}/>
<rect x="11" y="40" width="9" height="6" fill="#39404e"/><rect x="23" y="40" width="9" height="6" fill="#39404e"/><rect x="35" y="40" width="9" height="6" fill="#39404e"/><rect x="46" y="40" width="6" height="6" fill="#39404e"/>
<circle cx="17" cy="55" r="4.4" fill="#2b2f38"/><circle cx="43" cy="55" r="4.4" fill="#2b2f38"/>
<circle cx="88" cy="47" r="2.6" fill="#2b2f38"/><circle cx="94" cy="47" r="2.6" fill="#a33327"/><circle cx="118" cy="47" r="2.6" fill="#2e5e8c"/>
<rect x="160" y="34" width="30" height="16" rx="2" fill="#f4f1e6" {OL}/><path d="M173 37 v10 M168 42 h10" stroke="#c0392b" stroke-width="3"/>''')
SC["spacex"] = svg(f'''<rect width="200" height="68" fill="#232c44"/>
<circle cx="16" cy="8" r="1.6" fill="#fff"/><circle cx="44" cy="14" r="1.2" fill="#fff"/><circle cx="70" cy="5" r="1.4" fill="#fff"/><circle cx="140" cy="7" r="1.5" fill="#fff"/><circle cx="182" cy="12" r="1.3" fill="#fff"/><circle cx="162" cy="22" r="1.1" fill="#fff"/><circle cx="30" cy="26" r="1.1" fill="#fff"/>
<path d="M186 4 a7 7 0 1 0 4 12 a8.5 8.5 0 1 1 -4 -12Z" fill="#e8e2d2"/>
<rect x="0" y="58" width="200" height="10" fill="#39404e"/>
<rect x="118" y="12" width="6" height="46" fill="#5a6070"/><rect x="118" y="12" width="20" height="4" fill="#5a6070"/><path d="M124 24 L100 30" stroke="#5a6070" stroke-width="3"/>
<path d="M88 4 Q98 14 98 32 L98 44 L78 44 L78 32 Q78 14 88 4Z" fill="#e8e2d2" stroke="#9aa2b5" stroke-width="1.2"/>
<rect x="78" y="33" width="20" height="5" fill="#a33327"/><circle cx="88" cy="20" r="4" fill="#7fa3c4" stroke="#9aa2b5"/>
<path d="M82 44 L88 62 L94 44Z" fill="#e8873a"/><path d="M85 44 L88 54 L91 44Z" fill="#f4d03f"/>
<ellipse cx="66" cy="58" rx="20" ry="5" fill="#8b8fa0" opacity=".65"/><ellipse cx="112" cy="59" rx="24" ry="5" fill="#8b8fa0" opacity=".55"/>
<rect x="146" y="46" width="10" height="12" fill="#5a6070"/><rect x="52" y="48" width="8" height="10" fill="#5a6070"/>''')
SC["caine"] = svg(f'''<rect width="200" height="68" fill="#2c2c34"/>
<path d="M6 0 L48 68 L92 68 L52 0Z" fill="#f4d03f" opacity=".25"/>
<ellipse cx="52" cy="66" rx="46" ry="3" fill="#101014"/>
<circle cx="50" cy="27" r="14" fill="#f0c8a0" stroke="#101014" stroke-width="1.5"/>
<path d="M36 23 Q50 9 64 23 L64 17 Q50 6 36 17Z" fill="#e8e8e8"/>
<rect x="39" y="24" width="9.5" height="7" fill="none" stroke="#101014" stroke-width="1.8"/><rect x="51.5" y="24" width="9.5" height="7" fill="none" stroke="#101014" stroke-width="1.8"/><path d="M48.5 27 h3" stroke="#101014" stroke-width="1.6"/>
<path d="M44 36 Q50 39 56 36" fill="none" stroke="#101014" stroke-width="1.3"/>
<path d="M24 68 L32 46 Q50 39 68 46 L76 68Z" fill="#101014"/><path d="M46 43 L50 49 L54 43 L52 68 L48 68Z" fill="#e8e2d2"/><path d="M48 45 L50 50 L52 45 L50 43Z" fill="#a33327"/>
<rect x="118" y="15" width="54" height="47" fill="#e8e2d2" {OL}/>
<rect x="118" y="15" width="8" height="47" fill="#39404e"/><rect x="164" y="15" width="8" height="47" fill="#39404e"/>
<circle cx="122" cy="22" r="1.8" fill="#e8e2d2"/><circle cx="122" cy="32" r="1.8" fill="#e8e2d2"/><circle cx="122" cy="42" r="1.8" fill="#e8e2d2"/><circle cx="122" cy="52" r="1.8" fill="#e8e2d2"/>
<circle cx="168" cy="22" r="1.8" fill="#e8e2d2"/><circle cx="168" cy="32" r="1.8" fill="#e8e2d2"/><circle cx="168" cy="42" r="1.8" fill="#e8e2d2"/><circle cx="168" cy="52" r="1.8" fill="#e8e2d2"/>
<rect x="130" y="19" width="30" height="18" fill="#39404e"/><circle cx="145" cy="27" r="5.4" fill="#f0c8a0"/><path d="M137 37 L141 29 Q145 27 149 29 L153 37Z" fill="#5a6070"/>
<rect x="130" y="41" width="30" height="17" fill="#5a6070"/><path d="M134 55 L156 44 M134 44 L156 55" stroke="#e8e2d2" stroke-width="1.5"/>''')
SC["slop"] = svg(f'''<rect width="200" height="68" fill="#e6ddc8"/>
<rect x="8" y="12" width="50" height="40" rx="3" fill="#39404e"/><path d="M14 21 q5 -4 10 0 t10 0 t10 0 t8 0 M14 29 q5 -4 10 0 t10 0 t10 0 t8 0 M14 37 q5 -4 10 0 t10 0 t10 0" stroke="#e8873a" stroke-width="2" fill="none"/><rect x="28" y="52" width="10" height="4" fill="#39404e"/>
<rect x="142" y="12" width="50" height="40" rx="3" fill="#5a6070"/><path d="M148 21 q5 -4 10 0 t10 0 t10 0 t8 0 M148 29 q5 -4 10 0 t10 0 t10 0 t8 0 M148 37 q5 -4 10 0 t10 0" stroke="#7ba7c9" stroke-width="2" fill="none"/><rect x="162" y="52" width="10" height="4" fill="#39404e"/>
<rect x="66" y="6" width="68" height="50" rx="4" fill="#2b2f38"/>
<path d="M100 6 v-4" stroke="#2b2f38" stroke-width="2"/><circle cx="100" cy="1" r="0.5" fill="#2b2f38"/>
<rect x="78" y="16" width="44" height="30" rx="6" fill="#e8e2d2" {OL}/>
<path d="M100 16 v-6" stroke="#3a3f4a" stroke-width="2"/><circle cx="100" cy="8" r="2.6" fill="#a33327"/>
<circle cx="90" cy="29" r="4" fill="#2e5e8c"/><circle cx="110" cy="29" r="4" fill="#2e5e8c"/><circle cx="90" cy="29" r="1.6" fill="#fff"/><circle cx="110" cy="29" r="1.6" fill="#fff"/>
<path d="M88 39 h24" stroke="#3a3f4a" stroke-width="2"/><path d="M92 39 v4 M100 39 v4 M108 39 v4" stroke="#3a3f4a" stroke-width="1.6"/>
<path d="M74 24 h-6 M74 36 h-6 M126 24 h6 M126 36 h6" stroke="#c8a93a" stroke-width="2.4"/>
<path d="M14 63 L186 63" stroke="#a33327" stroke-width="2" stroke-dasharray="5 3"/>''')
SC["cricket"] = svg(f'''<rect width="200" height="68" fill="#7fae6e"/>
<ellipse cx="100" cy="34" rx="92" ry="30" fill="none" stroke="#5d8a52" stroke-width="2"/>
<rect x="80" y="2" width="40" height="64" fill="#d8c491"/>
<rect x="95" y="6" width="3" height="11" fill="#e8e2d2" stroke="#3a3f4a" stroke-width=".7"/><rect x="101" y="6" width="3" height="11" fill="#e8e2d2" stroke="#3a3f4a" stroke-width=".7"/><rect x="95" y="8" width="9" height="2" fill="#c8a93a"/>
<rect x="95" y="51" width="3" height="11" fill="#e8e2d2" stroke="#3a3f4a" stroke-width=".7"/><rect x="101" y="51" width="3" height="11" fill="#e8e2d2" stroke="#3a3f4a" stroke-width=".7"/><rect x="95" y="51" width="9" height="2" fill="#c8a93a"/>
<circle cx="112" cy="22" r="3" fill="#f0c8a0"/><path d="M112 25 L110 34 L104 40 M112 25 L118 30 L124 28 M110 34 L108 44 M110 34 L116 42" stroke="#2b2f38" stroke-width="2.4" fill="none" stroke-linecap="round"/>
<path d="M122 24 L138 40" stroke="#8a5a2a" stroke-width="3" stroke-linecap="round"/>
<circle cx="86" cy="46" r="2.8" fill="#f0c8a0"/><path d="M86 49 L86 56 M86 51 L78 46 M86 51 L92 54 M86 56 L81 63 M86 56 L91 63" stroke="#2b2f38" stroke-width="2.2" fill="none" stroke-linecap="round"/>
<circle cx="93" cy="42" r="2" fill="#a33327"/>
<path d="M14 2 L20 12 M38 0 L44 10 M158 1 L164 11 M180 3 L186 13 M64 1 L69 9 M132 1 L137 9 M6 14 L11 22 M190 15 L195 23" stroke="#4d7fa8" stroke-width="2" stroke-linecap="round"/>''')

# ---------- LEAD SCENES (260x92) ----------
SC["buffett"] = lsvg(f'''<rect width="260" height="92" fill="#dfe9f2"/>
<circle cx="238" cy="14" r="9" fill="#f4d03f" opacity=".8"/>
<path d="M10 16 q10 -8 20 0 q12 -6 20 0" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/>
<rect x="0" y="70" width="260" height="22" fill="#b9c8b4"/>
<rect x="158" y="22" width="88" height="50" fill="#e8e2d2" {OL}/>
<path d="M152 22 L202 10 L252 22Z" fill="#3a3f4a"/>
<rect x="166" y="32" width="11" height="16" fill="#7fa3c4"/><rect x="184" y="32" width="11" height="16" fill="#7fa3c4"/><rect x="202" y="32" width="11" height="16" fill="#7fa3c4"/><rect x="220" y="32" width="11" height="16" fill="#7fa3c4"/>
<rect x="193" y="52" width="18" height="20" fill="#8a4a3a"/>
<rect x="158" y="50" width="88" height="3" fill="#c8a93a"/>
<circle cx="66" cy="38" r="21" fill="#f0c8a0" {OL}/>
<path d="M45 33 Q66 14 87 33 L87 25 Q66 10 45 25Z" fill="#e8e8e8"/>
<rect x="50" y="35" width="13" height="10" fill="none" stroke="#3a3f4a" stroke-width="2"/><rect x="69" y="35" width="13" height="10" fill="none" stroke="#3a3f4a" stroke-width="2"/><path d="M63 39 h6 M50 39 l-4 -2 M82 39 l4 -2" stroke="#3a3f4a" stroke-width="1.8"/>
<circle cx="56.5" cy="40" r="1.8" fill="#3a3f4a"/><circle cx="75.5" cy="40" r="1.8" fill="#3a3f4a"/>
<path d="M57 50 Q66 55 75 50" fill="none" stroke="#3a3f4a" stroke-width="1.6"/>
<path d="M30 92 L40 64 Q66 54 92 64 L102 92Z" fill="#2e3d55"/>
<path d="M60 60 L66 68 L72 60 L69 92 L63 92Z" fill="#f4f1e6"/><path d="M63 62 L66 69 L69 62 L66 59Z" fill="#a33327"/>
<circle cx="128" cy="66" r="10" fill="#c8a93a" {OL}/><text x="128" y="71" text-anchor="middle" font-family="Noto Serif Display,serif" font-weight="900" font-size="12" fill="#191a1f">$</text>''')
SC["kyiv"] = lsvg(f'''<rect width="260" height="92" fill="#c8cfdd"/>
<rect x="0" y="0" width="260" height="30" fill="#aeb6c8"/>
<rect x="0" y="62" width="260" height="30" fill="#5a6070"/>
<rect x="6" y="34" width="26" height="30" fill="#39404e"/><rect x="38" y="26" width="22" height="38" fill="#454c5c"/><rect x="196" y="30" width="28" height="34" fill="#39404e"/><rect x="228" y="22" width="24" height="42" fill="#454c5c"/>
<path d="M12 40 h6 M12 48 h6 M12 56 h6 M44 34 h6 M44 42 h6 M44 50 h6 M202 38 h6 M202 46 h6 M234 32 h6 M234 40 h6 M234 48 h6" stroke="#f4d03f" stroke-width="2"/>
<path d="M104 64 L110 38 Q124 20 138 38 L144 64Z" fill="#6b7285" {OL}/>
<rect x="122" y="10" width="4" height="12" fill="#2c3038"/><circle cx="124" cy="8" r="3" fill="#c8a93a"/>
<rect x="96" y="56" width="8" height="8" fill="#39404e"/><rect x="144" y="56" width="8" height="8" fill="#39404e"/>
<path d="M52 34 Q60 18 76 22 Q88 8 102 16" fill="none" stroke="#8b8fa0" stroke-width="7" stroke-linecap="round" opacity=".8"/>
<path d="M168 30 Q178 16 192 20 Q204 10 214 18" fill="none" stroke="#8b8fa0" stroke-width="6" stroke-linecap="round" opacity=".75"/>
<circle cx="46" cy="52" r="6" fill="#e8873a"/><circle cx="48" cy="50" r="3" fill="#f4d03f"/><circle cx="210" cy="54" r="5" fill="#e8873a"/>
<path d="M28 14 l10 6 M38 14 l-10 6 M33 12 v10" stroke="#2c3038" stroke-width="1.8"/>
<path d="M226 8 l8 5 M234 8 l-8 5 M230 6 v8" stroke="#2c3038" stroke-width="1.6"/>
<path d="M150 14 l8 5 M158 14 l-8 5 M154 12 v8" stroke="#2c3038" stroke-width="1.6"/>
<rect x="0" y="76" width="260" height="3" fill="#e8b23a" opacity=".85"/>
<rect x="20" y="66" width="14" height="6" rx="2" fill="#2b2f38"/><rect x="170" y="67" width="14" height="6" rx="2" fill="#2b2f38"/><rect x="86" y="66" width="14" height="6" rx="2" fill="#a33327"/>''')

# India lead: parliament arc chart (winner #2 lead-1 style)
def india_arc():
    import math
    dots = []
    cx, cy = 160, 118
    rings = [46, 62, 78, 94, 110]
    per = [52, 66, 80, 94, 108]
    flat = []
    for ri, r in enumerate(rings):
        for i in range(per[ri]):
            flat.append((r, i, per[ri]))
    flat = flat[:363]
    for idx, (r, i, n) in enumerate(flat):
        a = math.pi * (1 - (i + 0.5) / n)
        x = cx + r * math.cos(a); y = cy - r * math.sin(a)
        c = "#c8a93a" if idx < 130 else "#2e5e8c" if idx < 300 else "#8a8f7a"
        dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="{c}"/>')
    return (f'<svg viewBox="0 0 320 122" preserveAspectRatio="xMidYMid meet">{"".join(dots)}'
            f'<text x="160" y="112" text-anchor="middle" font-family="Noto Serif Display,serif" font-weight="900" font-size="36" fill="#191a1f">363</text></svg>')

MAP_SVG = '''<svg viewBox="0 0 250 118" preserveAspectRatio="xMidYMid meet">
<rect width="250" height="118" fill="#eef2f4"/>
<g fill="#b9cdd8" stroke="#8fa9ba" stroke-width="1">
<path d="M8 30 L34 20 L58 24 L62 36 L50 44 L52 56 L40 62 L30 52 L16 48 L8 40Z"/>
<path d="M44 66 L58 62 L64 74 L58 96 L50 104 L44 84Z"/>
<path d="M112 22 L140 16 L158 24 L154 36 L138 34 L128 42 L116 34Z"/>
<path d="M122 44 L142 42 L148 58 L142 84 L132 92 L124 66Z"/>
<path d="M158 26 L196 20 L226 30 L232 44 L214 52 L206 68 L188 60 L172 50 L158 40Z"/>
<path d="M196 66 L214 62 L224 74 L216 84 L200 80Z"/>
<path d="M214 92 L238 90 L242 102 L224 106 L212 100Z"/>
</g></svg>'''

CSS = '''
:root{--ink:#191a1f;--paper:#f7f3e8;--red:#a33327;--navy:#2e5e8c;--gold:#c8a93a;--green:#2e7d4f;}
*{margin:0;padding:0;box-sizing:border-box;}
body{background:#e8e2d2;font-family:"Noto Sans",sans-serif;color:var(--ink);}
.page{width:1024px;height:1024px;background:var(--paper);padding:9px 11px;display:flex;flex-direction:column;overflow:hidden;}
.topstrip{background:var(--ink);color:#f7f3e8;display:flex;justify-content:space-between;align-items:center;padding:2.5px 9px;font-family:"Noto Sans Condensed",sans-serif;font-weight:700;letter-spacing:1.4px;font-size:11.5px;}
.topstrip .r{letter-spacing:.8px;font-size:11px;}
.daytitle{font-family:"Noto Serif Display",serif;font-weight:900;font-size:40px;text-align:center;line-height:1.04;margin-top:2px;}
.subhead{color:var(--red);font-family:"Noto Serif Display",serif;font-weight:700;font-style:italic;font-size:16.5px;text-align:center;margin-bottom:4px;}
.statband{display:flex;border-top:3px solid var(--ink);border-bottom:3px solid var(--ink);}
.stat{flex:1;text-align:center;padding:2px 2px 3px;border-right:1px solid #c9c2ab;}
.stat:last-child{border-right:none;}
.stat .n{font-family:"Noto Serif Display",serif;font-weight:900;font-size:23px;line-height:1;}
.stat .c{font-size:8.6px;font-weight:600;line-height:1.15;}
.tally{display:flex;margin-top:4px;font-family:"Noto Sans Condensed",sans-serif;font-weight:700;font-size:9.4px;letter-spacing:0;}
.tally span{padding:2px 0;text-align:center;color:#fff;white-space:nowrap;overflow:hidden;}
.timeline{margin-top:3px;background:#efe9d6;border-top:1.6px solid var(--ink);border-bottom:1.6px solid var(--ink);padding:2px 8px;font-family:"Noto Sans Condensed",sans-serif;font-size:10.6px;font-weight:600;display:flex;gap:14px;white-space:nowrap;overflow:hidden;}
.timeline b{color:var(--red);}
.panel{border:1.8px solid var(--ink);background:#fffdf4;display:flex;flex-direction:column;}
.panel>*{flex-shrink:0;}
.panel .deck{flex-shrink:1;}
.vis{position:relative;overflow:hidden;border-bottom:1.8px solid var(--ink);}
.vis svg{display:block;width:100%;height:100%;}
.pnum{position:absolute;top:4px;left:4px;background:var(--red);color:#fff;font-family:"Noto Sans Condensed",sans-serif;font-weight:700;font-size:13px;width:19px;height:19px;border-radius:50%;display:flex;align-items:center;justify-content:center;z-index:3;}
.chip{font-family:"Noto Sans Condensed",sans-serif;font-weight:700;font-size:8.6px;letter-spacing:.6px;padding:1.5px 6px;color:#fff;}
.vis .chip{position:absolute;top:4px;right:4px;z-index:3;}
.c-off{background:#2e5e8c;}.c-conf{background:#2e7d4f;}.c-rep{background:#c8a93a;color:#191a1f;}.c-claim{background:#a33327;}
.ptag{position:absolute;bottom:0;left:0;right:0;background:rgba(25,26,31,.88);color:#fff;font-family:"Noto Sans Condensed",sans-serif;font-weight:700;letter-spacing:1.2px;font-size:11.5px;text-align:center;padding:2.5px 0;z-index:2;}
.kick{font-family:"Noto Sans Condensed",sans-serif;font-weight:700;font-size:9.3px;letter-spacing:1.1px;padding:3px 7px 0;display:flex;justify-content:space-between;}
.kick .d{color:#6b675a;}
.red{color:var(--red);} .navy{color:var(--navy);} .ink{color:var(--ink);} .green{color:var(--green);} .gold{color:#96771c;}
h3.lhead{font-family:"Noto Serif Display",serif;font-weight:900;font-size:19.5px;line-height:1.1;padding:1px 7px 0;}
h3.ghead{font-family:"Noto Serif",serif;font-weight:700;font-size:13.4px;line-height:1.28;padding:2px 7px 0;}
.deck{font-size:10.3px;line-height:1.32;padding:2px 7px 0;}
.gp .deck{font-size:9.4px;line-height:1.3;}
.why{font-size:9.4px;line-height:1.25;padding:2px 7px 0;}
.why b{color:var(--red);font-family:"Noto Sans Condensed",sans-serif;letter-spacing:.5px;}
.srcline{margin-top:auto;font-size:8.8px;color:#6b675a;padding:2px 7px 4px;font-style:italic;}
.leads{display:flex;gap:7px;margin-top:5px;}
.lead{flex:1;}
.lead .vis{height:112px;}
.chartvis{background:#fffdf4;}
.chartbox{padding:16px 10px 2px;}
.legendbox{position:absolute;top:6px;left:8px;font-family:"Noto Sans Condensed",sans-serif;font-weight:700;font-size:10.5px;line-height:1.5;}
.legendbox i{display:inline-block;width:9px;height:9px;margin-right:5px;}
.grid{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;margin-top:6px;}
.gp .vis{height:68px;}
.oddsbar{position:relative;height:12px;background:#e3ddc9;margin:3px 7px 0;}
.ofill{position:absolute;top:0;bottom:0;left:0;background:var(--red);}
.olab{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:"Noto Sans Condensed",sans-serif;font-weight:700;font-size:8.8px;letter-spacing:.6px;color:#fff;text-shadow:0 0 3px rgba(0,0,0,.55);}
.yenline{position:relative;height:12px;background:#e3ddc9;margin:3px 7px 0;}
.yzone{position:absolute;top:0;bottom:0;background:#e8b7ae;}
.ymark{position:absolute;top:-2px;bottom:-2px;width:2.6px;background:var(--red);}
.ylab{position:absolute;top:0;transform:translateX(-50%);font-family:"Noto Sans Condensed",sans-serif;font-weight:700;font-size:8.8px;color:var(--red);}
.yzlab{position:absolute;right:2px;top:1px;font-family:"Noto Sans Condensed",sans-serif;font-weight:700;font-size:7.8px;color:#8a4a3a;}
.bottom{display:flex;gap:8px;margin-top:5px;flex:1;min-height:0;}
.mapbox{width:252px;border:1.8px solid var(--ink);background:#fffdf4;display:flex;flex-direction:column;}
.mapbox h4,.briefhead{font-family:"Noto Sans Condensed",sans-serif;font-weight:700;font-size:11.5px;letter-spacing:1px;padding:3px 7px 1px;display:flex;justify-content:space-between;}
.mapbox h4 span,.briefhead span{color:var(--red);}
.mapwrap{position:relative;margin:0 auto;width:84%;}
.mapwrap svg{display:block;width:100%;}
.pin{position:absolute;background:var(--red);color:#fff;font-family:"Noto Sans Condensed",sans-serif;font-weight:700;font-size:8.6px;width:14px;height:14px;border-radius:50%;display:flex;align-items:center;justify-content:center;transform:translate(-50%,-50%);border:1.2px solid #fff;}
.mapkey{font-size:8.6px;line-height:1.4;padding:2px 7px 4px;}
.mapkey b{color:var(--red);}
.briefs{flex:1;border:1.8px solid var(--ink);background:#fffdf4;display:flex;flex-direction:column;}
.bcols3{display:flex;gap:10px;padding:1px 8px 3px;}
.bcol3{flex:1;}
.brief{display:flex;justify-content:space-between;gap:5px;font-size:7.9px;line-height:1.15;padding:.9px 0;border-bottom:.7px dotted #c9c2ab;}
.bn{background:var(--ink);color:#fff;font-family:"Noto Sans Condensed",sans-serif;font-size:8.0px;padding:0 3.5px;margin-right:2px;}
.bsrc{font-style:italic;color:#6b675a;white-space:nowrap;font-size:7.9px;}
.datecheck{margin-top:5px;border:1.8px solid var(--red);background:#fdf6ec;padding:3.5px 9px;font-size:9.2px;line-height:1.28;}
.datecheck b{font-family:"Noto Sans Condensed",sans-serif;letter-spacing:.6px;}
.legend{margin-top:4px;display:flex;gap:13px;align-items:center;font-size:8.8px;font-family:"Noto Sans Condensed",sans-serif;font-weight:600;letter-spacing:.3px;white-space:nowrap;}
.legend .chip{margin-right:3px;}
.legend .lright{margin-left:auto;color:#6b675a;}
'''

TOPSTRIP = '''<div class="topstrip"><span>THE WORLD IN ONE DAY</span><span class="r">44 STORIES &middot; 10 REGIONS &middot; 18 FIELDS &middot; ALL FROM THURSDAY 3 DECEMBER 2026</span></div>'''
TITLE = '''<div class="daytitle">Thursday 3 December 2026</div>
<div class="subhead">Warren Buffett dies at 96 &middot; Russian drones pound Kyiv &middot; Kim Jong Un goes to Beijing</div>'''
STATS = '''<div class="statband">
<div class="stat"><div class="n">$1.5T</div><div class="c">US defence budget Trump seeks, citing China</div></div>
<div class="stat"><div class="n">&yen;160</div><div class="c">broken by the dollar; yen weakest since July</div></div>
<div class="stat"><div class="n">363</div><div class="c">Lok Sabha votes carry India&rsquo;s seat bills</div></div>
<div class="stat"><div class="n">21</div><div class="c">killed across Ukraine in a day of strikes</div></div>
<div class="stat"><div class="n">2.05&deg;C</div><div class="c">November heat above pre-industrial levels</div></div>
<div class="stat"><div class="n">15</div><div class="c">merchant vessels attacked in Hormuz</div></div>
</div>'''
TALLY = '''<div class="tally">
<span style="background:#2e5e8c;flex:13">N. AMERICA 13</span><span style="background:#5b84a8;flex:8">EUROPE 8</span><span style="background:#a33327;flex:7">MIDEAST 7</span><span style="background:#6b675a;flex:4">GLOBAL 4</span><span style="background:#c0392b;flex:3">E. ASIA 3</span><span style="background:#e8873a;flex:3">S. ASIA 3</span><span style="background:#2e7d4f;flex:2">AFRICA 2</span><span style="background:#7fae6e;flex:2">S. AM. 2</span><span style="background:#c8a93a;flex:1.6">SEA 1</span><span style="background:#4d7fa8;flex:1.6">OCE. 1</span><span style="background:#191a1f;flex:2.2">= 44</span>
</div>'''
TIMELINE = '''<div class="timeline"><span><b>THU IN UTC</b></span><span><b>00:39</b> gold eases to $3,645</span><span><b>05:13</b> Prabowo unveils Danantara cull</span><span><b>06:00</b> Tokyo closes, yen at 160.67</span><span><b>15:00</b> Huang testifies in public</span><span><b>21:00</b> Wall Street closes</span></div>'''

LEAD1 = f'''<div class="panel lead">
<div class="vis chartvis">{num(1)}{chip("OFFICIAL")}
<div class="legendbox"><i style="background:#c8a93a"></i>FOR THE BILLS 363<br><i style="background:#8a8f7a"></i>850 SEATS PROPOSED<br><i style="background:#2e5e8c"></i>283 FOR WOMEN</div>
{india_arc()}</div>
<div class="kick navy"><span>NEW DELHI &middot; POLITICS</span><span class="d">THU 3 DEC</span></div>
<h3 class="lhead">India passes landmark bills: 850 seats, a third for women</h3>
<p class="deck">The Lok Sabha passes the Delimitation and Women&rsquo;s Reservation Bills, <b>363 votes</b> in favour.</p>
<p class="why"><b>WHY IT MATTERS</b> The first women&rsquo;s quota in the world&rsquo;s largest democracy rewrites who holds power.</p>
<p class="srcline">Wires</p></div>'''

LEAD2 = f'''<div class="panel lead">
<div class="vis">{SC["buffett"]}{num(2)}{chip("CONFIRMED")}<span class="ptag">1929&ndash;2026 &middot; THE ORACLE OF OMAHA</span></div>
<div class="kick red"><span>OMAHA &middot; BUSINESS &mdash; OBITUARY</span><span class="d">THU 3 DEC</span></div>
<h3 class="lhead">Warren Buffett dies at 96</h3>
<p class="deck">Berkshire Hathaway&rsquo;s <b>chairman emeritus</b> died <b>Tuesday 1 Dec</b>. <b>Greg Abel is CEO</b>; Howard Buffett took the chair in September.</p>
<p class="why"><b>WHY IT MATTERS</b> Investing&rsquo;s most famous run ends &mdash; Berkshire&rsquo;s succession era begins.</p>
<p class="srcline">CNN &middot; Berkshire Hathaway</p></div>'''

LEAD3 = f'''<div class="panel lead">
<div class="vis">{SC["kyiv"]}{num(3)}{chip("OFFICIAL")}<span class="ptag">10 DEAD IN THE CAPITAL &middot; 59 INJURED</span></div>
<div class="kick navy"><span>KYIV &middot; WAR IN UKRAINE</span><span class="d">THU 3 DEC</span></div>
<h3 class="lhead">Drones pound Kyiv: 10 dead</h3>
<p class="deck">A day of Russian strikes kills <b>10 in the capital</b>, <b>21 across Ukraine</b>; the <b>German embassy</b> and <b>National Opera</b> are damaged.</p>
<p class="why"><b>WHY IT MATTERS</b> Daylight strikes on the capital, as allies debate intercepting missiles over Ukraine.</p>
<p class="srcline">Reuters &middot; Emergency Service</p></div>'''

FED_BAR = '''<div class="oddsbar"><div class="ofill" style="width:92.5%"></div><span class="olab">HIKE +25BP &middot; 91&ndash;94%</span></div>'''
YEN_LINE = '''<div class="yenline"><div class="yzone" style="left:80%;width:20%"></div><div class="ymark" style="left:66.7%"></div><span class="ylab" style="left:60%">&yen;160</span><span class="yzlab">162&ndash;164 WATCH</span></div>'''

def gpanel(n, scene, kick, kc, head, deck, source, status, tag=None, extra="", why=None):
    taghtml = f'<span class="ptag" style="font-size:10px;padding:1.5px 0">{tag}</span>' if tag else ''
    whyhtml = f'<p class="why"><b>WHY</b> {why}</p>' if why else ''
    return (f'<div class="panel gp"><div class="vis">{SC[scene]}{num(n)}{chip(status)}{taghtml}</div>'
            f'<div class="kick {kc}"><span>{kick}</span><span class="d">3 DEC</span></div><h3 class="ghead">{head}</h3>'
            f'<p class="deck">{deck}</p>{extra}{whyhtml}'
            f'<p class="srcline">{source}</p></div>')

G = []
G.append(gpanel(4, "hormuz", "STRAIT OF HORMUZ &middot; MIDEAST", "navy",
    "Escalation in the strait",
    "<b>15 merchant vessels attacked</b> under US escort since mid-November. <b>Brent above $95.</b>",
    "Reuters", "CONFIRMED", tag="15 VESSELS"))
G.append(gpanel(5, "kimxi", "BEIJING &middot; ASIA", "red",
    "Kim Jong Un in Beijing",
    "A <b>first state visit to China in 15 years</b>, despite tensions over Russia and Trump.",
    "Reuters", "CONFIRMED", why="Pyongyang leans back toward Beijing."))
G.append(gpanel(6, "huang", "WASHINGTON &middot; TECH", "green",
    "Nvidia chief grilled",
    "Jensen Huang faced <b>~12 hours of questioning</b> over AI chips reaching China.",
    "Reuters", "CONFIRMED", tag="~12H QUESTIONING"))
G.append(gpanel(7, "fed", "WASHINGTON &middot; MARKETS", "navy",
    "Fed hike all but priced in",
    "Markets price a +25&#8202;bp hike at the <b>Dec 8&ndash;9 FOMC</b>; <b>10-yr yield 5.068%</b>.",
    "Reuters", "REPORTED", extra=FED_BAR, why="Borrowing costs rise worldwide."))
G.append(gpanel(8, "tokyo", "TOKYO &middot; MARKETS", "red",
    "Yen breaks &yen;160",
    "<b>Weakest since July</b>; the yen breaches <b>160 per dollar</b>. Tokyo warns of bold action.",
    "Reuters", "CONFIRMED", extra=YEN_LINE))
G.append(gpanel(9, "kharkiv", "KHARKIV &middot; EUROPE", "navy",
    "Bus station hit &mdash; Poland",
    "<b>6 killed, 34 wounded</b> at a crowded bus station. Three missiles hit <b>Poland</b>.",
    "Reuters", "OFFICIAL", tag="6 DEAD AT STATION"))
G.append(gpanel(10, "spacex", "TEXAS &middot; SPACE", "navy",
    "SpaceX targets flight 15",
    "Next booster flight set for <b>December 4</b>. Q3 revenue <b>+161% to $14.58B</b>.",
    "Wires", "OFFICIAL", tag="FLIGHT: DEC 4"))
G.append(gpanel(11, "caine", "LONDON &middot; FILM &mdash; OBITUARY", "ink",
    "Michael Caine dies at 93",
    "The British screen legend and <b>two-time Academy Award winner</b> has died at 93.",
    "AP", "CONFIRMED", tag="AGED 93"))
G.append(gpanel(12, "slop", "OXFORD &middot; LANGUAGE", "gold",
    "The word: &lsquo;slopaganda&rsquo;",
    "Oxford&rsquo;s Word of the Year: <b>AI-made misinformation</b> and propaganda.",
    "OUP", "OFFICIAL"))
G.append(gpanel(13, "cricket", "CHRISTCHURCH &middot; SPORT", "green",
    "Rain has the final word",
    "India&ndash;NZ ends <b>0&ndash;0</b> in the rain. <b>KL Rahul</b>: Player of the Series.",
    "Wires", "CONFIRMED", tag="SERIES 0&ndash;0"))

BRIEFS = [
    ("Seoul", "Kim Keon Hee <b>5-yr term upheld</b>; 9 yrs", "Reuters"),
    ("Geneva", "UN: <b>war crimes in Lebanon</b>; <b>3,798 dead</b>", "AP"),
    ("Global", "November <b>first month above 2&deg;C</b>", "CNN"),
    ("Mexico City", "<b>Camp-in at vote body</b> Dec 6", "Reuters"),
    ("Jakarta", "State firms to be cut <b>1,000 &rarr; 70</b>", "Reuters"),
    ("Asunci&oacute;n", "Ex-first lady <b>charged</b>; <b>$350,000</b> cited", "Reuters"),
    ("Caracas", "Venezuela <b>weighs leaving OPEC</b>", "Reuters"),
    ("Dhaka", "Hasina <b>defers planned return</b>", "Reuters"),
    ("Washington", "Trump seeks <b>$1.5T defence ask</b>", "Wires"),
    ("Washington", "<b>Epstein-files</b> bill passes Senate", "Wires"),
    ("Khartoum", "<b>UAE quits</b> Sudan peace group", "Wires"),
    ("Ottawa", "<b>AI cyberattacks</b> hit govt networks", "Wires"),
    ("Georgia, US", "Google&rsquo;s <b>$17B data-center</b> plan", "Wires"),
    ("Frankfurt", "ECB readies <b>digital euro pilot</b>", "Wires"),
    ("London", "Parliament <b>bans smart glasses</b>", "Wires"),
    ("The Hague", "US ASML plan <b>&lsquo;extremely unwise&rsquo;</b>", "Wires"),
    ("Mumbai", "Tata puts <b>&#8377;11,500 cr</b> into Air India", "Wires"),
    ("West Bank", "Israel <b>razes six settler outposts</b>", "Wires"),
    ("Beirut", "Hezbollah backers <b>protest again</b>", "Wires"),
    ("Damascus", "Trump clears <b>US aid for Syria</b>", "Wires"),
    ("Washington", "Schumer <b>survives challenge</b>", "Wires"),
    ("Science", "<b>Ancient range</b> bigger than any on Earth", "Wires"),
    ("Markets", "Gold eases to <b>$3,645/oz</b>", "Reuters"),
    ("Washington", "Fort Hood shooter <b>execution Dec 5</b>", "Reuters"),
    ("Washington", "<b>IMF, WB chiefs not invited</b> to G20", "Reuters"),
    ("Abu Dhabi", "UAE nears <b>$800M BrahMos deal</b>", "Reuters"),
    ("Washington", "Vote due on <b>Saudi nuclear deal</b>", "Reuters"),
    ("Berlin", "<b>&euro;6.7B space-defence package</b> due", "Wires"),
    ("Los Angeles", "<b>Flash-flood warnings</b>, S. California", "Wires"),
    ("Mauritania", "<b>Hundreds feared dead</b> at sea", "Wires"),
    ("World Chess", "Gukesh <b>draws Game 7</b>", "Wires"),
]

def briefs_html():
    items = []
    for i, (place, txt, source) in enumerate(BRIEFS):
        n = 14 + i
        items.append(f'<div class="brief"><span><span class="bn">{n}</span><b>{place}:</b> {txt}</span><span class="bsrc">{source}</span></div>')
    per = (len(items) + 2) // 3
    cols = [items[0:per], items[per:2 * per], items[2 * per:]]
    return ('<div class="bcols3">'
            + "".join('<div class="bcol3">' + "".join(c) + '</div>' for c in cols)
            + '</div>')

PINS = [(1, 66, 40), (2, 18, 30), (3, 53, 22), (4, 59, 39), (5, 78, 31),
        (6, 23, 32), (7, 25.5, 36), (8, 84, 34), (9, 56, 24.5), (10, 16, 38),
        (11, 46, 21), (12, 44.3, 18), (13, 95, 94)]
MAPKEY = "1 New Delhi &middot; 2 Omaha &middot; 3 Kyiv &middot; 4 Hormuz Strait &middot; 5 Beijing &middot; 6&ndash;7 Washington &middot; 8 Tokyo &middot; 9 Kharkiv &middot; 10 Texas &middot; 11 London &middot; 12 Oxford &middot; 13 Christchurch"

def map_html():
    pins = "".join(f'<span class="pin" style="left:{x}%;top:{y}%">{n}</span>' for n, x, y in PINS)
    return (f'<div class="mapbox"><h4>WHERE IT HAPPENED <span>PINS 1&ndash;13</span></h4>'
            f'<div class="mapwrap">{MAP_SVG}{pins}</div>'
            f'<div class="mapkey">{MAPKEY}</div></div>')

DATECHECK = '''<div class="datecheck"><b>DATE CHECK</b> &mdash; Every story here happened, or was first reported, on <b>Thu 3 Dec 2026</b>. <b>Left out as not Thursday news:</b> Tuesday&rsquo;s US&ndash;FAO funding row, and Saturday&rsquo;s Kyiv strike (3 dead). <b>Dated earlier, reported Thursday:</b> the UN Lebanon assessment (published 1 Dec) and both obituaries (Buffett and Caine died Tue 1 Dec). <b>Hour not proven:</b> SpaceX&rsquo;s Dec 4 liftoff time. Ukraine tolls are officials&rsquo; counts and still rising.</div>'''
LEGEND = '''<div class="legend"><span><span class="chip c-off">OFFICIAL</span> authority&rsquo;s own word</span><span><span class="chip c-conf">CONFIRMED</span> 2+ outlets</span><span><span class="chip c-rep">REPORTED</span> one outlet</span><span><span class="chip c-claim">CLAIM</span> one side, unverified</span><span class="lright">Scenes are drawings, not photos &middot; times UTC</span></div>'''

html = f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Condensed:wght@600;700&family=Noto+Sans:ital,wght@0,400;0,600;0,700;1,400&family=Noto+Serif+Display:ital,wght@0,700;0,900;1,700&family=Noto+Serif:wght@700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<div class="page">
{TOPSTRIP}
{TITLE}
{STATS}
{TALLY}
{TIMELINE}
<div class="leads">{LEAD1}{LEAD2}{LEAD3}</div>
<div class="grid">{"".join(G)}</div>
<div class="bottom">{map_html()}<div class="briefs"><div class="briefhead">ALSO ON THURSDAY <span>31 MORE (14&ndash;44), EACH WITH ITS SOURCE</span></div>{briefs_html()}</div></div>
{DATECHECK}
<div class="footer" style="display:none"></div>
{LEGEND}
</div></body></html>'''

(W / "candH.html").write_text(html)
print("wrote candH.html; briefs:", len(BRIEFS), "; panels: 13; total:", 13 + len(BRIEFS))
