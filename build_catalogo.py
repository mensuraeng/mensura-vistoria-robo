#!/usr/bin/env python3
"""Gera o PDF do catálogo MENSURA CL-VE-02 (fichas completas, 2 por página)."""
import base64, html, asyncio
from pathlib import Path
from catalogo_cl_ve_02 import CAT, CAPTURA, PRIORIDADE, SISTEMAS, REV, cobertura, NATUREZA_ROT
W = Path(__file__).parent
e = html.escape
LOGO = base64.b64encode((W / 'logo-a.png').read_bytes()).decode()
LOGO_S = base64.b64encode((W / 'logo-b.png').read_bytes()).decode()
COB = cobertura()
SNOME = dict(SISTEMAS)

def head():
    return f'<div class="hd"><span>Catálogo de defeitos de vistoria de entrega · CL-VE-02 · Rev. 01</span><img src="data:image/png;base64,{LOGO_S}"></div>'
def foot():
    return '<div class="ft"><span>MENSURA Engenharia · Vistoria Robô · minuta técnica</span><span>Página @N de @T</span></div>'

def ficha(d):
    caps = ''.join(f'<span class="cap {c}{" pri" if i == 0 else ""}">{c} · {e(CAPTURA[c])}</span>' for i, c in enumerate(d['captura']))
    onde = ''.join(f'<li><b>{i+1}</b>{e(x)}</li>' for i, x in enumerate(d['onde_olhar']))
    gat = ''.join(f'<div class="g {k}"><span class="pr {k}">{k}</span>{e(v) if v else "<i>não se aplica</i>"}</div>' for k, v in d['gatilhos'].items())
    test = ''.join(f'<li>{e(x)}</li>' for x in d['como_testar'])
    itens = ', '.join(d['itens_cl_ve_01']) or '—'
    return f'''<article class="fi">
<div class="t"><span class="id">{d['id']}</span><div><small>{d['sistema']} · {e(SNOME[d['sistema']])} · CL-VE-01: {itens} · {e(NATUREZA_ROT[d['natureza']])}</small><h3>{e(d['titulo'])}</h3></div></div>
<div class="caps">{caps}{'<span class="t3">FALHA APARENTE · REGISTRAR NO ATO DA ENTREGA (NBR 17170)</span>' if d['falha_aparente_17170'] else ''}</div>
<div class="cn"><div class="c"><b>CONFORME</b>{e(d['conforme'])}</div><div class="n"><b>NÃO CONFORME</b>{e(d['nao_conforme'])}</div></div>
<div class="g3"><div><h4>ONDE OLHAR</h4><ol class="oo">{onde}</ol></div>
<div><h4>COMO TESTAR</h4><ul>{test}</ul><p class="ins"><b>Instrumento:</b> {e(d['instrumento'])}</p></div>
<div><h4>PRIORIDADE</h4>{gat}</div></div>
{('<div class="crt"><b>Critério de referência:</b> '+e(d['criterio'])+'</div>') if d['criterio'] else ''}{('<div class="crt gar"><b>Garantia recomendada (NBR 17170, T2):</b> '+e(d['garantia_17170'])+'</div>') if d['garantia_17170'] else ''}
<div class="lau"><h4>PARA O LAUDO</h4><code>{e(d['frase_laudo']).replace('Recomenda-se','Recomenda‑se')}</code></div>
<div class="rod"><span class="er"><b>Erro comum:</b> {e(d['erro_comum'])}</span><span class="nr"><b>Referência:</b> {e(' · '.join(d['normas']))}</span></div>
</article>'''

pages = []
cnt = {k: sum(1 for d in CAT if d['sistema'] == k) for k, _ in SISTEMAS}
srows = ''.join(f'<tr><td class="cd">{k}</td><td>{e(n)}</td><td class="n">{cnt[k]}</td><td>{CAT[[d["sistema"] for d in CAT].index(k)]["id"]} a {[d for d in CAT if d["sistema"]==k][-1]["id"]}</td></tr>' for k, n in SISTEMAS)
legc = ''.join(f'<tr><td class="cd">{k}</td><td>{e(v)}</td><td class="n">{COB["principal"][k]}</td></tr>' for k, v in CAPTURA.items())
legp = ''.join(f'<div><span class="pr {k}">{k}</span>{e(v)}</div>' for k, v in PRIORIDADE.items())
pages.append(f'''<section class="pg capa">
<div class="tag">CATÁLOGO TÉCNICO · CL-VE-02</div>
<img class="lg" src="data:image/png;base64,{LOGO}">
<h1>Catálogo de defeitos<br>da vistoria de entrega</h1>
<p class="sub">{COB['total']} defeitos em {len(SISTEMAS)} sistemas. Para cada um: critério de conformidade, onde olhar, como testar, prioridade, frase do laudo e quem capta o defeito: robô, sensor, técnico ou documento.</p>
<div class="kp"><div><b>{COB['robo_sozinho']}</b>o robô capta sozinho</div><div><b>{COB['robo_triagem']}</b>o robô faz a triagem, o técnico confirma</div><div><b>{COB['so_humano']}</b>só técnico ou documento</div></div>
<p class="nota">Previsão de cobertura a medir no piloto. {e(REV)}.</p>
<div class="two"><div><h4>SISTEMAS</h4><table><tr><th></th><th>SISTEMA</th><th>QTD.</th><th>FICHAS</th></tr>{srows}</table></div>
<div><h4>CAPTURA (PRINCIPAL)</h4><table><tr><th></th><th>QUEM CAPTA</th><th>QTD.</th></tr>{legc}</table>
<h4>PRIORIDADE (CRITÉRIO MENSURA)</h4><div class="prl">{legp}</div></div></div>
<p class="nota"><b>Enquadramento:</b> vistoria de entrega é vistoria de constatação com análise comparativa de conformidade (ABNT NBR 13752:2024) frente a projeto, memorial e normas. {sum(d['falha_aparente_17170'] for d in CAT)} fichas são falhas aparentes que a ABNT NBR 17170:2022 (9.4, Tabela 3) manda identificar no ato da entrega; {sum(1 for d in CAT if d['garantia_17170'])} trazem o prazo de garantia recomendado (Tabela 2) e {sum(1 for d in CAT if d['criterio'])} trazem critério numérico. A prioridade P1–P3 é critério MENSURA, não tabela de norma. RSEN considera LiDAR com precisão de centímetros: tolerâncias em milímetros (prumo, planeza, ressalto) ficam com o técnico. As normas citadas são referência de consulta; os valores numéricos devem ser conferidos na edição vigente; o laudo não substitui ensaio de conformidade.</p>
{foot()}</section>''')
for i in range(0, len(CAT), 2):
    pages.append(f'<section class="pg">{head()}{"".join(ficha(d) for d in CAT[i:i+2])}{foot()}</section>')
T = len(pages)
body = ''.join(p.replace('@N', str(n)).replace('@T', str(T)) for n, p in enumerate(pages, 1))
CSS = '''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;color:#1f2a26;font-size:12px}
.pg{width:210mm;height:297mm;padding:15mm 14mm 13mm;position:relative;overflow:hidden;page-break-after:always}
.hd{position:absolute;top:6mm;left:14mm;right:14mm;display:flex;justify-content:space-between;align-items:center;color:#4f5c57;border-bottom:1px solid #e3e8e6;padding-bottom:4px}.hd img{height:14px}
.ft{position:absolute;bottom:6mm;left:14mm;right:14mm;display:flex;justify-content:space-between;color:#4f5c57}
h1{font-size:38px;line-height:1.05;margin:22px 0 10px;color:#123c31}h4{font-size:12px;letter-spacing:2px;color:#145a46;margin:10px 0 5px}
.capa .tag{display:inline-block;background:#145a46;color:#fff;padding:0 14px;line-height:40px;font-weight:700;letter-spacing:2px}.capa .lg{display:block;height:58px;margin-top:18px}
.sub{font-size:13px;line-height:1.5;color:#3c4a45}.nota{color:#4f5c57;line-height:1.5}
.kp{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:14px 0 4px}.kp div{border-top:4px solid #145a46;padding-top:6px;color:#3c4a45}.kp b{display:block;font-size:34px;color:#123c31}
.two{display:grid;grid-template-columns:1.2fr 1fr;gap:16px}table{width:100%;border-collapse:collapse}th{text-align:left;font-size:12px;color:#4f5c57;border-bottom:1px solid #cfd8d4;padding:4px}td{padding:4px;border-bottom:1px solid #edf1ef}
.cd{font-weight:700;white-space:nowrap}.n{text-align:right}
.pr{display:inline-block;padding:1px 6px;border-radius:3px;font-weight:700;color:#fff;margin-right:6px}.pr.P1{background:#b3261e}.pr.P2{background:#c77700}.pr.P3{background:#7d8b97}.prl div{margin-bottom:5px;line-height:1.4}
.fi{border:1px solid #d5ddda;border-radius:6px;padding:10px 12px;margin:10px 0 0;height:128mm;overflow:hidden;position:relative}
.t{display:flex;gap:10px;align-items:center}.id{background:#145a46;color:#fff;font-weight:800;font-size:18px;padding:8px 10px;border-radius:4px}.t small{color:#4f5c57;letter-spacing:.5px}.t h3{margin:2px 0 0;font-size:18px;color:#123c31}
.caps{margin:7px 0}.cap{display:inline-block;border:1px solid #145a46;color:#145a46;border-radius:3px;padding:1px 6px;margin-right:6px}.cap.pri{background:#145a46;color:#fff}
.cn{display:grid;grid-template-columns:1fr 1fr;gap:8px}.cn div{padding:6px 8px;border-radius:4px;line-height:1.4}.cn b{display:block;font-size:12px;letter-spacing:1.5px}.cn .c{background:#e3f1e8}.cn .c b{color:#1f6b41}.cn .n{background:#fdf1f0;text-align:left}.cn .n b{color:#b3261e}
.g3{display:grid;grid-template-columns:1fr 1fr 1.1fr;gap:10px}.g3 ul,.g3 ol{margin:0;padding-left:16px;line-height:1.4}.oo{list-style:none;padding-left:0!important}.oo li{margin-bottom:3px}.oo b{display:inline-block;width:18px;height:18px;border-radius:9px;background:#c77700;color:#fff;text-align:center;line-height:18px;margin-right:5px}
.ins{margin:5px 0 0;color:#3c4a45}.g{line-height:1.35;margin-bottom:4px;display:flex;align-items:flex-start}.g .pr{flex:none}.oo li{display:flex}.oo b{flex:none}.g i{color:#7d8b97}
.lau code{display:block;background:#f4f7f6;border-left:3px solid #145a46;padding:6px 8px;font-family:Menlo,monospace;font-size:12px;line-height:1.45;white-space:normal}
.t3{display:inline-block;background:#fff4e0;color:#8a5200;border:1px solid #c77700;border-radius:3px;padding:1px 6px;font-weight:700;font-size:11px}.crt{margin:5px 0 0;padding:4px 8px;background:#eef3f1;border-radius:3px;line-height:1.35}.crt b{color:#145a46}.crt.gar{background:#f6f3ea}.crt.gar b{color:#6b5a1e}
.rod{position:absolute;bottom:8px;left:12px;right:12px;display:grid;grid-template-columns:1.3fr 1fr;gap:10px;line-height:1.35}.er b{color:#b3261e}.nr{color:#4f5c57}'''
doc = f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>MENSURA — Catálogo CL-VE-02</title><style>{CSS}</style></head><body>{body}</body></html>'
(W / 'out').mkdir(exist_ok=True)
(W / 'out/catalogo-cl-ve-02.html').write_text(doc)

from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chrome'); pg = await b.new_page()
        await pg.goto('file://' + str(W / 'out/catalogo-cl-ve-02.html')); await pg.wait_for_timeout(600)
        ov = await pg.evaluate("""[...document.querySelectorAll('.fi')].map(f=>{const r=f.querySelector('.rod').getBoundingClientRect();let m=0;f.querySelectorAll('.lau,.g3,.cn').forEach(x=>{m=Math.max(m,x.getBoundingClientRect().bottom)});return Math.round(r.top-m)})""")
        bad = [(CAT[i]['id'], v) for i, v in enumerate(ov) if v < 4]
        print('fichas', len(ov), 'folga mínima', min(ov), 'estouradas', bad)
        await pg.pdf(path=str(W / 'out/MENSURA-Catalogo-Defeitos-CL-VE-02.pdf'), format='A4', print_background=True, margin={'top': '0', 'bottom': '0', 'left': '0', 'right': '0'})
        await b.close()
asyncio.run(main())
print('páginas', T)
