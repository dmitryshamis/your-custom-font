# Printable handwriting-font drawing template (US Letter). Writes drawing-template.html; print to PDF with Chrome.
# Each character gets a row of boxes with guide lines: cap height (dashed), x-height (dashed), baseline (solid), descender (dotted).
import html as H

UPPER=list('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
LOWER=list('abcdefghijklmnopqrstuvwxyz')
DIGITS=list('0123456789')
PUNCT=['.',',',':',';','!','?','’|apostrophe + closing quote','‘|opening single quote','“|opening double quote','”|closing double quote','"|straight quote','-|hyphen','–|en dash','—|em dash','(','[','{',')',']','}','/','\\','&','@','#','%','*','+','=','<','>','_','|','…|ellipsis']
SYMB=['$','€','£','¥','¢','°','×','÷','±','~','^','©','™','•|bullet: how you list','→|arrow','←|arrow','↑|arrow','↓|arrow','✓|check','✗|cross']
INTL=['´|acute, for é','`|grave, for è','¨|umlaut, for ü','ˆ|circumflex, for ê','˜|tilde, for ñ','¸|cedilla, for ç','˚|ring, for å','ˇ|caron, for š','ß','ø','Ø','æ','Æ','œ','Œ','¡','¿','«','»']
JOINS=['th','Th','ff','fi','fl','ffi','ffl','ft','tt','ti','li','st','ck','To','Tr','Te','Ta','Tu','Ty','Yo','Wa','We','Wo','Wh','Fa','Fo','Va','Pa','Po','Pr','er','re','on','an','in','or','ou','es']
DOUBLES=['ll','ss','ee','oo','rr','pp','mm','nn','cc','dd','gg','bb','zz']

def code(ch):
    if len(ch)==1: return f'U+{ord(ch):04X}'
    return '_'.join(ch)
def box(): return '<div class="b"><i class="cap"></i><i class="xh"></i><i class="bl"></i><i class="ds"></i></div>'
def row(label,n,note=''):
    lab=H.escape(label)
    return f'<div class="r"><div class="lab"><b>{lab}</b>{f"<em>{H.escape(note)}</em>" if note else ""}<code>{code(label)}</code></div><div class="bx n{n}">{box()*n}</div></div>'
def lab_row(x,n):
    ch,_,note=(x,'','') if x=='|' else x.partition('|')
    if ch=='|': note='vertical bar'
    em=f'<em>{H.escape(note)}</em>' if note else ''
    return f'<div class="r"><div class="lab"><b>{H.escape(ch)}</b>{em}<code>{code(ch)}</code></div><div class="bx n{n}">{box()*n}</div></div>'
def half(items,n): # two characters per row, n boxes each
    out=''
    for i in range(0,len(items),2):
        pair=items[i:i+2]
        out+='<div class="r2">'+''.join(lab_row(x,n) for x in pair)+'</div><!--r-->'
    return out
ROW_H=.98; H4_H=.36; USABLE=9.75  # inches inside a page, footer excluded
def intro_h(intro):
    import re
    n=len(re.sub('<[^>]+>','',intro)); lines=-(-n//118)
    return .48+lines*.2+.12
BLOCKS=[]
def sec(title,intro,units):
    """Emit a flat stream; the page script packs it onto letter pages, sections run on, rows never split."""
    t=H.escape(title)
    BLOCKS.append(f'<div class="blk" data-k="h" data-t="{t}"><h2>{title}</h2><p class="in">{intro}</p></div>')
    for html,_ in units:
        k='s' if html.startswith('<h4') else 'r'
        BLOCKS.append(f'<div class="blk" data-k="{k}" data-t="{t}">{html}</div>')
def rows(items,n): return [(row(c,n),ROW_H) for c in items]
def halves(items,n): return [(x,ROW_H) for x in half(items,n).split('<!--r-->') if x]
guide='''<div class="key"><div class="b big"><i class="cap"></i><i class="xh"></i><i class="bl"></i><i class="ds"></i>
<svg class="ex" viewBox="0 0 100 100" aria-hidden="true"><text x="5" y="56" font-size="62">Aa</text></svg><span class="k k1">capital height</span><span class="k k2">small-letter height</span><span class="k k3">baseline: letters sit here</span><span class="k k4">tails drop to here (g j p q y)</span></div></div>'''

cover=f'''<div class="cover">
<p class="kick">Handwriting font · drawing template</p>
<h1>Draw your font.</h1>
<p class="lede">Everything a handwriting font needs, on paper. Fill it out with one pen, scan it, and turn it into a font.</p>
<div class="two"><div>
<h3>Before you start</h3>
<ul>
<li><b>Print at Actual size</b> (100%, no “fit to page”) on US Letter, so every box comes out the same size.</li>
<li><b>One dark felt-tip or marker, start to finish.</b> Not pencil or a light ballpoint: the scan needs dark, solid lines. Pick the one that feels most like your everyday pen.</li>
<li><b>Same paper, same scanner.</b> Anything you draw later has to match what you draw today.</li>
<li><b>Write at your normal size.</b> Don't shrink letters to fit a box or stretch them to fill it. Letters that get rescaled later look off.</li>
<li><b>Write the way you write.</b> Not your neatest. Not a performance. The wobble is the point.</li>
<li><b>Fill every box with a fresh version.</b> Lowercase gets 6 because you use it most. Several versions let the font rotate them, so double letters never match.</li>
<li><b>Skip what you never use.</b> If you'd never write ¥ or ß, leave it blank.</li>
<li><b>Mess one up? Cross it out</b> and use the spare box. Don't trace over it.</li>
</ul></div><div>
<h3>The guide lines</h3>
<p>Every box has the same four lines. Sit each letter on the solid baseline, as you would on lined paper. Small letters reach the lower dashed line, capitals and tall letters (b d f h k l t) the top one, and tails drop to the dotted line. It\u2019s ok if you go above or below the lines if that\u2019s how you write. This should look like your handwriting.</p>
{guide}
<h3>When you're done</h3>
<ul>
<li><b>Scan to one PDF at 600 dpi</b>, black and white or greyscale, every page in order, including this one. A flatbed scan beats a phone photo. Keep the black corner squares in the scan.</li>
<li><b>Proof with real words</b> once it's built: your name, "Thank you", "Today", a date, a price.</li>
<li><b>Fix problems by drawing again</b>, never by editing your strokes.</li>
</ul></div></div>
<p class="foot">Pages: 1 capitals · 2 lowercase · 3 numbers · 4 punctuation · 5 symbols · 6 accents + international · 7 joins + doubles</p>
</div>'''

sec('1 · Capitals','5 of each. Check your capitals against each other when you’re done: if your Y towers over your T here, it will in the font too.',rows(UPPER,5))
sec('2 · Lowercase','6 of each: these are the letters you type most. Draw j, g, p, q and y with their tails dropping below the baseline, at your normal size.',rows(LOWER,6))
sec('3 · Numbers','5 of each. Dates and prices show up more than you think.',rows(DIGITS,5))
sec('4 · Punctuation','3 of each. Draw quotes the way you write them, curly if that’s how your hand does it.',halves(PUNCT,3))
sec('5 · Symbols','3 of each. The bullet is however you start a list: a dot, a dash, an arrow. Draw your own; it’s one of the most personal characters in the set.',halves(SYMB,3))
sec('6 · Accents and international','Draw the accent marks on their own, small, at the height you’d put them over a letter. The font builds é è ü ê ñ ç and the rest from your letters plus your accent, so you only draw each mark once. Draw the letters with their own shapes (ß ø æ œ) in full.',halves(INTL,3))
sec('7 · Joins and doubles','<b>Joins</b> are pairs you write as one shape or tucked together: a shared crossbar on ff and tt, an h that grows out of a t, the o that tucks under a T. Write each pair in one go, the way your hand does it naturally, and keep each version inside its own box so it doesn’t touch the next one. The font swaps them in automatically. <b>Doubles</b>: only draw these if you write them differently from two single letters (most people don’t; the font’s rotation handles the rest).',
    [('<h4>Joins (3 of each)</h4>',H4_H)]+rows(JOINS,3)+[('<h4>Doubles (2 of each, optional)</h4>',H4_H)]+halves(DOUBLES,2))
body=f'<div class="page">{cover}</div><div id="src">'+''.join(BLOCKS)+'</div>'
css='''
@page{size:8.5in 11in;margin:0}
*{box-sizing:border-box}html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;color:#0B1530;font:10pt/1.45 "Newsreader",Georgia,serif;background:#fff}
main{margin:0}
.reg{position:absolute;width:.16in;height:.16in;background:#000}.reg.tl{left:.22in;top:.22in}.reg.tr{right:.22in;top:.22in}.reg.bl{left:.22in;bottom:.22in}.reg.br{right:.22in;bottom:.22in}
.lab code{display:block;font:6.5pt/1.2 ui-monospace,Menlo,monospace;color:#8b93a5;margin-top:.02in;letter-spacing:.02em}
.page{position:relative;width:8.5in;height:11in;padding:.5in .5in .45in;overflow:hidden;break-after:page;page-break-after:always;background:#fff}
.page:last-of-type{break-after:auto;page-break-after:auto}#src{width:7.5in;position:absolute;left:-9999px;top:0}.blk{display:flow-root}.blk h2{margin-top:0}.blk[data-k=h]{padding-top:.08in}
.pn{position:absolute;left:.5in;right:.5in;bottom:.3in;display:flex;justify-content:space-between;font:8pt/1 "League Spartan",sans-serif;letter-spacing:.06em;color:#8b93a5}
h2.cont span{font:400 10pt "Newsreader",serif;color:#8b93a5;margin-left:.08in}h2.cont{margin-bottom:.14in}
h1{font:600 44pt/1 "League Spartan",sans-serif;margin:.1in 0 .12in}
h2{font:600 20pt/1.1 "League Spartan",sans-serif;margin:0 0 .04in}
h3{font:600 12pt/1.2 "League Spartan",sans-serif;margin:.18in 0 .06in}
h4{font:600 11pt/1.2 "League Spartan",sans-serif;margin:.14in 0 .04in}
.kick{font:600 8pt/1 "League Spartan",sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#5b6478;margin:0}
.lede{font-size:14pt;line-height:1.35;max-width:5.6in;margin:0 0 .1in}
.cover ul{padding-left:1.1em;margin:.04in 0}.cover li{margin:0 0 .05in}
.two{display:grid;grid-template-columns:1fr 1fr;gap:.35in}
.foot{margin-top:.25in;padding-top:.08in;border-top:1px solid #d9dde6;color:#5b6478;font-size:9pt}
.in{margin:0 0 .1in;color:#3c4558;max-width:7.2in}
.r{display:grid;grid-template-columns:.62in 1fr;gap:.08in;align-items:center;break-inside:avoid;margin-bottom:.07in}
.r2{display:grid;grid-template-columns:1fr 1fr;gap:.2in;break-inside:avoid}
.lab b{display:block;font:600 15pt/1.05 "League Spartan",sans-serif}
.lab em{display:block;font-size:7.5pt;line-height:1.2;color:#5b6478;font-style:normal}
.r2 .lab b{font-size:13pt;white-space:nowrap}.r2 .r{grid-template-columns:.7in 1fr}
.bx{display:grid;gap:.06in}.n6{grid-template-columns:repeat(6,1fr)}.n5{grid-template-columns:repeat(5,1fr)}.n4{grid-template-columns:repeat(4,1fr)}.n3{grid-template-columns:repeat(3,1fr)}.n2{grid-template-columns:repeat(2,1fr)}
.b{position:relative;height:.85in;border:1px solid #8b93a5;border-radius:2px}
.b i{position:absolute;left:0;right:0;height:0}
.b .cap{top:12%;border-top:1px dashed #c3c9d6}.b .xh{top:32%;border-top:1px dashed #c3c9d6}
.b .bl{top:56%;border-top:1.2px solid #8b93a5}.b .ds{top:86%;border-top:1px dotted #c3c9d6}
.key{margin:.08in 0}.key .ex{position:absolute;left:0;top:0;height:100%;width:auto;overflow:visible;fill:#0B1530;font-family:"League Spartan";font-weight:600}.key .big{height:1.5in;width:100%}
.k{position:absolute;right:.08in;font:9pt/1 "Newsreader",serif;color:#5b6478;transform:translateY(-120%)}
.k1{top:12%}.k2{top:32%}.k3{top:56%}.k4{top:86%}
.own{margin-top:.06in}.own .wl{display:block;border-bottom:1px solid #0B1530;width:.7in;height:.3in}.ownnote{font-size:9.5pt;margin:0 0 .08in;max-width:6.4in}
@media screen{body{background:#ECECE9;padding:30px 0}main{display:flex;flex-direction:column;align-items:center;gap:30px}.page{box-shadow:0 1px 6px rgba(0,0,0,.1)}.dl{display:block;width:8.5in;margin:0 auto 18px;font:600 11pt "League Spartan",sans-serif;color:#0B1530}}
@media print{.dl{display:none}body{background:#fff}}
'''
JS=r'''<script>
(document.fonts?document.fonts.ready:Promise.resolve()).then(function(){
  const src=document.getElementById('src'), main=document.querySelector('main');
  const IN=96, LIMIT=11*IN-0.62*IN;            // content area: top margin .5in, footer zone .62in
  const blks=[...src.children];
  let page, used;
  function newPage(){page=document.createElement('div');page.className='page';main.insertBefore(page,src);used=0.5*IN;}
  function h(el){const r=el.getBoundingClientRect();return r.height+parseFloat(getComputedStyle(el).marginBottom||0);}
  function measure(el){src.appendChild(el);const v=h(el);return v;}
  newPage();
  for(let i=0;i<blks.length;i++){
    const b=blks[i], k=b.dataset.k;
    let need=measure(b);
    // keep a section header or sub-heading with the next two rows
    if(k!=='r'){let j=i+1,n=0;while(j<blks.length&&n<2&&blks[j].dataset.k!=='h'){need+=h(blks[j]);if(blks[j].dataset.k==='r')n++;j++;}}
    if(used+need>LIMIT && page.childElementCount){
      newPage();
      if(k!=='h'){const c=document.createElement('div');c.className='blk';c.innerHTML='<h2 class="cont">'+b.dataset.t+' <span>continued</span></h2>';page.appendChild(c);used+=h(c);}
    }
    page.appendChild(b); used+=h(b);
  }
  src.remove();
  const pages=[...document.querySelectorAll('.page')];
  pages.forEach((p,i)=>{const f=document.createElement('div');f.className='pn';['tl','tr','bl','br'].forEach(c=>{const m=document.createElement('i');m.className='reg '+c;p.appendChild(m);});f.innerHTML='Handwriting font · drawing template<span>'+(i+1)+' / '+pages.length+'</span>';p.appendChild(f);});
  document.body.dataset.pages=pages.length;
});
</script>'''
page=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Handwriting font: drawing template</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<link href="https://fonts.googleapis.com/css2?family=League+Spartan:wght@600&family=Newsreader:opsz,wght@6..72,400&display=swap" rel="stylesheet">
<style>{css}</style></head><body><p class="dl">US Letter, 8.5×11. Print at 100% (Actual size), no “fit to page”.</p><main>{body}</main>{JS}</body></html>'''
open('drawing-template.html','w').write(page); print('ok')
