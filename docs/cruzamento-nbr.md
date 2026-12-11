# Cruzamento CL-VE-02 × NBRs de vistoria (11/12/2026)

> Aplicado na Rev. 01: itens A1 a A5, B, C (gás, corta-fogo, sinalização, ar-condicionado, interfone, desnível sinalizado, atrito, contrapiso, documentos de gás) e E. Falta conferir os valores numéricos na edição vigente de cada norma.

Base: Rev. 00 do catálogo, 52 defeitos, 48 citações de NBR.
Fontes conferidas: NBR 17170:2022 (texto integral, cópia CONFEA/CREA), NBR 13752:2024 (apresentação IBAPE-SP 19/11/2024), Norma de Inspeção Predial IBAPE 2025, IBAPE-MG Norma 004 (entrega e recebimento), resumos públicos de 13753, 13749, 14718, 5410, 15575-3. Normas ABNT pagas não foram lidas na íntegra (exceto 17170): valores abaixo marcados "conferir" precisam da norma original antes do uso externo.

## Achados (por impacto)

### A. Enquadramento normativo do laudo — maior ganho
1. **NBR 13752:2024 é a âncora correta da vistoria de entrega**, não a 16747. A 13752 classifica "vistoria de entrega e recebimento de obra" como vistoria de constatação + análise comparativa de conformidade (projeto, memorial, normas). A 16747 é inspeção predial de edificação em uso. Hoje o laudo empresta a priorização da 16747; deve citar a 13752 como método e manter P1–P3 como critério MENSURA.
2. **NBR 17170:2022, Tabela 3 ("falhas aparentes... identificação deve ser feita no ato da entrega")** é o argumento comercial mais forte: a norma diz que falha aparente não registrada na entrega pode ser presumida como causada pelo usuário. O catálogo cita a 17170 só no D52 (documentação). Cada defeito estético deve ser marcado "falha aparente — registrar no ato (17170 T3)". Cobertura da T3 hoje: vedações/pintura/revestimentos (D04, D05, D12, D13, D19), esquadrias (D20, D23), vidros (D21), pisos (D02, D04, D05), forros (D17, D18), louças/bancadas (D34, D38), metais (D37), elétrica (D39). Faltam: **porta corta-fogo (regulagem de mola/dobradiça)**, sinalização de incêndio e de acessibilidade (área comum), contrapiso com depressão.
3. **Prazo de garantia por defeito (17170 Tabela 2)**: acrescentar campo `garantia` (ex.: rejunte 1 ano; revestimento interno 3 anos; látex interno etc.). Transforma o laudo em mapa de garantia para o comprador. Ressalva obrigatória da norma: a 17170 não se aplica a projetos protocolados antes da publicação (+180 dias) — o laudo deve checar a data de protocolo do empreendimento.
4. **Aplicabilidade da 15575** (projetos protocolados a partir de 19/07/2013): mesma lógica, campo no cabeçalho do laudo.
5. **Terminologia**: adotar a de IBAPE/13752 — anomalia (endógena/construtiva, exógena, natural, funcional) e falha — no lugar de "defeito" genérico no texto do laudo. O campo `origem` vira dado do catálogo.

### B. Critérios sem número — a ficha diz "acima da tolerância" mas não diz qual
| Ficha | Hoje | Valor normativo (conferir na norma) |
|---|---|---|
| D03 ressalto | "desnível perceptível" | NBR 13753: ressalto entre peças ≤ 1 mm; planeza ≤ 3 mm em régua de 2 m |
| D15 prumo | "acima da tolerância" | NBR 13749: prumo ≤ H/900 |
| D16 planeza | "acima da tolerância" | NBR 13749: ≤ 3 mm em 2 m; abruptas ≤ 1 mm em 20 cm |
| D28 guarda-corpo | "abaixo da mínima" | NBR 14718: altura ≥ 1,10 m; vão ≤ 11 cm; zona escalável até 45 cm |
| D42 quadro/DR | "DR ausente" | NBR 5410 5.1.3.2.2: DR ≤ 30 mA em banheiro, cozinha, área de serviço e tomadas externas |
| D06 caimento | "empoça" | NBR 15575-3 / projeto: registrar caimento medido (%) e desnível box ≤ projeto |
| Novo | — | NBR 15575-3: desnível abrupto > 5 mm em área privativa exige sinalização |
| Novo | — | NBR 15575-3 / 13818 Anexo N: atrito dinâmico ≥ 0,4 em área molhada (DOC: ficha do produto) |
Número na ficha = critério auditável, e é o que separa laudo técnico de opinião.

### C. Lacunas de escopo (defeitos que não existem no catálogo)
- **Gás (NBR 15526)**: ponto de gás, registro, ventilação permanente do ambiente, laudo de estanqueidade. Risco P1 e hoje ausente.
- **Porta corta-fogo e sinalização de emergência** (área comum, 17170 T3).
- **Infraestrutura de ar-condicionado** (dreno, ponto elétrico, carga) — item recorrente de memorial.
- **Interfone, telecom, antena coletiva** (funcional, TEC).
- **Aquecedor/medidores** (individualização de água e gás).
- **Acessibilidade** em área comum (NBR 9050) se o escopo incluir condomínio.

### D. Robô — onde a norma muda a captura
- 17170 T3 é quase toda visual: reforça R360 como principal nas 13+ classes de falha aparente; é o argumento de que o robô cobre exatamente o que a norma exige registrar no ato.
- Tolerâncias de mm (13753, 13749) seguem TEC — mantém a decisão atual.
- Medida de pé-direito/dimensão (D50) com LiDAR: aceitável para desvio de cm frente ao projeto; registrar a incerteza do sensor no laudo.
- Registro fotográfico: 13752 pede constatação com descrição minuciosa — o vídeo 360 com timestamp + planta é evidência superior; formalizar a cadeia (data, hora, posição, hash do arquivo) no laudo.

### E. Forma do laudo (13752)
Faltam no modelo: identificação da norma e edição citadas; objetivo/finalidade (constatação × conformidade); documentos examinados (projeto, memorial, manual) com versão; limitações da vistoria (sem ensaio destrutivo, condições de água/energia); data de protocolo do projeto (aplicabilidade 15575/17170); ART referenciada.

## Proposta de plano (Rev. 01)
1. Campos novos por defeito: `criterio_numerico`, `garantia_17170`, `falha_aparente_t3` (bool), `origem` (endógena/exógena/funcional/natural).
2. +6 a 8 defeitos (gás, corta-fogo, sinalização, ar-condicionado, interfone/telecom, desnível sinalizado, atrito).
3. Laudo: seção de enquadramento 13752, quadro de aplicabilidade 15575/17170, mapa de garantias, cadeia de evidência do vídeo.
4. Revisão: valores marcados "conferir" lidos na norma original (Target/ABNT Coleção) e validação do RT.
