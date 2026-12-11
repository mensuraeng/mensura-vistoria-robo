#!/usr/bin/env python3
"""Laudo-modelo MENSURA de vistoria de entrega (robô 360° + IA).
Conteúdo 100% MENSURA: checklist próprio CL-VE-01, catálogo de defeitos CL-VE-02, planta genérica, valores ilustrativos.
Conteúdo próprio MENSURA (checklist, catálogo, planta genérica e textos)."""
import base64, html
from catalogo_cl_ve_02 import CAT, BY_ID, CAPTURA, PRIORIDADE, SISTEMAS, cobertura, REV as REVC, NATUREZA_ROT
from pathlib import Path
W = Path(__file__).parent
b64 = lambda p: base64.b64encode((W / p).read_bytes()).decode()
LOGO = b64('logo-a.png'); LOGO_S = b64('logo-b.png')

# ---------- Checklist MENSURA CL-VE-01 ----------
# (código, item, critério, visual?)  visual=False -> só presencial
CL = [
 ('PISOS', [
  ('PS-01','Integridade','Trincas, lascas, peças soltas ou quebradas',True),
  ('PS-02','Planicidade e caimento','Desnível, ressalto e caimento para o ralo (instrumento)',False),
  ('PS-03','Juntas e rejunte','Falhas, fissuras e uniformidade do rejunte',True),
  ('PS-04','Tonalidade','Uniformidade de tom entre peças e lotes',True),
  ('PS-05','Limpeza','Resíduo de obra, argamassa ou tinta',True)]),
 ('RODAPÉS E SOLEIRAS', [
  ('RS-01','Integridade','Danos, emendas aparentes e falhas',True),
  ('RS-02','Fixação e alinhamento','Peças soltas e desalinhadas (toque)',False),
  ('RS-03','Soleiras e baguetes','Presença, assentamento e acabamento',True)]),
 ('PAREDES', [
  ('PV-01','Fissuras e danos','Fissuras, trincas, amassados e furos',True),
  ('PV-02','Pintura','Uniformidade, manchas, escorrimentos e retoques',True),
  ('PV-03','Revestimento cerâmico','Peças, rejunte e recortes em áreas molhadas',True),
  ('PV-04','Prumo e esquadro','Verticalidade e ângulos (instrumento)',False)]),
 ('TETO E FORRO', [
  ('TT-01','Fissuras e manchas','Fissuras, manchas e sinais de umidade',True),
  ('TT-02','Acabamento','Pintura, arremates e alçapões',True)]),
 ('ELÉTRICA', [
  ('EL-01','Tomadas e interruptores','Presença de espelhos e acabamento',True),
  ('EL-02','Pontos de luz','Presença e arremate dos pontos',True),
  ('EL-03','Funcionamento','Acionamento de tomadas, interruptores e campainha',False),
  ('EL-04','Quadro de distribuição','Disjuntores, identificação dos circuitos e DR',False)]),
 ('HIDROSSANITÁRIA', [
  ('HS-01','Bacia sanitária','Presença, fixação, assento e caixa acoplada',True),
  ('HS-02','Metais','Torneiras, registros e acabamentos',True),
  ('HS-03','Chuveiro / ducha','Presença no ponto do box',True),
  ('HS-04','Ralos e grelhas','Presença de grelha e porta-grelha',True),
  ('HS-05','Funcionamento e estanqueidade','Vazão, descarga, vazamentos e escoamento',False)]),
 ('BANCADAS E LOUÇAS', [
  ('BL-01','Integridade','Trincas, lascas e manchas na pedra e na cuba',True),
  ('BL-02','Fixação e nivelamento','Apoio, nível e vedação junto à parede',False)]),
 ('PORTAS', [
  ('PT-01','Folha e acabamento','Danos, pintura e acabamento da folha',True),
  ('PT-02','Batente e guarnição','Arremate, fitas de proteção e frestas',True),
  ('PT-03','Ferragens e funcionamento','Fechadura, dobradiças, abertura e fechamento',False)]),
 ('ESQUADRIAS E VIDROS', [
  ('EV-01','Perfis e acabamento','Riscos, amassados e limpeza dos perfis',True),
  ('EV-02','Vidros','Trincas, riscos e etiquetas',True),
  ('EV-03','Vedação e funcionamento','Borrachas, calafetação, abertura e travas',False),
  ('EV-04','Peitoril','Integridade, caimento e pingadeira',True)]),
 ('GUARDA-CORPO', [
  ('GC-01','Altura e fixação','Altura mínima e rigidez (instrumento e esforço)',False),
  ('GC-02','Acabamento','Pintura, corrosão e arremates',True)]),
]
ITEMS = [(cat, *it) for cat, its in CL for it in its]
NITEM = len(ITEMS)
COB = cobertura()

AMB = [
 ('Sala / Cozinha (integradas)', {'HS-01','HS-03','PV-03','GC-01','GC-02'}),
 ('Banheiro', {'PS-04','EV-04','GC-01','GC-02','RS-01','RS-02','EL-04'}),
 ('Dormitório 1', {'HS-01','HS-02','HS-03','HS-04','HS-05','BL-01','BL-02','PV-03','GC-01','GC-02','EL-04'}),
 ('Dormitório 2', {'HS-01','HS-02','HS-03','HS-04','HS-05','BL-01','BL-02','PV-03','GC-01','GC-02','EL-04'}),
 ('Varanda / Área de serviço', {'HS-01','HS-03','PT-01','PT-02','PT-03','EL-04'}),
]
# apontamentos ilustrativos: (ambiente idx, código, ocorrência, descrição, evidência, defeito CL-VE-02, prioridade, redação)
AP = [
 (0,'PS-01','Sem piso acabado','Contrapiso exposto. Confirmar no memorial se o piso é escopo de entrega.','A confirmar','D49','P2',{'ausência/divergência':'ausência','item':'piso acabado'}),
 (0,'RS-01','Sem rodapé','Sem rodapé na base das paredes. Confirmar no memorial se é escopo de entrega.','A confirmar','D49','P2',{'ausência/divergência':'ausência','item':'rodapé'}),
 (1,'PT-02','Fita no batente','Fita azul de proteção ainda no batente.','Visível no vídeo','D26','P3',{'fita de proteção/fresta/guarnição solta':'fita de proteção','remoção/arremate':'remoção'}),
 (1,'HS-01','Bacia sem assento','Bacia sem assento e sem tampa. Confirmar se o assento é escopo de entrega.','Visível no vídeo','D49','P2',{'ausência/divergência':'ausência','item':'assento e tampa da bacia'}),
 (1,'HS-03','Sem chuveiro','Ponto do box só com os registros, sem chuveiro ou ducha. Confirmar escopo.','A confirmar','D49','P2',{'ausência/divergência':'ausência','item':'chuveiro ou ducha'}),
 (1,'HS-04','Ralo sem grelha','Ralo do box como anel aberto, sem porta-grelha visível. Pode estar só protegido.','A confirmar','D35','P3',{'sem grelha/obstruído':'sem grelha','instalação da grelha/desobstrução':'instalação da grelha'}),
 (2,'PS-05','Resíduo no piso','Marcas claras e resíduo sobre o piso laminado, provável pó de obra.','A confirmar','D08','P3',{'tipo':'pó de obra'}),
 (2,'PT-02','Fita no batente','Fita azul de proteção ainda no batente.','Visível no vídeo','D26','P3',{'fita de proteção/fresta/guarnição solta':'fita de proteção','remoção/arremate':'remoção'}),
 (3,'PT-02','Fita no batente','Fita azul de proteção ainda no batente.','Visível no vídeo','D26','P3',{'fita de proteção/fresta/guarnição solta':'fita de proteção','remoção/arremate':'remoção'}),
 (4,'HS-04','Ralo sem grelha','Ralo do piso como anel aberto, sem porta-grelha visível.','A confirmar','D35','P3',{'sem grelha/obstruído':'sem grelha','instalação da grelha/desobstrução':'instalação da grelha'}),
]
for _a in AP:  # coerência: o defeito do catálogo cobre o item do checklist e a prioridade tem gatilho
    assert _a[1] in BY_ID[_a[5]]['itens_cl_ve_01'], _a
    assert BY_ID[_a[5]]['gatilhos'][_a[6]], _a
import re as _re0
def redacao(a):
    """Frase-modelo do catálogo preenchida com as lacunas do apontamento."""
    t = BY_ID[a[5]]['frase_laudo']
    slots = dict(a[7]); slots.setdefault('ambiente', AMB[a[0]][0].lower())
    def f(m):
        k = m.group(1)
        assert k in slots, (a[5], k)
        return slots[k]
    t = _re0.sub(r'\[([^\]]+)\]', f, t)
    return t.replace('Constatado(a) ausência','Constatada ausência').replace('Constatado(a) fita','Constatada fita')
OBS = {  # observações ilustrativas de itens OK
 'EL-01':'Tomadas e interruptores com espelho.', 'PV-02':'Pintura uniforme.', 'PS-01':'Sem peça quebrada visível.',
 'EL-02':'Ponto de luz arrematado, sem luminária (escopo do morador).', 'EV-02':'Vidros sem trinca visível.',
}

def status(ai, code, visual):
    if code in AMB[ai][1]: return 'NA'
    for a, c, *_ in AP:
        if a == ai and c == code: return 'AP'
    return 'OK' if visual else 'VP'

TAB = []
for ai in range(len(AMB)):
    row = {'OK':0,'AP':0,'VP':0,'NA':0}
    for cat, code, item, crit, vis in ITEMS: row[status(ai, code, vis)] += 1
    TAB.append(row)
TOT = {k: sum(r[k] for r in TAB) for k in ('OK','AP','VP','NA')}
CAB = TOT['OK'] + TOT['AP'] + TOT['VP']
assert TOT['AP'] == len(AP)
VISIVEL = sum(1 for a in AP if a[4].startswith('Visível'))

e = html.escape
from PIL import Image as _I
import io as _io
_cache={}
def foto(k, w=1000):
    if (k,w) in _cache: return _cache[(k,w)]
    src = W/'fotos-m'/(k+'.jpg')
    if not src.exists(): src = W/'fotos'/(k+'.png')
    im=_I.open(src).convert('RGB'); im.thumbnail((w,w)); bf=_io.BytesIO(); im.save(bf,'JPEG',quality=80)
    _cache[(k,w)]='data:image/jpeg;base64,'+base64.b64encode(bf.getvalue()).decode(); return _cache[(k,w)]
def pic(k, cap, h=230, w=1000):
    return f'<figure class="ph" style="height:{h}px;background:#dde3e1 url({foto(k,w)}) center/cover"></figure><figcaption>{e(cap)}</figcaption>'
FOTOS = [
 [('i-010','Bancada da cozinha, tomadas e sifão'),('i-011','Piso (contrapiso)'),('i-012','Portas dos dormitórios e do banheiro'),('i-013','Portas da varanda'),('i-014','Porta de entrada (vista de dentro)'),('i-015','Teto e ponto de luz'),('i-016','Parede e base sem rodapé')],
 [('i-019','Área do box: registros e ralo'),('i-020','Bacia, box e porta com fita'),('i-021','Baguete de granito e piso'),('i-022','Lavatório de coluna e bacia'),('i-023','Teto com tampa de inspeção')],
 [('i-028','Porta de acesso, tomadas e rodapé'),('i-029','Janela e rodapé'),('i-030','Parede e canto'),('i-031','Piso laminado'),('i-032','Teto e janela')],
 [('i-035','Teto e porta'),('i-036','Janela, tomadas e rodapé'),('i-037','Parede e tomada'),('i-038','Parede e canto'),('i-039','Janela e piso'),('i-040','Piso laminado')],
 [('i-042','Tanque, torneira, gás e ralo'),('i-043','Guarda-corpo, mureta, piso e ralo'),('i-044','Parede e porta de vidro'),('i-045','Guarda-corpo (vista lateral)'),('i-046','Porta de correr e soleira'),('i-047','Piso cerâmico e ralo'),('i-048','Teto e guarda-corpo')],
]
DET = {0:[('i-017','Detalhe · piso sem acabamento'),('i-018','Detalhe · base sem rodapé')],1:[('i-024','Detalhe · fita no batente'),('i-025','Detalhe · bacia sem assento'),('i-026','Detalhe · registros sem chuveiro'),('i-027','Detalhe · ralo sem grelha')],2:[('i-033','Detalhe · resíduo no piso'),('i-034','Detalhe · fita no batente')],3:[('i-041','Detalhe · fita no batente')],4:[('i-049','Detalhe · ralo sem grelha')]}
CARDS = [('i-004',1,'HS-01'),('i-005',1,'HS-03'),('i-006',1,'HS-04'),('i-007',4,'HS-04'),('i-008',2,'PS-05'),('i-009',1,'PT-02')]
LAB = {'OK':'Sem apontamento','AP':'Apontado','VP':'Verificação presencial','NA':'Não se aplica'}

def head(n):
    return f'''<div class="hd"><span>Laudo de vistoria de entrega · VR-AAAAMMDD-NN · Rev. 01</span>
<img src="data:image/png;base64,{LOGO_S}"></div>'''
def foot(n, total):
    return f'<div class="ft"><span>MENSURA · Modelo de laudo · unidade e cliente anonimizados</span><span>Página {n} de {total}</span></div>'

def ph(label, mark=None, h=230):
    m = f'<div class="mk">{e(mark)}</div>' if mark else ''
    return f'''<figure class="ph" style="height:{h}px"><div class="phin"><svg viewBox="0 0 60 40" width="46"><rect x="2" y="8" width="56" height="30" rx="4" fill="none" stroke="#46534e" stroke-width="2.5"/><circle cx="30" cy="23" r="9" fill="none" stroke="#46534e" stroke-width="2.5"/><rect x="20" y="2" width="20" height="7" rx="2" fill="#46534e"/></svg>
<div>Foto ilustrativa<br><small>vista plana extraída do vídeo 360°</small></div></div>{m}</figure><figcaption>{label}</figcaption>'''

def bar(r):
    t = NITEM
    seg = ''.join(f'<i class="{k}" style="width:{r[k]/t*100:.2f}%"></i>' for k in ('OK','AP','VP','NA'))
    return f'<div class="bar">{seg}</div>'

PLANTA = '''<svg viewBox="0 0 520 360" class="planta">
<defs><pattern id="h" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M0 6L6 0" stroke="#c9d3cf" stroke-width="1"/></pattern></defs>
<g fill="#fff" stroke="#22302b" stroke-width="5">
<rect x="10" y="10" width="300" height="200"/><rect x="310" y="10" width="200" height="150"/><rect x="310" y="160" width="200" height="190"/>
<rect x="10" y="210" width="170" height="140"/><rect x="180" y="210" width="130" height="140"/></g>
<rect x="10" y="10" width="300" height="200" fill="none"/>
<g fill="#46534e" font-family="Helvetica" font-size="17" text-anchor="middle">
<text x="160" y="105">SALA / COZINHA</text><text x="410" y="90">DORMITÓRIO 1</text><text x="410" y="260">DORMITÓRIO 2</text>
<text x="95" y="285">VARANDA / A.S.</text><text x="200" y="300">BANHO</text></g>
<g stroke="#fff" stroke-width="7"><line x1="250" y1="210" x2="282" y2="210"/><line x1="310" y1="120" x2="310" y2="150"/><line x1="310" y1="175" x2="310" y2="205"/><line x1="60" y1="210" x2="140" y2="210"/></g>
<rect x="20" y="20" width="110" height="22" fill="url(#h)" stroke="#46534e"/><text x="75" y="58" font-size="17" fill="#46534e" font-family="Helvetica" text-anchor="middle">bancada</text>
<g font-family="Helvetica" font-size="15" font-weight="700"><g transform="translate(80,140)"><rect x="-33" y="-13" width="66" height="25" rx="3" fill="#fff" stroke="#b3261e" stroke-dasharray="4 2" stroke-width="2"/><text text-anchor="middle" y="6" fill="#b3261e">PS-01</text></g><g transform="translate(240,150)"><rect x="-33" y="-13" width="66" height="25" rx="3" fill="#fff" stroke="#b3261e" stroke-dasharray="4 2" stroke-width="2"/><text text-anchor="middle" y="6" fill="#b3261e">RS-01</text></g><g transform="translate(220,236)"><rect x="-33" y="-13" width="66" height="25" rx="3" fill="#b3261e"/><text text-anchor="middle" y="6" fill="#fff">HS-01</text></g><g transform="translate(220,330)"><rect x="-33" y="-13" width="66" height="25" rx="3" fill="#b3261e"/><text text-anchor="middle" y="6" fill="#fff">PT-02</text></g><g transform="translate(275,262)"><rect x="-33" y="-13" width="66" height="25" rx="3" fill="#fff" stroke="#b3261e" stroke-dasharray="4 2" stroke-width="2"/><text text-anchor="middle" y="6" fill="#b3261e">HS-03</text></g><g transform="translate(275,300)"><rect x="-33" y="-13" width="66" height="25" rx="3" fill="#fff" stroke="#b3261e" stroke-dasharray="4 2" stroke-width="2"/><text text-anchor="middle" y="6" fill="#b3261e">HS-04</text></g><g transform="translate(410,125)"><rect x="-33" y="-13" width="66" height="25" rx="3" fill="#fff" stroke="#b3261e" stroke-dasharray="4 2" stroke-width="2"/><text text-anchor="middle" y="6" fill="#b3261e">PS-05</text></g><g transform="translate(450,40)"><rect x="-33" y="-13" width="66" height="25" rx="3" fill="#b3261e"/><text text-anchor="middle" y="6" fill="#fff">PT-02</text></g><g transform="translate(450,210)"><rect x="-33" y="-13" width="66" height="25" rx="3" fill="#b3261e"/><text text-anchor="middle" y="6" fill="#fff">PT-02</text></g><g transform="translate(95,320)"><rect x="-33" y="-13" width="66" height="25" rx="3" fill="#fff" stroke="#b3261e" stroke-dasharray="4 2" stroke-width="2"/><text text-anchor="middle" y="6" fill="#b3261e">HS-04</text></g></g></svg>'''

pages = []
# 1 capa
pages.append(f'''<section class="pg capa"><div class="wm"></div>
<div class="tag">MODELO DE LAUDO · UNIDADE ANONIMIZADA</div>
<img class="lg" src="data:image/png;base64,{LOGO}">
<h1>Laudo de vistoria<br>de entrega de unidade</h1>
<p class="sub">Vistoria com captura 360° por robô quadrúpede, análise assistida por IA e validação do engenheiro responsável</p>
<div class="hero">{pic('i-000','Vista plana extraída do vídeo 360° · área de serviço', h=250, w=1200)}</div>
<div class="campos">
<div><b>EMPREENDIMENTO</b><span>Nome do empreendimento</span></div><div><b>CONSTRUTORA / CLIENTE</b><span>Razão social</span></div>
<div><b>TORRE / UNIDADE</b><span>Torre — Apto —</span></div><div><b>DATA DA VISTORIA (CAPTURA)</b><span>dd/mm/aaaa, hh:mm a hh:mm</span></div>
<div><b>PROTOCOLO DO PROJETO</b><span>dd/mm/aaaa (define NBR 15575 e 17170 aplicáveis)</span></div><div><b>DOCUMENTO DE CONCLUSÃO</b><span>Habite-se / auto de conclusão nº — de dd/mm/aaaa</span></div>
<div><b>RESPONSÁVEL TÉCNICO</b><span>Engenheiro(a) civil</span></div><div><b>CREA / ART Nº</b><span>— / —</span></div></div>
<div class="ft"><span>MENSURA Engenharia · Vistoria Robô</span><span>Documento VR-AAAAMMDD-NN · Rev. 01 · Sem validade sem assinatura e ART</span></div></section>''')

# 2 checklist + planta
rows = ''
for cat, its in CL:
    rows += f'<tr class="cat"><td colspan="3">{e(cat)}</td></tr>'
    for code, item, crit, vis in its:
        rows += f'<tr><td class="cd">{code}</td><td>{e(item)}</td><td>{"" if vis else "<i>presencial</i>"}</td></tr>'
half=[]; acc=[]
for cat, its in CL:
    blk=f'<tr class="cat"><td colspan="3">{e(cat)}</td></tr>'+''.join(f'<tr><td class="cd">{c}</td><td>{e(it)}</td><td>{"" if v else "<i>presencial</i>"}</td></tr>' for c,it,cr,v in its)
    acc.append((blk,len(its)+1))
tot=sum(n for _,n in acc); col1=[];n1=0
for blk,n in acc:
    if n1 < tot/2: col1.append(blk); n1+=n
col2=[b for b,_ in acc][len(col1):]
CLCOLS=f'<table class="cl">{"".join(col1)}</table><table class="cl">{"".join(col2)}</table>'
pages.append(f'''<section class="pg">{head(2)}<div class="wm"></div>
<h2>Checklist de entrega e marcação em planta</h2>
<p class="lead">Checklist MENSURA <b>CL-VE-01</b> ({NITEM} itens em {len(CL)} serviços), pré-preenchido pela leitura do vídeo 360°. Quando a construtora tiver formulário próprio, a leitura é feita direto nele.</p>
<div class="two"><div class="pl">{PLANTA}</div><div><div class="leg"><span class="sq f"></span>visível no vídeo <span class="sq d"></span>a confirmar em campo</div>
<div class="obs"><b>Por ambiente</b><br>{"<br>".join(f"{e(AMB[a][0])}: " + "; ".join(f"{c} {e(o.lower())}" for aa,c,o,*_ in AP if aa==a) for a in range(len(AMB)) if any(x[0]==a for x in AP))}</div></div></div>
<div class="cl2">{CLCOLS}</div>
<div class="sig4"><div>Data da revistoria</div><div>Problema resolvido</div><div>Responsável pela vistoria</div><div>Assinatura</div></div>
{foot(2,0)}</section>''')

# 3 sumário
trs = ''.join(f'<tr><td><b>{i+1}. {e(a[0])}</b></td><td>{bar(TAB[i])}</td>' + ''.join(f'<td class="n">{TAB[i][k]}</td>' for k in ('OK','AP','VP','NA')) + '</tr>' for i,a in enumerate(AMB))
def _ap(a,c): return [x for x in AP if x[0]==a and x[1]==c][0]
cards = ''.join(f'<div class="cd3">{pic(k,"",h=150,w=600)}<p><b>{c} · {e(_ap(a,c)[2])}</b><br>{e(AMB[a][0])} · {e(_ap(a,c)[4].lower())}</p></div>' for k,a,c in CARDS)
pages.append(f'''<section class="pg">{head(3)}<div class="wm"></div>
<h2>Sumário executivo</h2>
<p class="lead">Checklist CL-VE-01 ({NITEM} itens) aplicado a {len(AMB)} ambientes: <b>{CAB} verificações cabíveis</b>. O vídeo 360° respondeu <b>{TOT['OK']+TOT['AP']} ({(TOT['OK']+TOT['AP'])/CAB*100:.0f}%)</b> e <b>{TOT['VP']} ficam para verificação presencial</b>. Há <b>{len(AP)} apontamentos</b>: {VISIVEL} visíveis com clareza e {len(AP)-VISIVEL} a confirmar em campo ou contra o memorial. Leitura visual não substitui ensaio nem teste funcional.</p>
<p class="lead">Catálogo CL-VE-02: dos <b>{COB['total']} defeitos</b> catalogados, o robô cobre <b>{COB['robo_sozinho']}</b> sozinho, faz a triagem de <b>{COB['robo_triagem']}</b> para o técnico confirmar, e <b>{COB['so_humano']}</b> dependem só de técnico ou documento (previsão; a medir no piloto).</p>
<div class="kpi"><div class="ok"><b>{TOT['OK']}</b>Sem apontamento</div><div class="ap"><b>{TOT['AP']}</b>Apontados</div><div class="vp"><b>{TOT['VP']}</b>Verificação presencial</div><div class="na"><b>{TOT['NA']}</b>Não se aplicam</div></div>
<h3>Resultado por ambiente</h3>
<table class="rs"><tr><th>AMBIENTE</th><th>DISTRIBUIÇÃO ({NITEM} ITENS)</th><th>OK</th><th>AP</th><th>VP</th><th>NA</th></tr>{trs}</table>
<h3>Principais apontamentos (prioridade sugerida, a validar)</h3><div class="grid3">{cards}</div>
{foot(3,0)}</section>''')

# 4 relação + conteúdo
rel = ''.join(f'<tr><td class="cd">{c}</td><td>{e(AMB[a][0])}</td><td><b>{e(o)}</b><br><span class="dc">{df} · {e(BY_ID[df]["titulo"])}</span></td><td><span class="pr {pr}">{pr}</span></td><td>{e(d)}</td><td>{e(ev)}</td></tr>' for a,c,o,d,ev,df,pr,_ in AP)
pages.append(f'''<section class="pg">{head(4)}<div class="wm"></div>
<h2>Relação dos apontamentos</h2>
<table class="rl"><tr><th>ITEM</th><th>AMBIENTE</th><th>OCORRÊNCIA · DEFEITO CL-VE-02</th><th>PRIOR.</th><th>DESCRIÇÃO</th><th>EVIDÊNCIA</th></tr>{rel}</table>
<div class="prl">{"".join(f'<div><span class="pr {k}">{k}</span>{e(v)}</div>' for k,v in PRIORIDADE.items())}</div>
<h3>Conteúdo do laudo</h3><table class="toc"><tr><th>SEÇÃO</th><th>PÁGINA</th></tr>@@TOC@@</table>
{foot(4,0)}</section>''')
TOC_IDX=len(pages)-1

# redação gerada a partir do catálogo
def _g(df):
    d=BY_ID[df]; z=[NATUREZA_ROT[d['natureza']]]
    if d['falha_aparente_17170']: z.append('falha aparente: registrar no ato (NBR 17170, T3)')
    if d['garantia_17170']: z.append('garantia recomendada: '+d['garantia_17170'])
    return '<br><span class="dc">'+e(' · '.join(z))+'</span>'
red = ''.join(f'<tr><td class="cd">{c}</td><td class="cd">{df}</td><td><span class="pr {pr}">{pr}</span></td><td>{e(AMB[a][0])}</td><td class="rd">{e(redacao(x))}{_g(df)}</td></tr>' for x in AP for a,c,o,d,ev,df,pr,_ in [x])
pages.append(f'''<section class="pg">{head(0)}<div class="wm"></div>
<h2>Redação dos apontamentos</h2>
<p class="lead">Cada apontamento está ligado a um defeito do catálogo MENSURA <b>CL-VE-02</b>, que define o critério, a prioridade e a redação. Prioridade sugerida pela leitura, a validar pelo engenheiro responsável.</p>
<p class="lead">Texto montado a partir da frase-modelo de cada defeito do catálogo CL-VE-02, com as lacunas preenchidas pela leitura do vídeo (ambiente, item, quantidade). O engenheiro revisa, ajusta e assina; itens marcados <i>a confirmar</i> só entram no laudo final depois da conferência em campo ou contra o memorial.</p>
<table class="fx"><tr><th>ITEM</th><th>DEFEITO</th><th>PRIOR.</th><th>AMBIENTE</th><th>TEXTO PARA O LAUDO</th></tr>{red}</table>
{foot(0,0)}</section>''')

# 5.. ambientes (paginação por orçamento de altura)
AMB_PG = {}
for i,(nome, na) in enumerate(AMB):
    r = TAB[i]; rows=[]
    for cat, its in CL:
        sub=[(c,it,cr,v) for c,it,cr,v in its if c not in na]
        nas=[c for c,*_ in its if c in na]
        if not sub: continue
        rows.append((f'<tr class="cat"><td colspan="4">{e(cat)}{" · <span>não se aplica: "+", ".join(nas)+"</span>" if nas else ""}</td></tr>', 26))
        for c,it,cr,v in sub:
            s_=status(i,c,v); ap=[x for x in AP if x[0]==i and x[1]==c]
            ob = ap[0][3] if ap else ('Exige instrumento, toque ou acionamento.' if s_=='VP' else OBS.get(c,''))
            extra = f'<br><em>{e(ap[0][4].lower())}</em>' if ap else ''
            hgt = 26 + (17 if len(ob) > 48 or ap else 0)
            rows.append((f'<tr class="{s_}"><td class="cd">{c}</td><td><b>{e(it)}</b></td><td><span class="st {s_}">{LAB[s_]}</span>{extra}</td><td>{e(ob)}</td></tr>', hgt))
    chunks=[]; cur=[]; h=0; cap=690
    for html_,hh in rows:
        if h+hh>cap and cur: chunks.append(cur); cur=[]; h=0; cap=1000
        cur.append(html_); h+=hh
    chunks.append(cur)
    m=[x[1] for x in AP if x[0]==i]
    TH='<tr><th>CÓDIGO</th><th>ITEM</th><th>SITUAÇÃO</th><th>OBSERVAÇÃO</th></tr>'
    for j,ch in enumerate(chunks):
        if j==0:
            top=f'''<div class="sec"><div><small>SEÇÃO {i+1}</small><h2>{e(nome)}</h2></div><div class="kpi sm"><div class="ok"><b>{r['OK']}</b>Sem apont.</div><div class="ap"><b>{r['AP']}</b>Apontados</div><div class="vp"><b>{r['VP']}</b>Presencial</div><div class="na"><b>{r['NA']}</b>N/A</div></div></div>
<div class="two ph2"><div>{pic(FOTOS[i][0][0], f"Foto {i+1}A · "+FOTOS[i][0][1], h=200)}</div><div>{pic(DET[i][0][0], DET[i][0][1], h=200, w=800)}</div></div>
<h3>Ficha de verificação · CL-VE-01</h3>'''
        else:
            top=f'<small class="k">SEÇÃO {i+1} · CONTINUAÇÃO</small><h2>{e(nome)}</h2>'
        if j==0: AMB_PG[i]=len(pages)+1
        pages.append(f'''<section class="pg">{head(0)}<div class="wm"></div>{top}<table class="fx">{TH}{"".join(ch)}</table>{foot(0,0)}</section>''')
    rest=[(k,f"Foto {i+1}{chr(66+n)} · {c}") for n,(k,c) in enumerate(FOTOS[i][1:])]+[(k,c) for k,c in DET[i][1:]]
    for g in range(0,len(rest),6):
        grid=''.join(f'<div>{pic(k,c,h=215,w=900)}</div>' for k,c in rest[g:g+6])
        pages.append(f'''<section class="pg">{head(0)}<div class="wm"></div><small class="k">SEÇÃO {i+1} · REGISTRO FOTOGRÁFICO</small><h2>{e(nome)}</h2><div class="fg">{grid}</div>{foot(0,0)}</section>''')

# verificações + assinatura
pres = [(c,it,cr) for cat,c,it,cr,v in ITEMS if not v]
def _dtec(c): return ', '.join(d['id'] for d in CAT if c in d['itens_cl_ve_01'] and ('TEC' in d['captura'] or 'DOC' in d['captura']))
prow=''.join(f'<tr><td class="cd">{c}</td><td><b>{e(it)}</b></td><td>{e(cr)}</td><td class="dc">{_dtec(c)}</td><td class="box"></td><td class="box"></td></tr>' for c,it,cr in pres)
_doc=[d for d in CAT if d['captura'][0]=='DOC' or (not d['itens_cl_ve_01'] and d['captura'][0]=='TEC')]
prow+=''.join(f'<tr><td class="cd">{d["id"]}</td><td><b>{e(d["titulo"])}</b></td><td>{e(d["como_testar"][0])}</td><td class="dc">{"documental" if d["captura"][0]=="DOC" else "campo"}</td><td class="box"></td><td class="box"></td></tr>' for d in _doc)
pages.append(f'''<section class="pg">{head(0)}<div class="wm"></div>
<small class="k">SEÇÃO 6</small><h2>Verificações de campo e assinatura</h2>
<p class="lead">Itens que o vídeo não responde. O vistoriador confere em todos os ambientes onde se aplicam e registra o resultado.</p>
<table class="fx"><tr><th>CÓDIGO</th><th>ITEM</th><th>O QUE CONFERIR</th><th>CL-VE-02</th><th>OK</th><th>NÃO</th></tr>{prow}</table>
<p class="lead sm">Item sem condição de teste (sem água, energia, gás ou acesso) é registrado como <b>pendente por falta de condição</b>, nunca como aprovado.</p>
<h3>Validação</h3><p class="lead">Declaro que conferi os apontamentos desta minuta, executei as verificações presenciais acima e que o laudo reflete a condição da unidade na data da vistoria.</p>
<div class="ass"><div>Engenheiro responsável · CREA · ART</div><div>Representante da construtora</div><div>Proprietário / recebedor</div></div>
{foot(0,0)}</section>''')

# anexos
pages.append(f'''<section class="pg">{head(0)}<div class="wm"></div>
<small class="k">ANEXO A</small><h2>Metodologia e limites</h2><h3>Como a vistoria é feita</h3>
<ul class="mt"><li><b>Captura:</b> câmera 360° montada em robô quadrúpede, que percorre a unidade em um vídeo contínuo de poucos minutos por apartamento.</li>
<li><b>Processamento:</b> os quadros viram vistas planas de paredes, pisos e tetos; os ambientes são identificados pela imagem e marcados na planta.</li>
<li><b>Análise:</b> leitura assistida por IA, item a item, com o checklist CL-VE-01 ou o formulário da construtora. Cada item recebe: sem apontamento visual, apontado (código), verificação presencial ou não se aplica.</li>
<li><b>Catálogo de defeitos:</b> cada item do checklist liga-se aos defeitos do catálogo MENSURA CL-VE-02 (Anexo C), que fixa o critério de conformidade, onde olhar, a prioridade, quem capta (robô ou técnico) e a frase do laudo.</li>
<li><b>Validação:</b> o engenheiro responsável confirma cada apontamento, faz os testes e assina. Sem assinatura e ART, o documento é minuta.</li>
<li><b>Dados:</b> processamento em ambiente corporativo da MENSURA, sem uso das imagens para treinar modelos.</li></ul>
<h3>O que depende de pessoa em campo</h3>
<table class="fx"><tr><th>VERIFICAÇÃO</th><th>POR QUE O VÍDEO NÃO RESOLVE</th></tr>
<tr><td><b>Medidas</b></td><td>Prumo, nível, planicidade, caimento e altura de guarda-corpo exigem instrumento.</td></tr>
<tr><td><b>Percussão</b></td><td>Peça cerâmica oca só se identifica pelo som.</td></tr>
<tr><td><b>Teste funcional</b></td><td>Portas, janelas, metais, descarga, tomadas, quadro e vazamentos precisam ser acionados.</td></tr>
<tr><td><b>Defeitos finos</b></td><td>Fissura capilar e risco de 1 mm dependem da distância e da resolução da câmera; conferir de perto.</td></tr></table>
<h3>Ressalvas</h3><ul class="mt"><li>As normas citadas são referência de comparação; este documento não é ensaio de conformidade normativa. Enquadramento e aplicabilidade no Anexo A · continuação.</li>
<li>Itens de escopo (piso acabado, rodapé, assento de bacia, chuveiro) são confrontados com o memorial descritivo da unidade.</li>
<li>Áreas comuns, hall e elevador ficam fora, salvo contratação específica.</li></ul>
{foot(0,0)}</section>''')

pages.append(f"""<section class="pg">{head(0)}<div class="wm"></div><small class="k">ANEXO A · CONTINUAÇÃO</small><h2>Enquadramento normativo, garantias e evidência</h2>
<h3>Natureza da vistoria</h3>
<p class="lead">Vistoria de entrega e recebimento: <b>constatação</b> do estado da unidade com <b>análise comparativa de conformidade</b> frente ao projeto aprovado, ao memorial descritivo e às normas aplicáveis, nos termos da ABNT NBR 13752:2024. Não é inspeção predial de edificação em uso (NBR 16747) nem perícia de nexo causal.</p>
<h3>Aplicabilidade das normas a esta unidade</h3>
<table class="fx"><tr><th>NORMA</th><th>APLICA-SE QUANDO</th><th>NESTA UNIDADE</th></tr>
<tr><td><b>ABNT NBR 15575 (desempenho)</b></td><td>Projeto protocolado a partir de 19/07/2013.</td><td class="box" style="width:30%"></td></tr>
<tr><td><b>ABNT NBR 17170:2022 (garantias)</b></td><td>Projeto protocolado mais de 180 dias após a publicação da norma (dez/2022). Antes disso, prazos pelo termo de garantia da construtora.</td><td class="box"></td></tr>
<tr><td><b>Memorial descritivo e projeto</b></td><td>Sempre: é a referência do que foi vendido (Lei 4.591/1964, art. 32).</td><td class="box"></td></tr></table>
<h3>Falha aparente e garantia</h3>
<p class="lead">A ABNT NBR 17170:2022 (9.4, Tabela 3) relaciona falhas aparentes (lascas, riscos, manchas, diferenças de tonalidade, falhas de rejunte, fixação de louças e metais, espelhos elétricos, regulagem de porta corta-fogo) que devem ser identificadas <b>no ato da entrega</b>; sem registro, a falha pode ser atribuída ao uso. Neste laudo, cada apontamento indica se é falha aparente e o prazo de garantia tecnicamente recomendado (Tabela 2), contado do documento de conclusão. Prazos efetivos: os do termo de garantia da construtora e da legislação.</p>
<h3>Terminologia</h3>
<p class="lead">{' · '.join(f'<b>{e(v)}</b>' for v in NATUREZA_ROT.values())}. A prioridade P1 a P3 é critério MENSURA de risco (segurança e saúde, uso, estético), não tabela de norma.</p>
<h3>Cadeia de evidência</h3>
<ul class="mt"><li>Vídeo 360° original preservado sem edição, com data, hora e identificação da unidade; resumo criptográfico (SHA-256) do arquivo registrado neste laudo.</li>
<li>Cada apontamento indica o quadro do vídeo (minuto e segundo) e a posição na planta.</li>
<li>Medidas com instrumento registram o instrumento e a leitura; medidas do sensor do robô registram a incerteza (escala de centímetros).</li></ul>
<h3>Limitações</h3>
<ul class="mt"><li>Sem ensaios destrutivos nem abertura de forros, shafts ou paredes.</li><li>Itens sem água, energia, gás ou acesso ficam pendentes por falta de condição, nunca aprovados.</li><li>Vícios ocultos, que só se manifestam com o uso, estão fora do alcance desta vistoria.</li></ul>
{foot(0,0)}</section>""")
pages.append(f'''<section class="pg">{head(0)}<div class="wm"></div><small class="k">ANEXO B</small><h2>Recomendações para a captura</h2>
<table class="fx"><tr><th>AJUSTE</th><th>O QUE FAZER</th></tr>
<tr><td><b>Câmera em mastro</b></td><td>1,2 a 1,5 m de altura: recupera o piso perto do robô e melhora teto e esquadrias.</td></tr>
<tr><td><b>Exposição</b></td><td>HDR ou exposição travada por ambiente, para as janelas não estourarem.</td></tr>
<tr><td><b>Paradas nos pontos críticos</b></td><td>3 s junto a rodapé, esquadria, ralo e metais, ou segunda câmera plana de alta resolução.</td></tr>
<tr><td><b>Ambiente livre</b></td><td>Equipe fora do cômodo durante a passagem do robô.</td></tr>
<tr><td><b>Identificação</b></td><td>Placa ou QR na entrada de cada ambiente; um arquivo de vídeo por unidade.</td></tr></table>
{foot(0,0)}</section>''')

# Anexo C · catálogo CL-VE-02 (resumo)
_cap = lambda d: ' + <wbr>'.join(d['captura'])
_its = lambda d: ', '.join('<span class="nw">'+x+'</span>' for x in d['itens_cl_ve_01']) or '—'
crow=[]
for sid, snome in SISTEMAS:
    crow.append((f'<tr class="cat"><td colspan="5">{sid} · {e(snome.upper())}</td></tr>', 26))
    for d in [x for x in CAT if x['sistema']==sid]:
        t = d['titulo']; nm = ' · '.join(d['normas'])
        hh = 26 + (17 if len(t) > 46 or len(nm) > 30 else 0)
        crow.append((f'<tr><td class="cd">{d["id"]}</td><td><b>{e(t)}</b></td><td class="dc">{_its(d)}</td><td class="cp">{_cap(d)}</td><td class="dc">{e(nm)}</td></tr>', hh))
leg = ''.join(f'<div><b>{k}</b> {e(v)}</div>' for k,v in CAPTURA.items())
CTH = '<tr><th>CÓD.</th><th>DEFEITO</th><th>CL-VE-01</th><th>CAPTURA</th><th>REFERÊNCIA</th></tr>'
chunks=[]; cur=[]; h=0; cap=820
for r_,hh in crow:
    if h+hh>cap and cur: chunks.append(cur); cur=[]; h=0; cap=960
    cur.append(r_); h+=hh
chunks.append(cur)
for j,ch in enumerate(chunks):
    if j==0:
        top=f'''<small class="k">ANEXO C</small><h2>Catálogo de defeitos CL-VE-02 (resumo)</h2>
<p class="lead">{COB['total']} defeitos em {len(SISTEMAS)} sistemas. Cada defeito tem ficha completa (critério conforme e não conforme, onde olhar, gatilhos P1 a P3, como testar, instrumento, frase do laudo e erro comum). A captura indica quem identifica o defeito, na ordem de preferência. {e(REVC)}</p>
<div class="capl">{leg}</div>'''
    else:
        top='<small class="k">ANEXO C · CONTINUAÇÃO</small><h2>Catálogo de defeitos CL-VE-02</h2>'
    pages.append(f'''<section class="pg">{head(0)}<div class="wm"></div>{top}<table class="fx cat2"><colgroup><col style="width:9%"><col style="width:37%"><col style="width:15%"><col style="width:16%"><col style="width:23%"></colgroup>{CTH}{"".join(ch)}</table>{foot(0,0)}</section>''')

TOTAL = len(pages)
import re as _re
VER_PG = next(n for n,p in enumerate(pages,1) if 'Verificações de campo' in p)
ANA_PG = next(n for n,p in enumerate(pages,1) if 'ANEXO A' in p)
ANB_PG = next(n for n,p in enumerate(pages,1) if 'ANEXO B' in p)
ANC_PG = next(n for n,p in enumerate(pages,1) if '<small class="k">ANEXO C</small>' in p)
RED_PG = next(n for n,p in enumerate(pages,1) if 'Redação dos apontamentos' in p)
toc = f'<tr><td>Redação dos apontamentos (gerada pelo catálogo)</td><td class="n">{RED_PG}</td></tr>' + ''.join(f'<tr><td>{i+1}. {e(a[0])}</td><td class="n">{AMB_PG[i]}</td></tr>' for i,a in enumerate(AMB))
toc += f'<tr><td>6. Verificações de campo e assinatura</td><td class="n">{VER_PG}</td></tr><tr><td>Anexo A · Metodologia e limites</td><td class="n">{ANA_PG}</td></tr><tr><td>Anexo B · Recomendações para a captura</td><td class="n">{ANB_PG}</td></tr><tr><td>Anexo C · Catálogo de defeitos CL-VE-02</td><td class="n">{ANC_PG}</td></tr>'
pages[TOC_IDX] = pages[TOC_IDX].replace('@@TOC@@', toc)
out = [_re.sub(r'Página \d+ de 0', f'Página {n} de {TOTAL}', p) for n, p in enumerate(pages, 1)]
CSS = '''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;color:#1f2a26;font-size:12px}
.pg{width:210mm;height:297mm;padding:16mm 15mm 14mm;position:relative;overflow:hidden;page-break-after:always;background:#fff}
.wm{position:absolute;top:38%;left:-5%;width:110%;height:300px;transform:rotate(-30deg);background:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20width%3D%27900%27%20height%3D%27300%27%3E%3Ctext%20x%3D%27450%27%20y%3D%27200%27%20font-family%3D%27Helvetica%27%20font-size%3D%27150%27%20font-weight%3D%27800%27%20letter-spacing%3D%2724%27%20fill%3D%27rgba%2820%2C90%2C70%2C0.05%29%27%20text-anchor%3D%27middle%27%3EMODELO%3C/text%3E%3C/svg%3E") center/contain no-repeat;pointer-events:none}
.hd{position:absolute;top:7mm;left:15mm;right:15mm;display:flex;justify-content:space-between;align-items:center;color:#4f5c57;font-size:12px;border-bottom:1px solid #e3e8e6;padding-bottom:4px}.hd img{height:14px}
.ft{position:absolute;bottom:7mm;left:15mm;right:15mm;display:flex;justify-content:space-between;color:#4f5c57;font-size:12px}
h1{font-size:40px;line-height:1.05;margin:26px 0 10px;color:#123c31}h2{font-size:22px;margin:6px 0 8px;color:#123c31}h3{font-size:12px;letter-spacing:2.5px;text-transform:uppercase;color:#145a46;margin:16px 0 7px}
.lead{font-size:12px;line-height:1.5;color:#3c4a45;margin:0 0 8px}.k{display:block;letter-spacing:2px;color:#145a46;font-weight:700;font-size:12px}
.capa .tag{display:inline-block;background:#145a46;color:#fff;padding:0 14px;line-height:44px;min-height:44px;font-weight:700;letter-spacing:2px;font-size:12px}.capa .lg{display:block;height:62px;margin-top:22px}
.capa .sub{font-size:13px;color:#3c4a45;max-width:150mm}.hero{margin:12px 0}
.campos{display:grid;grid-template-columns:1fr 1fr;gap:0 18px;margin-top:8px}.campos div{border-bottom:1px solid #cfd8d4;padding:9px 0}.campos b{display:block;font-size:12px;letter-spacing:2px;color:#145a46}.campos span{color:#56635e;font-size:12px}
.ph{margin:0;background:linear-gradient(135deg,#e9eeec,#d5ddda);border-radius:4px;position:relative;display:flex;align-items:center;justify-content:center}.phin{text-align:center;color:#46534e;font-size:12px;font-weight:700}.phin small{font-weight:400}
.mk{position:absolute;left:30%;top:28%;background:#b3261e;color:#fff;font-weight:700;padding:3px 7px;border-radius:3px;font-size:12px}
figcaption{font-size:12px;color:#46534e;margin:3px 0 0}
.two{display:grid;grid-template-columns:1.25fr 1fr;gap:12px}.ph2{grid-template-columns:1fr 1fr}
.planta{width:100%;border:1px solid #e3e8e6}.leg{font-size:12px;color:#46534e;margin:4px 0}.sq{display:inline-block;width:10px;height:10px;vertical-align:middle;margin:0 3px 0 8px}.sq.f{background:#b3261e}.sq.d{border:2px dashed #b3261e}
.obs{font-size:12px;line-height:1.5;background:#f4f7f6;padding:8px;border-left:3px solid #145a46}
table{width:100%;border-collapse:collapse}th{font-size:12px;letter-spacing:1.5px;color:#4f5c57;text-align:left;padding:5px 4px;border-bottom:1px solid #cfd8d4}td{padding:4px;border-bottom:1px solid #edf1ef;vertical-align:top}
.cl td{padding:2px 4px;font-size:12px}.cl .cat td,.fx .cat td{background:#eef3f1;font-weight:700;font-size:12px;letter-spacing:1px;color:#145a46}.fx .cat span{font-weight:400;color:#4f5c57}
.cd{font-weight:700;white-space:nowrap}.n{text-align:right}
.sig4{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:10px}.sig4 div{border-top:1px solid #1f2a26;padding-top:3px;font-size:12px;color:#46534e;height:28px}
.kpi{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:12px 0}.kpi div{border-top:4px solid;padding-top:5px;color:#46534e;font-size:12px}.kpi b{display:block;font-size:30px;color:#1f2a26}
.kpi .ok{border-color:#2e7d4f}.kpi .ap{border-color:#b3261e}.kpi .vp{border-color:#7d8b97}.kpi .na{border-color:#d4dbe0}
.kpi.sm{margin:0;gap:8px;width:110mm}.kpi.sm b{font-size:20px}.kpi.sm div{font-size:12px}
.sec{display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:8px}.sec small{letter-spacing:2px;color:#145a46;font-weight:700;font-size:12px}
.bar{display:flex;height:11px;background:#eef1f0}.bar i{display:block}.bar .OK{background:#2e7d4f}.bar .AP{background:#b3261e}.bar .VP{background:#9aa6ae}.bar .NA{background:transparent}
.rs td{font-size:12px}.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}.cd3 p{font-size:12px;margin:4px 0 0}.cd3 figcaption{display:none}
.rl td{font-size:12px}.toc td{font-size:12px}
.fx td{font-size:12px;padding:3px 4px}.st{display:inline-block;padding:1.5px 6px;border-radius:3px;font-size:12px;white-space:nowrap}.st.OK{background:#e3f1e8;color:#1f6b41}.st.AP{background:#b3261e;color:#fff}.st.VP{background:#eceff1;color:#4b5963}
tr.AP td{background:#fdf1f0}.fx em{color:#b3261e;font-size:12px}.box{width:30px;border:1px solid #cfd8d4}
.ass{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:40px}.ass div{border-top:1px solid #1f2a26;padding-top:4px;font-size:12px;color:#46534e}
.cl2{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:8px}.cl2 table{align-self:start}
.fg{display:grid;grid-template-columns:1fr 1fr;gap:10px 12px;margin-top:8px}.fg figcaption{font-size:12px}
.mt{margin:0;padding-left:16px;line-height:1.55;font-size:12px}
.dc{color:#4f5c57;font-size:12px}.cp{font-weight:700;color:#145a46;white-space:nowrap;font-size:12px}.rd{line-height:1.45}
.pr{display:inline-block;padding:1px 6px;border-radius:3px;font-weight:700;font-size:12px;color:#fff}.pr.P1{background:#b3261e}.pr.P2{background:#c77700}.pr.P3{background:#7d8b97}
.prl{display:grid;gap:4px;margin-top:8px;font-size:12px;color:#3c4a45}.prl .pr{margin-right:6px}
.capl{display:grid;grid-template-columns:1fr 1fr;gap:3px 14px;font-size:12px;color:#3c4a45;margin:4px 0 8px}.capl b{color:#145a46;margin-right:4px}
.lead.sm{margin-top:8px}.nw{white-space:nowrap}.cat2{table-layout:fixed}.cat2 td.cp{white-space:normal!important;word-break:normal}'''
doc = f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>MENSURA — Modelo de Laudo de Vistoria de Entrega</title><style>{CSS}</style></head><body>{"".join(out)}</body></html>'
(W/'out').mkdir(exist_ok=True)
(W/'out/laudo-modelo.html').write_text(doc)
print('pages', TOTAL, 'itens', NITEM, TOT, 'cabiveis', CAB)
