import sys
orig = sys.argv[1]=='orig'
rows = [
 ("Product" if orig else "Product-Market Fit",
  "You don't practice what you preach. Clients sense it and don't buy in." if orig else "You're selling diamonds and delivering donuts that your ideal client can get ANYWHERE!",
  "You become the product. You live the method as a client first, with 100% adherence as the standard." if orig else "What makes you stand out from everyone else?<br>You must clearly understand the client. You must effectively communicate and deliver what they want, need, and expect. Your product becomes undeniable. You live the method as a client first, with 100% adherence as the standard."),
 ("Communication","You don't know how a client defines success. Expectations go unmanaged.","Calibrated questions, Define Success, and expectations and standards set from the first call."),
 ("Leadership","You tell clients what to do. People don't want to be told. They want to be led.","How leaders think, act and operate. You set the tone in every session."),
 ("Mindset","You're not confident in yourself or in your ability to get a result.","Confidence built the only way it lasts: challenge, commitment and undeniable capability."),
 ("Focus","Chasing new clients instead of overdelivering to the ones you have. Consuming, not applying.","The 16 hour audit, your DT5 and a weekly rhythm built on application."),
 ("Skillset","Exercise selection, exercise correction, training around pain and poor mobility.","Exercise mechanics, assessment, positional control and arousal control, coached live."),
 ("Results framework","No intake or assessment process. Progress is a feeling, not a fact.","The MI diagnostic, a written Blueprint and a retest every 30 days."),
 ("Retention","Clients don't follow through. That is not the client's fault.","Behavior change, habits that last, weekly check-ins, and a results, retention, renewal and referral process."),
 ("Systems","No repeatable process, no clear offer, no leverage on your time.","Your client journey, your offer and value ladder, and AI agents that simplify, systematize and scale."),
]
trs = ''.join(f'<div class="r"><div class="n">{a}</div><div class="l">{b}</div><div class="f">{c}</div></div>' for a,b,c in rows)
html = f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Nunito+Sans:opsz,wght@6..12,200..900&family=Cormorant+Garamond:ital,wght@0,300;1,300&display=block">
<style>
html,body{{margin:0;width:612pt;height:792pt;background:transparent}}
.patch{{position:absolute;left:48pt;top:186.6pt;width:516pt;height:{'420pt' if orig else '555pt'};background:rgb(232,226,216)}}
.t{{position:absolute;left:54pt;top:186.35pt;width:504pt}}
.r{{display:flex;padding:5.8pt 0 5.2pt;border-bottom:0.75pt solid rgb(203,195,182)}}
.n{{width:119.7pt;padding-left:5.8pt;box-sizing:border-box;font-family:'Cormorant Garamond';font-weight:300;font-size:16.03pt;line-height:16.5pt;color:#111}}
.l{{width:186.1pt;padding-right:11.1pt;box-sizing:border-box;font-family:'Nunito Sans';font-weight:400;font-size:8.9pt;line-height:12.75pt;color:rgb(42,42,42);font-variation-settings:'opsz' 12}}
.f{{width:192pt;font-family:'Nunito Sans';font-weight:600;font-size:8.9pt;line-height:12.75pt;color:#111;font-variation-settings:'opsz' 12}}
</style></head><body><div class="patch"></div><div class="t">{trs}</div>
<script>window.measure=()=>JSON.stringify([...document.querySelectorAll('.r')].map(r=>+(r.getBoundingClientRect().bottom*.75).toFixed(1)))</script>
</body></html>'''
open(sys.argv[2],'w').write(html)
