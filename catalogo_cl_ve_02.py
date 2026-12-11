#!/usr/bin/env python3
"""Catálogo MENSURA CL-VE-02 — defeitos de vistoria de entrega (Rev. 01, minuta técnica).

Texto próprio da MENSURA a partir das normas citadas. A estrutura da ficha foi inspirada
em material de mercado, mas nenhum conteúdo de terceiros foi copiado.
Cada defeito liga-se a um item do checklist CL-VE-01 e diz QUEM o capta:
  R360 = robô, câmera 360° (leitura visual assistida por IA)
  RSEN = robô, sensor embarcado (LiDAR em escala de centímetro; térmica, se instalada)
  TEC  = técnico em campo (contato, instrumento de precisão, teste funcional)
  DOC  = conferência documental (memorial, manual, ensaios, termos)
A ordem da lista de captura é a ordem de preferência: a primeira é a captura principal.
Enquadramento (Rev. 01): vistoria de entrega = vistoria de constatação + análise comparativa
de conformidade (ABNT NBR 13752:2024) frente a projeto, memorial e normas. Falhas aparentes
devem ser registradas no ato da entrega (ABNT NBR 17170:2022, 9.4 e Tabela 3); prazos de
garantia por sistema conforme NBR 17170 Tabela 2 (prazo tecnicamente recomendado).
Prioridade: critério MENSURA (P1 > P2 > P3) por risco à segurança/saúde, ao uso e estético;
não é tabela de norma. Valores numéricos marcados no campo `criterio` devem ser conferidos
na edição vigente da norma pelo responsável técnico antes do uso em laudo.
"""
import json
from pathlib import Path

REV = 'Rev. 01 · minuta técnica, sujeita à validação do responsável técnico'
CAPTURA = {
    'R360': 'Robô · câmera 360°',
    'RSEN': 'Robô · sensor embarcado',
    'TEC': 'Técnico em campo',
    'DOC': 'Conferência documental',
}
PRIORIDADE = {
    'P1': 'Risco à segurança, à saúde ou de dano progressivo: corrigir antes da entrega das chaves.',
    'P2': 'Compromete uso, desempenho ou estanqueidade: corrigir antes da entrega ou no prazo registrado em ata.',
    'P3': 'Estético ou ajuste fino: corrigir no prazo registrado em ata.',
}
SISTEMAS = [
    ('S1', 'Pisos, rodapés e soleiras'),
    ('S2', 'Paredes, teto e pintura'),
    ('S3', 'Esquadrias, portas, vidros e guarda-corpo'),
    ('S4', 'Hidrossanitário, gás, louças e bancadas'),
    ('S5', 'Elétrica e sistemas prediais'),
    ('S6', 'Áreas molhadas e impermeabilização'),
    ('S7', 'Memorial, medidas, área comum e entrega'),
]

CAT = []
def D(id, sis, itens, titulo, captura, onde, conforme, nao_conforme, p1, p2, p3, testar, instrumento, frase, erro, normas):
    CAT.append(dict(id=id, sistema=sis, itens_cl_ve_01=itens, titulo=titulo, captura=captura,
                    onde_olhar=onde, conforme=conforme, nao_conforme=nao_conforme,
                    gatilhos={'P1': p1, 'P2': p2, 'P3': p3}, como_testar=testar,
                    instrumento=instrumento, frase_laudo=frase, erro_comum=erro, normas=normas))

# ---------------- S1 · Pisos, rodapés e soleiras ----------------
D('D01','S1',['PS-01'],'Peça cerâmica com som cavo',['TEC'],
  ['Junto a ralos e soleiras','Cantos e encontro com rodapé','Meio de ambientes amplos'],
  'Som uniforme e maciço em todas as peças.','Peça com som oco, indicando falha de aderência da argamassa.',
  'Peça oca solta, trincada ou com ressalto em área de circulação.','Várias peças ocas no mesmo ambiente.','Peça oca isolada, fora de circulação.',
  ['Percutir peça a peça com objeto rígido não metálico','Marcar as peças ocas e lançar no croqui'],
  'Martelo de borracha ou bastão de madeira; fita crepe',
  'Identificado som cavo em [n] peça(s) do piso de [ambiente], conforme croqui. Recomenda-se remoção e reassentamento das peças afetadas.',
  'Percutir só o centro do ambiente e pular cantos, soleiras e entorno de ralos.',
  ['ABNT NBR 13753'])
D('D02','S1',['PS-01'],'Peça trincada, lascada ou quebrada',['R360','TEC'],
  ['Soleiras de porta','Quinas e recortes junto a ralos e tubos','Trajeto de entrada de materiais'],
  'Peças íntegras, sem trinca ou lasca.','Trinca, lascamento de borda ou peça quebrada.',
  'Peça quebrada com aresta cortante ou solta.','Trinca atravessando a peça.','Lasca pequena em borda ou recorte.',
  ['Varredura visual com luz rasante','Confirmar de perto as trincas apontadas no vídeo'],
  'Lanterna',
  'Constatada(s) [n] peça(s) [trincada(s)/lascada(s)] no piso de [ambiente], conforme croqui. Recomenda-se substituição das peças.',
  'Confundir sujeira na junta com trinca na peça.',
  ['ABNT NBR 13753'])
D('D03','S1',['PS-02'],'Ressalto entre peças ou desnível do piso',['TEC','R360'],
  ['Encontro entre peças grandes','Transição entre ambientes','Entorno de ralos'],
  'Superfície contínua, sem degraus perceptíveis entre peças.','Borda de peça acima da vizinha ou desnível perceptível.',
  'Ressalto que causa tropeço em circulação.','Ressaltos repetidos no ambiente.','Ressalto pontual fora de circulação.',
  ['Passar régua e calibrador de folga nas juntas','Usar luz rasante para localizar e régua para confirmar'],
  'Régua de alumínio, calibrador de folga, lanterna',
  'Constatado ressalto entre peças no piso de [ambiente], em [n] pontos marcados no croqui. Recomenda-se correção do assentamento.',
  'Confiar só no vídeo: o ressalto de milímetros não aparece na câmera nem no LiDAR do robô.',
  ['ABNT NBR 13753','ABNT NBR 15575-3'])
D('D04','S1',['PS-03'],'Rejunte com falha, fissura ou cor desigual',['R360'],
  ['Juntas junto a ralos','Encontro piso-parede','Juntas de movimentação'],
  'Rejunte contínuo, sem vazios, com cor uniforme.','Rejunte faltando, fissurado, esfarelando ou com manchas de cor.',
  None,'Falha de rejunte em área molhada.','Variação de cor ou falha pontual em área seca.',
  ['Varredura visual das juntas','Raspar levemente com a unha os pontos suspeitos'],
  'Lanterna',
  'Constatadas falhas de rejunte no piso de [ambiente], em [local]. Recomenda-se refazer o rejuntamento no trecho.',
  'Ignorar as juntas de movimentação e os encontros com a parede.',
  ['ABNT NBR 13753'])
D('D05','S1',['PS-04'],'Diferença de tonalidade entre peças',['R360'],
  ['Visão geral do ambiente com luz natural','Peças de recorte e reposição','Transição entre lotes'],
  'Tonalidade uniforme no ambiente.','Peça ou faixa de peças com tom visivelmente diferente.',
  None,None,'Diferença de tom perceptível a olho nu.',
  ['Observar o piso de pé, com luz natural, de mais de um ângulo'],
  '—',
  'Constatada diferença de tonalidade em [n] peça(s) do piso de [ambiente]. Recomenda-se substituição por peças do mesmo lote.',
  'Avaliar com luz de obra ou lanterna, que distorce o tom.',
  ['Especificação do fabricante e memorial descritivo'])
D('D06','S1',['PS-02'],'Caimento insuficiente ou invertido',['TEC'],
  ['Box e área de banho','Área de serviço','Varanda e terraço'],
  'Água escoa para o ralo sem formar poça.','Água empoça ou corre para o lado contrário ao ralo.',
  'Água escoa para o ambiente seco ou para a porta.','Formação de poça persistente.','Poça rasa que seca em pouco tempo.',
  ['Lançar água em volume controlado','Observar o escoamento por alguns minutos','Medir o caimento com nível nos pontos de poça'],
  'Balde, nível de bolha',
  'Constatado acúmulo de água no piso de [ambiente], em [local], sem escoamento para o ralo. Recomenda-se correção do caimento.',
  'Testar só o box e esquecer varanda e área de serviço.',
  ['ABNT NBR 15575-3','Projeto executivo'])
D('D07','S1',['PS-01'],'Piso laminado ou vinílico com junta aberta ou estufamento',['R360','TEC'],
  ['Encontro com portas e soleiras','Perto de janelas e áreas úmidas','Rodapés'],
  'Réguas alinhadas, sem frestas nem ondulação.','Fresta entre réguas, borda levantada, estufamento ou rangido.',
  None,'Estufamento ou régua solta.','Fresta pontual ou rangido isolado.',
  ['Varredura visual com luz rasante','Caminhar sobre o piso e ouvir rangidos'],
  'Lanterna',
  'Constatado(a) [fresta/estufamento] no piso de [ambiente], em [local]. Recomenda-se revisão da instalação.',
  'Não caminhar sobre o piso: o rangido só aparece pisando.',
  ['ABNT NBR 14833-2','Manual do fabricante'])
D('D08','S1',['PS-05'],'Resíduo de obra no piso',['R360'],
  ['Cantos e encontro com rodapé','Entorno de batentes','Área de serviço'],
  'Piso limpo, sem argamassa, tinta ou pó.','Resíduo de argamassa, tinta, gesso ou pó de obra.',
  None,None,'Qualquer resíduo de obra.',
  ['Varredura visual','Testar se sai com pano úmido antes de apontar como mancha'],
  'Pano úmido',
  'Constatado resíduo de [tipo] no piso de [ambiente]. Recomenda-se limpeza final.',
  'Apontar como mancha permanente o que é só sujeira.',
  ['Memorial descritivo'])
D('D09','S1',['RS-01','RS-02'],'Rodapé solto, desalinhado ou com emenda aparente',['R360','TEC'],
  ['Cantos internos e externos','Encontro com batentes','Trechos longos de parede'],
  'Rodapé contínuo, fixo e alinhado.','Peça solta, emenda aparente, desalinhamento ou falha de acabamento.',
  None,'Rodapé solto.','Emenda aparente ou pequeno desalinhamento.',
  ['Varredura visual','Pressionar levemente para checar fixação'],
  '—',
  'Constatado rodapé [solto/desalinhado] em [ambiente], [local]. Recomenda-se refixação ou substituição.',
  'Olhar só os trechos visíveis e esquecer atrás das portas.',
  ['Memorial descritivo'])
D('D10','S1',['RS-03'],'Soleira ou baguete ausente, solta ou desnivelada',['R360','TEC'],
  ['Portas de banheiro e varanda','Box','Transição entre pisos diferentes'],
  'Soleira presente, firme, sem quina viva solta.','Soleira faltando, solta, trincada ou com degrau indevido.',
  'Soleira solta ou com degrau que causa tropeço.','Soleira trincada ou mal assentada.','Acabamento de borda irregular.',
  ['Varredura visual','Pressionar e percutir a peça'],
  '—',
  'Constatada soleira [ausente/solta/trincada] em [local]. Recomenda-se [instalação/reassentamento/substituição].',
  'Não conferir o desnível exigido entre área molhada e área seca.',
  ['Memorial descritivo','Projeto executivo'])

# ---------------- S2 · Paredes, teto e pintura ----------------
D('D11','S2',['PV-01'],'Fissura em parede',['R360','TEC'],
  ['Cantos de portas e janelas','Encontro entre parede e estrutura (viga e pilar)','Paredes longas sem junta'],
  'Parede sem fissuras visíveis.','Fissura ou trinca no revestimento ou na alvenaria.',
  'Trinca com abertura progressiva, desnível entre bordas ou associada a umidade.','Fissuras múltiplas ou em área molhada.','Fissura capilar isolada em área seca.',
  ['Varredura visual com luz rasante','Medir a abertura das fissuras apontadas','Registrar posição e extensão'],
  'Fissurômetro, lanterna, trena',
  'Constatada fissura de [extensão] e abertura de [mm] em [ambiente], [local]. Recomenda-se tratamento e monitoramento.',
  'Confiar no vídeo para fissura capilar: abaixo da resolução da câmera ela some.',
  ['ABNT NBR 15575-4','ABNT NBR 13749'])
D('D12','S2',['PV-01'],'Dano mecânico na parede',['R360'],
  ['Quinas vivas','Atrás de portas','Trajeto de entrada de materiais'],
  'Superfície íntegra.','Amassado, furo, quina quebrada ou arranhão profundo.',
  None,'Furo ou quina quebrada.','Arranhão ou amassado pequeno.',
  ['Varredura visual'],
  'Lanterna',
  'Constatado(a) [furo/quina quebrada/amassado] em [ambiente], [local]. Recomenda-se reparo e repintura.',
  'Esquecer as quinas atrás das portas abertas.',
  ['Memorial descritivo'])
D('D13','S2',['PV-02'],'Pintura com mancha, escorrimento ou falha de cobertura',['R360'],
  ['Paredes com luz rasante da janela','Recortes junto a tomadas e batentes','Teto próximo às luminárias'],
  'Pintura uniforme, sem marcas.','Mancha, escorrimento, retoque aparente, transparência ou respingo.',
  None,'Falha de cobertura em área extensa.','Retoque aparente ou mancha localizada.',
  ['Observar com luz rasante e de mais de um ângulo'],
  'Lanterna',
  'Constatada falha de pintura ([tipo]) em [ambiente], [local]. Recomenda-se repintura do pano inteiro.',
  'Pedir retoque pontual, que deixa a parede manchada: o correto é o pano inteiro.',
  ['ABNT NBR 13245'])
D('D14','S2',['PV-02','TT-01'],'Umidade, bolor ou eflorescência',['R360','RSEN','TEC'],
  ['Rodapé de paredes de área molhada','Teto sob área molhada do andar de cima','Fachada e entorno de janelas'],
  'Paredes e teto secos, sem manchas.','Mancha de umidade, bolor, bolha na pintura ou depósito branco (eflorescência).',
  'Umidade ativa com origem desconhecida ou junto a instalação elétrica.','Mancha de umidade seca ou recorrente.','Eflorescência superficial isolada.',
  ['Varredura visual','Confirmar com medidor de umidade ou câmera térmica','Investigar a origem (hidráulica, impermeabilização ou fachada)'],
  'Medidor de umidade, câmera térmica',
  'Constatada mancha de umidade em [ambiente], [local], com origem provável em [hidráulica/impermeabilização/fachada]. Recomenda-se investigação e correção da causa antes do reparo.',
  'Repintar a mancha sem corrigir a origem da água.',
  ['ABNT NBR 15575-4','ABNT NBR 9575'])
D('D15','S2',['PV-04'],'Parede fora de prumo ou de esquadro',['TEC'],
  ['Cantos de ambientes','Vãos de portas e janelas','Paredes que recebem armário planejado'],
  'Parede dentro da tolerância de prumo e esquadro.','Desvio de prumo ou esquadro acima da tolerância.',
  None,'Desvio que impede a instalação de armários ou bancadas.','Desvio pequeno, só perceptível com instrumento.',
  ['Medir prumo em mais de um ponto da parede','Medir esquadro nos cantos','Comparar com a tolerância da norma'],
  'Prumo ou nível a laser, esquadro, trena',
  'Constatado desvio de [prumo/esquadro] de [mm] na parede [local] de [ambiente]. Recomenda-se avaliação de correção.',
  'Medir com o LiDAR do robô: a precisão de centímetros não serve para tolerância em milímetros.',
  ['ABNT NBR 13749'])
D('D16','S2',['PV-04'],'Parede com ondulação (falta de planeza)',['TEC','R360'],
  ['Paredes iluminadas por luz rasante','Paredes que recebem revestimento','Encontro com teto'],
  'Superfície plana, sem ondulações perceptíveis.','Ondulação ou barriga acima da tolerância.',
  None,'Ondulação evidente que compromete acabamento.','Ondulação pequena, perceptível só com luz rasante.',
  ['Localizar com luz rasante','Confirmar com régua de 2 m e calibrador'],
  'Régua de 2 m, calibrador, lanterna',
  'Constatada falta de planeza na parede [local] de [ambiente], com desvio de [mm] sob régua de 2 m. Recomenda-se correção.',
  'Julgar planeza só pela foto.',
  ['ABNT NBR 13749'])
D('D17','S2',['TT-01'],'Fissura ou mancha no teto',['R360','RSEN'],
  ['Encontro entre teto e parede','Centro de lajes e forros amplos','Entorno de alçapões e luminárias'],
  'Teto sem fissuras nem manchas.','Fissura, junta de forro aparente ou mancha.',
  'Fissura com sinal de umidade ativa ou destacamento de forro.','Fissuras múltiplas ou mancha de umidade.','Fissura capilar ou junta aparente isolada.',
  ['Varredura visual do teto, ambiente por ambiente','Confirmar umidade com medidor ou câmera térmica'],
  'Lanterna, medidor de umidade',
  'Constatada [fissura/mancha] no teto de [ambiente], [local]. Recomenda-se [tratamento/investigação da origem].',
  'Esquecer de olhar para cima: o teto é o item mais pulado na vistoria.',
  ['ABNT NBR 15575-2','ABNT NBR 15575-5'])
D('D18','S2',['TT-02'],'Arremate de teto, sanca ou alçapão com falha',['R360'],
  ['Alçapões de inspeção','Sancas e tabicas','Encontro com esquadrias'],
  'Arremates contínuos e alçapão ajustado.','Alçapão desalinhado, sanca com fissura ou tabica faltando.',
  None,'Alçapão solto ou que não fecha.','Arremate irregular.',
  ['Varredura visual','Abrir e fechar o alçapão'],
  '—',
  'Constatada falha de arremate em [local] de [ambiente]. Recomenda-se ajuste.',
  'Não abrir o alçapão para conferir o fechamento.',
  ['Memorial descritivo'])
D('D19','S2',['PV-03'],'Revestimento de parede oco, trincado ou com recorte malfeito',['R360','TEC'],
  ['Recortes de tomadas e registros','Encontro com bancada e box','Peças próximas ao piso'],
  'Peças íntegras, aderidas e com recortes precisos.','Peça oca, trincada ou recorte com lasca ou folga.',
  'Peça oca com risco de queda.','Peça trincada ou várias ocas.','Recorte irregular.',
  ['Varredura visual','Percutir as peças com objeto rígido não metálico'],
  'Martelo de borracha',
  'Constatado(a) [peça oca/trinca/recorte irregular] no revestimento de [ambiente], [local]. Recomenda-se substituição.',
  'Percutir só a altura dos olhos e pular as peças de baixo.',
  ['ABNT NBR 13754'])

# ---------------- S3 · Esquadrias, portas, vidros e guarda-corpo ----------------
D('D20','S3',['EV-01'],'Perfil de esquadria riscado, amassado ou sujo',['R360'],
  ['Trilhos e perfis inferiores','Cantos de folhas','Lado externo do caixilho'],
  'Perfis íntegros e limpos.','Risco, amassado, mancha de argamassa ou de tinta.',
  None,'Perfil amassado que afeta o funcionamento.','Risco ou sujeira.',
  ['Varredura visual dos dois lados da esquadria'],
  'Lanterna',
  'Constatado(a) [risco/amassado/sujeira] no perfil da esquadria de [ambiente]. Recomenda-se [limpeza/substituição].',
  'Conferir só o lado interno.',
  ['ABNT NBR 10821-2'])
D('D21','S3',['EV-02'],'Vidro trincado, riscado ou com etiqueta',['R360'],
  ['Cantos do vidro','Folhas de correr','Box de banheiro'],
  'Vidro íntegro, sem riscos nem resíduos.','Trinca, risco, lasca de borda ou etiqueta e cola remanescentes.',
  'Vidro trincado.','Risco que afeta a visibilidade.','Etiqueta ou resíduo de cola.',
  ['Varredura visual contra a luz, dos dois lados'],
  'Lanterna',
  'Constatado(a) [trinca/risco] no vidro de [esquadria/box] de [ambiente]. Recomenda-se substituição.',
  'Olhar o vidro só de frente: o risco aparece contra a luz.',
  ['ABNT NBR 7199'])
D('D22','S3',['EV-03'],'Infiltração pela esquadria',['TEC','RSEN'],
  ['Cantos inferiores do caixilho','Encontro do contramarco com a parede','Trilho e dreno'],
  'Sem passagem de água para o interior.','Entrada de água pelo caixilho, pelo contramarco ou pelo trilho.',
  'Água atinge piso de madeira, laminado ou instalação elétrica.','Infiltração com chuva ou no teste.','Dreno obstruído, sem infiltração.',
  ['Conferir se os drenos estão desobstruídos','Jogar água com mangueira em vazão moderada','Observar o lado interno'],
  'Mangueira, lanterna',
  'Constatada infiltração na esquadria de [ambiente], em [local], durante teste com água. Recomenda-se revisão da vedação e dos drenos.',
  'Testar com jato forte direto na borracha, o que reprova esquadria boa.',
  ['ABNT NBR 10821-2'])
D('D23','S3',['EV-03'],'Janela ou porta de correr com funcionamento ruim',['TEC'],
  ['Trilhos','Fechos e travas','Roldanas'],
  'Abre e fecha suave, trava sem esforço.','Folha emperra, raspa, sai do trilho ou não trava.',
  'Folha sai do trilho ou não trava em pavimento alto.','Folha emperra ou trava com esforço.','Ruído ou pequeno atrito.',
  ['Abrir e fechar cada folha até o fim','Acionar todas as travas e fechos'],
  '—',
  'Constatado funcionamento inadequado na [janela/porta de correr] de [ambiente]: [descrição]. Recomenda-se regulagem.',
  'Testar só uma folha quando a esquadria tem duas.',
  ['ABNT NBR 10821-2'])
D('D24','S3',['EV-04'],'Peitoril trincado, sem caimento ou sem pingadeira',['R360','TEC'],
  ['Face superior do peitoril','Encontro com o caixilho','Borda externa (pingadeira)'],
  'Peitoril íntegro, com caimento para fora e pingadeira.','Trinca, caimento para dentro ou ausência de pingadeira.',
  None,'Caimento para dentro ou peitoril sem pingadeira.','Trinca superficial.',
  ['Varredura visual','Lançar pouca água e ver para onde escorre'],
  'Copo de água',
  'Constatado(a) [trinca/caimento invertido/ausência de pingadeira] no peitoril de [ambiente]. Recomenda-se correção.',
  'Não olhar a borda externa, onde fica a pingadeira.',
  ['ABNT NBR 15575-4'])
D('D25','S3',['PT-01'],'Porta com dano, empeno ou falha de pintura',['R360','TEC'],
  ['Bordas inferior e superior da folha','Entorno da fechadura','Faces da folha'],
  'Folha íntegra, plana e com acabamento uniforme.','Amassado, lascado, empeno ou falha de pintura e laminado.',
  None,'Empeno que impede o fechamento.','Dano superficial ou falha de acabamento.',
  ['Varredura visual das duas faces','Fechar a porta e verificar o encosto no batente'],
  '—',
  'Constatado(a) [dano/empeno] na porta de [ambiente]. Recomenda-se [reparo/substituição].',
  'Não olhar a borda superior da folha.',
  ['ABNT NBR 15930-2'])
D('D26','S3',['PT-02'],'Batente ou guarnição com fresta, fita ou falha de arremate',['R360'],
  ['Encontro da guarnição com a parede','Encontro do batente com o piso','Faces do batente'],
  'Guarnição contínua, sem fresta, sem fita de proteção.','Fresta, guarnição solta, fita de proteção ou falha de arremate.',
  None,'Guarnição solta.','Fita de proteção ou fresta pequena.',
  ['Varredura visual dos dois lados do vão'],
  '—',
  'Constatado(a) [fita de proteção/fresta/guarnição solta] no batente de [ambiente]. Recomenda-se [remoção/arremate].',
  'Conferir só o lado de dentro do ambiente.',
  ['Memorial descritivo'])
D('D27','S3',['PT-03'],'Fechadura, dobradiça ou fechamento da porta com defeito',['TEC'],
  ['Fechadura e lingueta','Dobradiças','Folga entre folha e batente'],
  'Abre, fecha e tranca sem esforço; não raspa no piso nem no batente.','Raspa, não tranca, a chave falha ou a dobradiça está solta.',
  'Porta de entrada que não tranca.','Porta interna que não fecha ou raspa.','Ruído ou pequeno ajuste.',
  ['Abrir, fechar e trancar cada porta','Testar todas as chaves entregues'],
  'Chaves da unidade',
  'Constatado defeito de [fechadura/dobradiça/fechamento] na porta de [ambiente]. Recomenda-se regulagem ou substituição.',
  'Não testar as chaves de todas as portas.',
  ['ABNT NBR 15930-2','ABNT NBR 14913'])
D('D28','S3',['GC-01'],'Guarda-corpo abaixo da altura mínima ou com folga',['TEC','R360'],
  ['Altura junto a muretas e degraus','Fixações na base','Vãos entre montantes'],
  'Altura e vãos conforme norma, sem folga ao esforço.','Altura abaixo da mínima, vão excessivo ou folga na fixação.',
  'Qualquer não conformidade de altura, vão ou fixação.',None,None,
  ['Medir a altura a partir do piso acabado e de qualquer apoio de pé','Medir os vãos','Aplicar esforço manual moderado'],
  'Trena',
  'Constatado(a) [altura inferior à mínima/vão excessivo/folga na fixação] no guarda-corpo de [ambiente]. Recomenda-se correção antes da ocupação.',
  'Medir a altura a partir do piso sem considerar a mureta, que vira degrau para criança.',
  ['ABNT NBR 14718'])
D('D29','S3',['GC-02'],'Guarda-corpo com corrosão, pintura falha ou vidro danificado',['R360'],
  ['Base dos montantes','Soldas e parafusos','Vidros e fixações'],
  'Sem corrosão, pintura íntegra, vidros íntegros.','Ponto de ferrugem, pintura descascada ou vidro com lasca.',
  'Vidro trincado.','Corrosão em fixação.','Falha de pintura.',
  ['Varredura visual de perto'],
  'Lanterna',
  'Constatado(a) [corrosão/falha de pintura/vidro danificado] no guarda-corpo de [ambiente]. Recomenda-se reparo.',
  'Olhar só o corrimão e não a base dos montantes.',
  ['ABNT NBR 14718'])

# ---------------- S4 · Hidrossanitário, louças e bancadas ----------------
D('D30','S4',['HS-05'],'Vazamento em registro, flexível, sifão ou conexão',['TEC','RSEN'],
  ['Sob a cuba e o tanque','Registros e base da bacia','Parede do lado oposto aos pontos de água'],
  'Sem gotejamento nem umidade com o sistema em uso.','Gotejamento, umidade ou mancha surgindo após uso.',
  'Vazamento ativo em parede ou próximo a instalação elétrica.','Gotejamento em conexão aparente.','Umidade leve que cessa com aperto.',
  ['Abrir todos os pontos por alguns minutos','Conferir sob as louças com lanterna e papel seco','Verificar o hidrômetro com tudo fechado'],
  'Lanterna, papel toalha',
  'Constatado vazamento em [ponto] de [ambiente]. Recomenda-se reparo e verificação de danos ao redor.',
  'Olhar só com tudo fechado: muitos vazamentos aparecem com o ponto em uso.',
  ['ABNT NBR 5626'])
D('D31','S4',['HS-05'],'Vazão baixa em ponto de consumo',['TEC'],
  ['Chuveiro','Torneiras','Ponto de máquina'],
  'Vazão compatível com o uso de cada ponto.','Jato fraco ou intermitente.',
  None,'Ponto praticamente sem vazão.','Vazão abaixo do esperado.',
  ['Abrir cada ponto e observar','Se houver dúvida, medir o tempo para encher um volume conhecido'],
  'Balde graduado, cronômetro',
  'Constatada vazão insuficiente em [ponto] de [ambiente]. Recomenda-se verificação da instalação.',
  'Testar com outros pontos abertos sem anotar a condição.',
  ['ABNT NBR 5626'])
D('D32','S4',['HS-05'],'Água quente ausente ou com quente e fria invertidas',['TEC'],
  ['Chuveiro','Misturadores','Aquecedor'],
  'Água quente nos pontos previstos, do lado correto.','Água fria no ponto de quente ou comandos invertidos.',
  None,'Água quente ausente em ponto previsto.','Comandos invertidos.',
  ['Acionar cada misturador e registro','Conferir com o memorial quais pontos têm água quente'],
  '—',
  'Constatado(a) [ausência de água quente/inversão] em [ponto] de [ambiente]. Recomenda-se correção.',
  'Concluir pela falta de gás quando o aquecedor ainda não foi ligado.',
  ['ABNT NBR 5626','Memorial descritivo'])
D('D33','S4',['HS-01','HS-05'],'Descarga com defeito ou vazamento na bacia',['TEC'],
  ['Caixa acoplada ou válvula','Base da bacia','Ligação com a parede'],
  'Descarga completa, sem fluxo contínuo e sem vazamento na base.','Água correndo sem parar, descarga fraca ou vazamento na base.',
  'Vazamento na base com risco de dano ao andar de baixo.','Fluxo contínuo para a bacia ou descarga fraca.','Ruído ou ajuste de boia.',
  ['Acionar a descarga mais de uma vez','Observar a base com papel seco','Esperar o enchimento e ouvir'],
  'Papel toalha',
  'Constatado(a) [vazamento/descarga com defeito] na bacia de [ambiente]. Recomenda-se reparo.',
  'Acionar a descarga uma única vez.',
  ['ABNT NBR 15097-1'])
D('D34','S4',['HS-01'],'Louça solta, trincada ou mal fixada',['R360','TEC'],
  ['Base e fixação da bacia','Lavatório e coluna','Tanque'],
  'Louça íntegra e firme.','Trinca, lasca ou louça que se move.',
  'Louça trincada ou solta.',None,'Lasca superficial.',
  ['Varredura visual','Aplicar leve esforço lateral'],
  '—',
  'Constatado(a) [trinca/folga] em [louça] de [ambiente]. Recomenda-se [substituição/refixação].',
  'Não checar a fixação da bacia com o pé.',
  ['ABNT NBR 15097-1'])
D('D35','S4',['HS-04'],'Ralo sem grelha ou obstruído',['R360','TEC'],
  ['Box','Área de serviço','Varanda'],
  'Ralo com grelha e porta-grelha, desobstruído.','Grelha ausente, ralo aberto, obstruído com resíduo.',
  None,'Ralo obstruído.','Grelha ou porta-grelha ausente.',
  ['Varredura visual','Lançar água e conferir o escoamento'],
  'Balde',
  'Constatado ralo [sem grelha/obstruído] em [ambiente]. Recomenda-se [instalação da grelha/desobstrução].',
  'Confundir proteção temporária de obra com ausência de grelha.',
  ['ABNT NBR 8160'])
D('D36','S4',['HS-04','HS-05'],'Escoamento lento ou retorno de odor',['TEC'],
  ['Ralos','Pias e lavatórios','Tanque'],
  'Escoa rápido, sem gorgolejo e sem cheiro.','Água demora a escoar, gorgoleja ou há cheiro de esgoto.',
  'Retorno de esgoto.','Escoamento lento ou odor.','Gorgolejo sem odor.',
  ['Encher cuba ou tanque e soltar de uma vez','Lançar água nos ralos e observar'],
  'Balde',
  'Constatado(a) [escoamento lento/odor] em [ponto] de [ambiente]. Recomenda-se verificação da instalação de esgoto.',
  'Testar com pouco volume de água.',
  ['ABNT NBR 8160'])
D('D37','S4',['HS-02','HS-03'],'Metal ausente ou com acabamento danificado',['R360'],
  ['Torneiras e misturadores','Canoplas de registros','Chuveiro e ducha'],
  'Metais presentes e sem danos.','Metal faltando, canopla solta, risco ou mancha no cromado.',
  None,'Metal previsto ausente.','Risco ou canopla solta.',
  ['Varredura visual','Conferir com o memorial quais metais são entregues'],
  'Memorial descritivo',
  'Constatado(a) [ausência/dano] de [metal] em [ambiente]. Recomenda-se [instalação/substituição].',
  'Apontar como falta um item que o memorial não prevê.',
  ['Memorial descritivo'])
D('D38','S4',['BL-01','BL-02'],'Bancada ou cuba trincada, manchada ou mal vedada',['R360','TEC'],
  ['Encontro da bancada com a parede','Entorno da cuba','Frontão e saia'],
  'Pedra íntegra, nivelada e vedada junto à parede.','Trinca, mancha, desnível ou falta de vedação.',
  'Bancada solta.','Trinca ou falta de vedação junto à parede.','Mancha ou pequena lasca.',
  ['Varredura visual','Nivelar a bancada','Jogar pouca água no encontro com a parede'],
  'Nível de bolha',
  'Constatado(a) [trinca/mancha/falta de vedação] na bancada de [ambiente]. Recomenda-se [reparo/substituição].',
  'Não conferir a vedação atrás da cuba.',
  ['Memorial descritivo'])

# ---------------- S5 · Elétrica ----------------
D('D39','S5',['EL-01'],'Tomada ou interruptor sem espelho, solto ou danificado',['R360'],
  ['Tomadas baixas atrás de portas','Bancadas','Área de serviço'],
  'Todos os pontos com espelho firme e íntegro.','Espelho ausente, solto, trincado ou sujo de tinta.',
  'Ponto sem espelho com condutores expostos.','Espelho solto.','Espelho com tinta ou risco.',
  ['Varredura visual de todos os pontos'],
  '—',
  'Constatado(a) [ausência/folga/dano] de espelho em [n] ponto(s) de [ambiente]. Recomenda-se [instalação/fixação].',
  'Pular os pontos escondidos atrás de portas abertas.',
  ['ABNT NBR 5410'])
D('D40','S5',['EL-03'],'Tomada sem energia ou com ligação incorreta',['TEC'],
  ['Todas as tomadas','Tomadas de bancada','Pontos de chuveiro e máquina'],
  'Tensão presente, fase, neutro e terra corretos.','Sem tensão, polaridade invertida ou sem aterramento.',
  'Ligação incorreta ou ausência de aterramento.','Tomada sem tensão.',None,
  ['Testar cada tomada com testador de tomada','Conferir a tensão nos pontos de 220 V'],
  'Testador de tomada, multímetro',
  'Constatada [ausência de tensão/ligação incorreta] em [n] tomada(s) de [ambiente]. Recomenda-se correção.',
  'Testar por amostragem em vez de tomada por tomada.',
  ['ABNT NBR 5410','ABNT NBR 14136'])
D('D41','S5',['EL-02','EL-03'],'Interruptor, ponto de luz ou campainha sem funcionamento',['TEC'],
  ['Interruptores simples e paralelos','Campainha','Interfone'],
  'Todos os comandos acionam o ponto correspondente.','Comando sem efeito, invertido ou intermitente.',
  None,'Comando sem funcionamento.','Comando invertido.',
  ['Acionar cada interruptor com lâmpada de teste','Acionar campainha e interfone'],
  'Lâmpada de teste com soquete',
  'Constatado [interruptor/ponto/campainha] sem funcionamento em [ambiente]. Recomenda-se correção.',
  'Testar sem lâmpada e concluir que o circuito funciona.',
  ['ABNT NBR 5410'])
D('D42','S5',['EL-04'],'Quadro sem identificação dos circuitos ou sem DR',['TEC','DOC'],
  ['Etiquetas dos disjuntores','Dispositivo DR','Tampa e espelho do quadro'],
  'Circuitos identificados e DR instalado conforme projeto.','Circuitos sem identificação, DR ausente ou tampa faltando.',
  'DR ausente onde a norma exige.','Circuitos sem identificação.','Tampa ou acabamento do quadro com falha.',
  ['Abrir o quadro e conferir as etiquetas','Acionar o botão de teste do DR','Comparar com o diagrama do projeto'],
  'Diagrama unifilar do projeto',
  'Constatado(a) [ausência de DR/falta de identificação dos circuitos] no quadro de distribuição. Recomenda-se adequação.',
  'Não apertar o botão de teste do DR.',
  ['ABNT NBR 5410'])
D('D43','S5',['EL-04'],'Disjuntor que desarma ou aquece',['TEC','RSEN'],
  ['Disjuntores dos circuitos de chuveiro e cozinha','Barramentos','Conexões'],
  'Circuitos suportam a carga de teste sem desarme nem aquecimento.','Desarme sem causa aparente ou aquecimento anormal.',
  'Aquecimento anormal ou cheiro de queimado.','Desarme recorrente.',None,
  ['Ligar cargas de teste por circuito','Verificar temperatura com câmera térmica, se disponível'],
  'Câmera térmica (opcional)',
  'Constatado(a) [desarme/aquecimento] do disjuntor do circuito [n]. Recomenda-se verificação por eletricista.',
  'Ligar todas as cargas de uma vez e não saber qual circuito falhou.',
  ['ABNT NBR 5410'])
D('D44','S5',['EL-02'],'Ponto de luz ou fiação sem arremate',['R360'],
  ['Pontos de luz no teto','Caixas de passagem','Pontos de ar-condicionado'],
  'Pontos arrematados, condutores protegidos.','Condutor exposto sem isolação ou caixa sem tampa.',
  'Condutor energizado exposto ao toque.','Caixa sem tampa.','Arremate de gesso ou pintura irregular.',
  ['Varredura visual do teto e das paredes'],
  'Lanterna',
  'Constatado(a) [condutor exposto/caixa sem tampa] em [ambiente]. Recomenda-se arremate.',
  'Confundir o ponto previsto sem luminária (escopo do morador) com defeito.',
  ['ABNT NBR 5410'])

# ---------------- S6 · Áreas molhadas e impermeabilização ----------------
D('D45','S6',['PS-02','HS-03'],'Água escapa do box para o banheiro',['TEC'],
  ['Soleira ou desnível do box','Encontro do vidro com o piso','Ralo do box'],
  'Água do banho fica contida no box.','Água passa para o piso do banheiro.',
  None,'Água escapa e empoça no banheiro.','Escape mínimo junto ao vidro.',
  ['Abrir o chuveiro por alguns minutos','Observar a soleira e o encontro do vidro'],
  '—',
  'Constatado escape de água do box para o piso do banheiro em [local]. Recomenda-se correção do desnível ou da vedação.',
  'Testar sem o vidro do box instalado e aprovar mesmo assim.',
  ['ABNT NBR 15575-3','Projeto executivo'])
D('D46','S6',['PV-03','TT-01'],'Umidade no pé da parede de área molhada',['R360','RSEN','TEC'],
  ['Parede do lado seco vizinha ao box','Rodapé junto à área de serviço','Teto do andar de baixo, se acessível'],
  'Parede seca dos dois lados.','Mancha, bolha na pintura ou umidade na base da parede.',
  'Umidade ativa indicando falha de impermeabilização.','Mancha de umidade seca.',None,
  ['Varredura visual da face seca da parede','Confirmar com medidor de umidade ou câmera térmica'],
  'Medidor de umidade, câmera térmica',
  'Constatada umidade na base da parede [local] de [ambiente], vizinha à área molhada. Recomenda-se investigação da impermeabilização.',
  'Olhar só dentro do banheiro e não o lado de fora da parede.',
  ['ABNT NBR 9575','ABNT NBR 15575-3'])
D('D47','S6',['PV-03','BL-02'],'Vedação ausente em encontro de box, bancada e louça',['R360'],
  ['Encontro da bancada com a parede','Base da bacia','Cantos do box'],
  'Encontros vedados de forma contínua.','Silicone ou rejunte ausente, descolado ou com falha.',
  None,'Falta de vedação em área molhada.','Acabamento irregular do selante.',
  ['Varredura visual dos encontros'],
  'Lanterna',
  'Constatada falta de vedação em [encontro] de [ambiente]. Recomenda-se aplicação de selante.',
  'Esquecer a vedação atrás da bacia.',
  ['ABNT NBR 13754'])
D('D48','S6',['HS-05'],'Ensaio de estanqueidade não comprovado',['DOC'],
  ['Registros da construtora','Termo de entrega','Manual do proprietário'],
  'Registro do teste de estanqueidade das áreas impermeabilizadas disponível.','Sem registro do teste de estanqueidade.',
  None,'Ausência de registro do teste.',None,
  ['Solicitar o registro do teste de estanqueidade das áreas molhadas e varandas'],
  'Documentação da obra',
  'Não foi apresentado registro do teste de estanqueidade das áreas impermeabilizadas da unidade. Recomenda-se solicitar à construtora.',
  'Aceitar a declaração verbal no lugar do registro.',
  ['ABNT NBR 9574'])

# ---------------- S7 · Memorial, medidas e entrega ----------------
D('D49','S7',['PS-01','RS-01','HS-01','HS-03','HS-02'],'Item do memorial ausente ou diferente',['R360','DOC'],
  ['Pisos e rodapés','Louças, metais e assentos','Acabamentos especificados'],
  'Unidade conforme o memorial descritivo.','Item previsto ausente ou entregue com especificação diferente.',
  None,'Item previsto ausente.','Especificação diferente de efeito estético.',
  ['Levar o memorial descritivo','Conferir item a item por ambiente'],
  'Memorial descritivo',
  'Constatado(a) [ausência/divergência] de [item] em [ambiente] em relação ao memorial descritivo. Recomenda-se adequação.',
  'Apontar como defeito o que o memorial deixa para o morador.',
  ['Memorial descritivo (Lei 4.591/1964, art. 32)'])
D('D50','S7',['PV-04'],'Dimensão ou pé-direito diferente do projeto',['RSEN','TEC'],
  ['Comprimento e largura dos ambientes','Pé-direito','Vãos de portas e janelas'],
  'Medidas compatíveis com o projeto.','Diferença relevante em relação ao projeto.',
  None,'Diferença que afeta uso ou mobiliário.','Diferença pequena.',
  ['Comparar a nuvem de pontos do robô com a planta','Confirmar com trena os ambientes com diferença'],
  'Trena a laser',
  'Constatada diferença de [cm] em [dimensão] de [ambiente] em relação ao projeto. Recomenda-se esclarecimento pela construtora.',
  'Medir sobre o contrapiso e comparar com medida de piso acabado.',
  ['Projeto aprovado e memorial descritivo'])
D('D51','S7',['PS-05','PT-02'],'Limpeza final incompleta',['R360'],
  ['Vidros e esquadrias','Batentes com fita','Louças e bancadas'],
  'Unidade limpa, sem fitas, etiquetas nem resíduos.','Fita de proteção, etiqueta, pó ou resíduo de obra.',
  None,None,'Qualquer item de limpeza pendente.',
  ['Varredura visual de todos os ambientes'],
  '—',
  'Constatada limpeza final incompleta em [ambiente]: [descrição]. Recomenda-se limpeza antes da entrega.',
  'Misturar limpeza com defeito no mesmo apontamento.',
  ['Memorial descritivo'])
D('D52','S7',[],'Manual do proprietário e termos de garantia não entregues',['DOC'],
  ['Manual de uso, operação e manutenção','Termo de garantia','Projetos de instalações (as built)'],
  'Manual e termos entregues com a unidade.','Documentação ausente ou incompleta.',
  None,'Manual ou termo de garantia ausente.',None,
  ['Solicitar e conferir o manual, o termo de garantia e os projetos'],
  'Lista de documentos',
  'Não foram entregues [documentos] na vistoria. Recomenda-se solicitar à construtora.',
  'Assinar o termo de recebimento sem receber o manual.',
  ['ABNT NBR 14037','ABNT NBR 17170'])

# ---------------- Rev. 01 · defeitos incluídos no cruzamento normativo ----------------
D('D53','S1',[],'Desnível abrupto sem sinalização',['TEC','R360'],
  ['Transição entre ambientes e para a varanda','Soleira de box e de área de serviço','Rebaixo de porta de entrada'],
  'Desnível dentro do limite ou sinalizado por mudança de cor, testeira ou faixa.','Degrau abrupto acima do limite, sem sinalização visual.',
  'Degrau sem sinalização em rota de circulação.','Degrau sinalizado de forma insuficiente.',None,
  ['Medir a altura do degrau com régua e paquímetro','Verificar se há contraste de cor ou testeira'],
  'Régua, paquímetro',
  'Constatado desnível abrupto de [mm] em [local], sem sinalização visual. Recomenda-se sinalização ou correção do desnível.',
  'Tratar o degrau do box como defeito quando o projeto o prevê e ele está sinalizado.',
  ['ABNT NBR 15575-3'])
D('D54','S1',['PS-01'],'Contrapiso com depressão, quebra ou pulverulência',['R360','TEC'],
  ['Ambientes entregues sem revestimento','Entorno de ralos e shafts','Encontro com paredes'],
  'Contrapiso plano, íntegro e sem desagregação superficial.','Depressão, quebra, trinca ou superfície que esfarela ao risco.',
  None,'Contrapiso que esfarela ou soa oco em área extensa.','Depressão ou quebra pontual.',
  ['Varredura visual com luz rasante','Riscar com prego e percutir os pontos suspeitos'],
  'Régua de 2 m, prego de aço, martelo de borracha',
  'Constatado(a) [depressão/quebra/pulverulência] no contrapiso de [ambiente], conforme croqui. Recomenda-se reparo antes da instalação do revestimento.',
  'Aceitar contrapiso fraco porque o comprador vai cobri-lo com piso.',
  ['ABNT NBR 17170 (Tabela 3)','ABNT NBR 15575-3'])
D('D55','S3',[],'Porta corta-fogo sem fechamento automático ou com ferragem falha',['TEC','R360'],
  ['Hall do andar e escada','Molas aéreas e dobradiças','Barra antipânico e placa de identificação'],
  'A porta fecha e trava sozinha a partir de qualquer abertura, sem calço.','Porta não fecha sozinha, fica entreaberta, raspa ou está calçada.',
  'Porta corta-fogo que não fecha sozinha ou está calçada.','Regulagem de mola ou dobradiça falha.','Dano de pintura ou acabamento.',
  ['Abrir a 90° e soltar: a porta deve fechar e travar','Conferir placa de identificação e estado da folha'],
  '—',
  'Constatado que a porta corta-fogo de [local] [não fecha automaticamente/apresenta falha de regulagem]. Recomenda-se regulagem ou substituição da ferragem.',
  'Vistoriar só a unidade e esquecer a porta corta-fogo do hall, que é área comum.',
  ['ABNT NBR 11742','ABNT NBR 17170 (Tabela 3)'])
D('D56','S4',[],'Ponto de gás sem registro, sem vedação ou em ambiente sem ventilação',['TEC','R360','DOC'],
  ['Ponto do fogão e do aquecedor','Registro de corte e abrigo do medidor','Ventilação permanente do ambiente'],
  'Registro acessível, tampão vedado e ventilação permanente.','Sem registro ou tampão, cheiro de gás ou ventilação ausente.',
  'Cheiro de gás, ponto aberto ou aparelho a gás em ambiente sem ventilação.','Registro inacessível ou sem identificação.','Acabamento do abrigo danificado.',
  ['Conferir registro, tampão e ventilação','Espuma de sabão nas conexões aparentes (ficha D61 para o laudo da rede)'],
  'Detector de gás portátil, espuma de sabão',
  'Constatado(a) [falta de registro/falta de vedação/ventilação inadequada] no ponto de gás de [ambiente]. Recomenda-se correção antes da ligação do gás.',
  'Testar a rede com chama ou ligar aparelho a gás sem conferir a ventilação.',
  ['ABNT NBR 15526','ABNT NBR 13103'])
D('D57','S5',[],'Infraestrutura de ar-condicionado ausente ou com dreno sem caimento',['R360','TEC','DOC'],
  ['Ponto da evaporadora e da condensadora','Saída do dreno','Ponto elétrico dedicado'],
  'Infraestrutura conforme o memorial: tubulação, dreno com caimento e ponto elétrico.','Infraestrutura ausente, dreno sem caimento ou sem destino, ponto elétrico faltando.',
  None,'Infraestrutura prevista no memorial ausente ou incompleta.','Acabamento ou tampa faltando.',
  ['Conferir os pontos contra o memorial','Despejar água no dreno e verificar o escoamento'],
  'Memorial descritivo, garrafa com água',
  'Constatado(a) [ausência/falha] na infraestrutura de ar-condicionado de [ambiente]. Recomenda-se adequação ao memorial.',
  'Não testar o dreno, que só dá problema quando o aparelho já está instalado.',
  ['Memorial descritivo','ABNT NBR 16401-1'])
D('D58','S5',[],'Interfone, telefonia ou antena sem funcionamento',['TEC'],
  ['Interfone da unidade','Tomadas de telefone, dados e TV','Quadro de telecom'],
  'Interfone chama e fala com a portaria; pontos de telecom identificados.','Interfone mudo, sem chamada ou pontos de telecom sem sinal ou sem cabo-guia.',
  None,'Interfone sem funcionamento.','Ponto de telecom sem identificação.',
  ['Chamar a portaria pelo interfone','Conferir a presença de cabo-guia nos pontos de telecom'],
  '—',
  'Constatado que [interfone/ponto de telecom] de [ambiente] [não funciona/está incompleto]. Recomenda-se correção.',
  'Deixar o interfone para depois da mudança, quando a falha vira discussão.',
  ['ABNT NBR 17170 (Tabela 2)','Memorial descritivo'])
D('D59','S6',[],'Piso de área molhada sem resistência ao escorregamento comprovada',['DOC','TEC'],
  ['Box','Varanda descoberta','Área de serviço'],
  'Ficha técnica do piso comprova atrito adequado ao uso molhado.','Piso polido ou sem comprovação de atrito em área molhada.',
  'Piso escorregadio dentro do box.','Falta a comprovação do atrito.',None,
  ['Pedir a ficha técnica do piso e conferir o coeficiente de atrito','Molhar e verificar a aderência com o calçado'],
  'Ficha técnica do revestimento',
  'Não comprovada a resistência ao escorregamento do piso de [ambiente]. Recomenda-se apresentar a ficha técnica ou tratar a superfície.',
  'Julgar o atrito pelo toque da mão seca.',
  ['ABNT NBR 15575-3','ABNT NBR 13818 (Anexo N)'])
D('D60','S7',[],'Sinalização de emergência ou de acessibilidade danificada ou ausente',['R360'],
  ['Placas de rota de fuga','Extintores e hidrantes do andar','Sinalização tátil e visual de acessibilidade'],
  'Sinalização íntegra, visível e conforme o projeto aprovado.','Placa ausente, quebrada, manchada ou encoberta.',
  'Rota de fuga sem sinalização.','Placa danificada ou encoberta.','Mancha ou risco.',
  ['Varredura visual do hall, da escada e do trajeto até a unidade'],
  '—',
  'Constatada sinalização de [emergência/acessibilidade] [ausente/danificada] em [local]. Recomenda-se reposição.',
  'Não registrar a área comum por ser responsabilidade do condomínio: na entrega, ainda é da construtora.',
  ['ABNT NBR 13434-2','ABNT NBR 9050','ABNT NBR 17170 (Tabela 3)'])
D('D61','S7',[],'Laudo de estanqueidade do gás ou documentos de instalações não apresentados',['DOC'],
  ['Laudo de estanqueidade da rede de gás','Projetos as built de instalações','Certificados de equipamentos'],
  'Documentos apresentados e coerentes com a unidade.','Documento ausente, sem responsável técnico ou de outra unidade.',
  'Rede de gás sem laudo de estanqueidade.','As built ou certificado ausente.',None,
  ['Solicitar os documentos e conferir unidade, data e responsável técnico'],
  'Lista de documentos',
  'Não foi apresentado [documento] referente a [sistema]. Recomenda-se solicitar à construtora.',
  'Aceitar laudo genérico do empreendimento sem referência à prumada da unidade.',
  ['ABNT NBR 15526','ABNT NBR 14037'])

# ---------------- Rev. 01 · camadas normativas por defeito ----------------
# Critério numérico de referência (conferir na edição vigente antes de usar em laudo).
CRITERIO = {
 'D03': 'Ressalto entre peças ≤ 1 mm; planeza: irregularidade gradual ≤ 3 mm sob régua de 2 m (NBR 13753)',
 'D06': 'Caimento em direção ao ralo, sem empoçamento; registrar o caimento medido em % e comparar ao projeto',
 'D15': 'Desvio de prumo de parede interna ≤ H/900 (H = altura da parede) (NBR 13749)',
 'D16': 'Planeza: ≤ 3 mm sob régua de 2 m; irregularidade abrupta ≤ 1 mm sob régua de 20 cm (NBR 13749)',
 'D28': 'Altura ≥ 1,10 m do piso acabado; vão livre ≤ 11 cm; sem elemento escalável até 45 cm (NBR 14718)',
 'D42': 'DR de alta sensibilidade (≤ 30 mA) nos circuitos de banheiro, cozinha, área de serviço e tomadas externas (NBR 5410, 5.1.3.2.2)',
 'D53': 'Desnível abrupto acima de 5 mm em área privativa exige sinalização visual (NBR 15575-3)',
 'D59': 'Coeficiente de atrito dinâmico ≥ 0,4 em área molhada (NBR 13818, Anexo N, via NBR 15575-3)',
 'D11': 'Registrar a abertura medida com fissurômetro; abertura ≤ 0,5 mm tratada como fissura (NBR 9575)',
}
# Prazo tecnicamente recomendado (NBR 17170:2022, Tabela 2), contado do documento de conclusão.
GARANTIA = {
 'D01':'1 ano (revestimento de piso: perda de aderência)','D03':'1 ano (revestimento de piso)','D04':'1 ano (rejuntamento)',
 'D07':'1 ano (revestimento de piso)','D09':'1 ano (rodapés)','D11':'5 anos (vedação: perda de integridade); 3 anos (revestimento argamassado)',
 'D13':'3 anos para látex interno de qualidade superior; ver tabela por tipo de tinta','D14':'3 anos (revestimento interno: perda de estanqueidade)',
 'D16':'3 anos (revestimento argamassado interno)','D17':'1 ano (forro: fissuras e deformações); 3 anos (dessolidarização)',
 'D19':'3 anos (acabamento decorativo aderido)','D22':'1 ano (vedação interface vertical/esquadria); 3 anos (vedação entre componentes)',
 'D23':'1 ano (desencaixe e deslocamento); 3 anos (falha de funcionamento)','D24':'5 anos (peitoris: ruptura ou perda de estabilidade)',
 'D25':'1 ano (folha de madeira: empenamento e acabamento); 3 anos (ruptura)','D27':'1 ano (desencaixe); 3 anos (falha de funcionamento)',
 'D28':'5 anos (guarda-corpo: ruptura ou perda de estabilidade)','D29':'1 ano (oxidação sem perda de seção)',
 'D30':'1 ano (flexíveis, sifões, válvulas e ralos)','D31':'1 ano (produto); 3 anos (instalação de ramais)',
 'D32':'1 ano (produto); 3 anos (instalação de ramais)','D33':'1 ano (produto); 3 anos (instalação de louças)',
 'D34':'1 ano (produto); 3 anos (instalação)','D35':'1 ano (ralos e acabamentos)','D36':'1 ano (produto); 3 anos (instalação de ramais)',
 'D37':'1 ano (produto); 3 anos (instalação)','D38':'1 ano (produto e vedação bancada/frontão); 3 anos (instalação)',
 'D40':'1 ano (produto); 3 anos (instalação)','D41':'1 ano (produto); 3 anos (instalação)','D42':'1 ano (produto); 3 anos (instalação)',
 'D43':'1 ano (produto); 3 anos (instalação)','D45':'5 anos (impermeabilização: perda de estanqueidade)',
 'D46':'5 anos (impermeabilização: perda de estanqueidade)','D47':'1 ano (vedação bancada/frontão)',
 'D54':'3 anos (contrapiso: dessolidarização e pulverulência)','D55':'1 ano (molas, dobradiças, barras); 3 anos (folha e marcos)',
 'D56':'1 ano (produto aparente); 3 anos (produto não acessível e instalação); 5 anos (prumadas)',
 'D57':'1 ano (produto); 3 anos (instalação da infraestrutura)','D58':'1 ano (equipamentos); 3 anos (infraestrutura)',
 'D60':'1 ano (produto); 3 anos (instalação)',
}
# Falhas aparentes que a NBR 17170 (9.4, Tabela 3) manda identificar no ato da entrega.
APARENTE = {'D02','D04','D05','D12','D13','D17','D18','D19','D20','D21','D23','D25','D26','D34','D37','D38','D39','D54','D55','D60'}
# Natureza da constatação (terminologia NBR 13752 / IBAPE).
NATUREZA_ROT = {'A':'Anomalia construtiva (endógena)','F':'Falha de funcionamento','N':'Não conformidade com memorial/projeto','D':'Pendência documental'}
_F = {'D23','D27','D30','D31','D32','D33','D36','D40','D41','D43','D45','D55','D58'}
_N = {'D05','D49','D50','D57','D10'}
_D = {'D48','D52','D59','D61'}
for d in CAT:
    d['criterio'] = CRITERIO.get(d['id'])
    d['garantia_17170'] = GARANTIA.get(d['id'])
    d['falha_aparente_17170'] = d['id'] in APARENTE
    d['natureza'] = 'F' if d['id'] in _F else 'N' if d['id'] in _N else 'D' if d['id'] in _D else 'A'
    if d['falha_aparente_17170'] and not any('17170' in n for n in d['normas']):
        d['normas'] = d['normas'] + ['ABNT NBR 17170 (Tabela 3)']

assert len({d['id'] for d in CAT}) == len(CAT)
assert all(d['captura'] and d['captura'][0] in CAPTURA for d in CAT)
assert all(c in CAPTURA for d in CAT for c in d['captura'])
assert set(CRITERIO) | set(GARANTIA) | APARENTE <= {d['id'] for d in CAT}

def cobertura():
    """Captura principal e cobertura possível pelo robô (sozinho ou como triagem)."""
    principal = {k: sum(1 for d in CAT if d['captura'][0] == k) for k in CAPTURA}
    robo_sozinho = sum(1 for d in CAT if set(d['captura']) <= {'R360', 'RSEN'})
    robo_triagem = sum(1 for d in CAT if set(d['captura']) & {'R360', 'RSEN'} and not set(d['captura']) <= {'R360', 'RSEN'})
    so_humano = len(CAT) - robo_sozinho - robo_triagem
    return dict(total=len(CAT), principal=principal, robo_sozinho=robo_sozinho, robo_triagem=robo_triagem, so_humano=so_humano)

BY_ID = {d['id']: d for d in CAT}

if __name__ == '__main__':
    out = Path(__file__).parent / 'out'
    out.mkdir(exist_ok=True)
    doc = dict(codigo='CL-VE-02', titulo='Catálogo MENSURA de defeitos de vistoria de entrega', revisao=REV,
               captura=CAPTURA, prioridade=PRIORIDADE, natureza=NATUREZA_ROT, sistemas=dict(SISTEMAS), cobertura=cobertura(), defeitos=CAT)
    (out / 'CL-VE-02.json').write_text(json.dumps(doc, ensure_ascii=False, indent=1))
    print(json.dumps(cobertura(), ensure_ascii=False))
