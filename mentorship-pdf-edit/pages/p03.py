import json,sys
mode=sys.argv[1]
orig = mode=='orig'
c1h = 'Committed, capable, stuck' if orig else 'Committed, capable'
c1 = ["You coach full-time, or you're ready to commit to it.","You train clients in the gym, online, or both.","You earn somewhere between $4K and $40K a month coaching.","You already know a lot about coaching, training and client success."]
if not orig: c1.append("You recognize the better you are, the better your business. The product is you.")
c1.append("You see AI changing the game and you want to be on the right side of it.")
c2 = ["<b>Purpose.</b> Work that makes an impact and makes you feel valued.","<b>Fulfillment.</b> Living in alignment with who you are.","<b>Wealth.</b> The freedom to do more of what matters.","To be sought after and valuable to a sophisticated buyer.","Certainty in your skills. Confidence you can get a result."]
c3 = ["A lead acquisition roadmap.","Ice breakers. How to get new clients.","How to make the sale and ask for money.","How to attract the right clients."]
if orig:
    btxt = "<p>You have a product problem. The product is you: the way you look, perform, communicate and lead, and your ability to apply what you know to the person in front of you. Fix that, and the rest gets easier. Your body, your mind and your confidence become your best marketing tool.</p>"
else:
    btxt = ("<p>You have a product/market-fit problem.</p>"
            "<p>People keep coming back when the product is spectacular.</p>"
            "<p>In an increasingly competitive world, you must upgrade you, your product, and your service.</p>"
            "<p>The way you look, perform, communicate and lead, and your ability to apply what you know to the person in front of you. Fix that, and the rest gets easier. Your body, your mind and your confidence become your best marketing tool.</p>")
ul = lambda xs: '<ul>'+''.join('<li>'+x+'</li>' for x in xs)+'</ul>'
TW = '262pt' if orig else sys.argv[2] if len(sys.argv)>2 else '300pt'
html = f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Nunito+Sans:opsz,wght@6..12,200..900&family=Cormorant+Garamond:ital,wght@0,300;1,300&display=block">
<style>
html,body{{margin:0;width:612pt;height:792pt;background:transparent}}
.patch{{position:absolute;left:48pt;top:160pt;width:516pt;height:576pt;background:rgb(243,239,232)}}
.wrap{{position:absolute;left:54pt;top:164.2pt;width:504pt}}
.cards{{display:flex;gap:13.6pt}}
.card{{width:158.8pt;box-sizing:border-box;background:rgb(232,226,216);padding:14.4pt 15.8pt {'18pt' if orig else '10pt'};{'height:320.4pt' if orig else ''}}}
.lab{{font-family:'Nunito Sans';font-weight:800;font-size:7.7pt;line-height:14.3pt;letter-spacing:.15em;color:rgb(143,128,105);font-variation-settings:'opsz' 12}}
h3{{font-family:'Cormorant Garamond';font-weight:300;font-size:17.06pt;line-height:18.7pt;margin:2.8pt 0 0;color:#111}}
ul{{list-style:none;margin:8.7pt 0 0;padding:0}}
li{{position:relative;padding-left:12.3pt;font-family:'Nunito Sans';font-weight:400;font-size:10pt;line-height:14.3pt;color:rgb(42,42,42);font-variation-settings:'opsz' 12}}
li+li{{margin-top:5.2pt}}
li b{{font-weight:700;color:#111}}
li:before{{content:'\\2013';position:absolute;left:-1.5pt;color:#111}}
.box{{margin-top:{'24.8pt' if orig else '16pt'};background:rgb(8,24,47);display:flex;align-items:center;padding:{'24pt 28pt 24pt 23pt' if orig else '18pt 24pt 18pt 23pt'};{'height:130.3pt;box-sizing:border-box' if orig else ''}}}
.bh{{flex:1;padding-right:14pt;font-family:'Cormorant Garamond';font-weight:300;font-size:24.08pt;line-height:30pt;color:rgb(244,239,230);margin:0}}
.bt{{width:{TW};font-family:'Nunito Sans';font-weight:400;font-size:10pt;line-height:15pt;color:rgb(233,228,218);font-variation-settings:'opsz' 12}}
.bt p{{margin:0}} .bt p+p{{margin-top:7pt}}
</style></head><body><div class="patch"></div><div class="wrap">
<div class="cards">
<div class="card"><div class="lab">WHO YOU ARE</div><h3>{c1h}</h3>{ul(c1)}</div>
<div class="card"><div class="lab">WHAT YOU WANT</div><h3>Purpose, fulfillment, wealth</h3>{ul(c2)}</div>
<div class="card"><div class="lab">WHAT YOU THINK IS WRONG</div><h3>"I need more leads"</h3>{ul(c3)}</div>
</div>
<div class="box"><p class="bh">You don't have a <i>lead</i> problem.</p><div class="bt">{btxt}</div></div>
</div>
<script>window.measure=()=>JSON.stringify(['.card','.box','.bt','li'].map(q=>{{const r=document.querySelector(q).getBoundingClientRect();return [q,+(r.top*.75).toFixed(1),+(r.bottom*.75).toFixed(1),+(r.left*.75).toFixed(1)]}}))</script>
</body></html>'''
open(sys.argv[-1],'w').write(html)
