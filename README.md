# MENSURA · Vistoria de entrega com robô 360° + IA

Material técnico do protótipo de vistoria de entrega de imóveis da MENSURA Engenharia: o robô capta a unidade em vídeo 360°, a IA faz a leitura visual, o técnico confere em campo o que exige contato ou medição, e o engenheiro responsável revisa e assina o laudo.

**Situação:** minuta técnica (Rev. 01, cruzada com as NBRs de vistoria), sujeita à validação do responsável técnico. Não usar como laudo real.

## Entregáveis (`out/`)
- `MENSURA-Catalogo-Defeitos-CL-VE-02.pdf`: catálogo de 61 defeitos em 7 sistemas (32 p.). Cada ficha traz o critério de conformidade, o limite numérico de referência quando a norma o define, se é falha aparente a registrar no ato da entrega (NBR 17170, Tabela 3), o prazo de garantia recomendado (Tabela 2), onde olhar, como testar, a prioridade P1–P3, a frase do laudo e quem capta o defeito.
- `MENSURA-Modelo-Laudo-Vistoria-Entrega.pdf`: laudo-modelo anonimizado (29 p.), com enquadramento pela NBR 13752:2024, quadro de aplicabilidade da 15575 e da 17170, cadeia de evidência do vídeo e limitações, com redação gerada pelo catálogo.
- `CL-VE-02.json`: o catálogo em formato de máquina, para alimentar a leitura por IA.

## Quem capta cada defeito
| Código | Captura | Defeitos (captura principal) |
|---|---|---|
| R360 | Robô · câmera 360° | 33 |
| RSEN | Robô · sensor embarcado | 1 |
| TEC | Técnico em campo | 23 |
| DOC | Conferência documental | 4 |

Previsão de cobertura, a medir no piloto: o robô capta sozinho 17 defeitos e faz a triagem de 26 para o técnico confirmar; 18 ficam só com técnico ou documento.

## Como gerar
Requisitos: Python 3.11+, Playwright com Chrome (`pip install playwright pymupdf pillow`).
```
python3 catalogo_cl_ve_02.py   # valida o catálogo e gera out/CL-VE-02.json
python3 build.py && python3 mkpdf.py   # laudo-modelo
python3 build_catalogo.py      # catálogo em PDF
```
`catalogo_cl_ve_02.py` é a fonte única: alterar defeito, prioridade ou frase ali e regenerar.

## Notas
- Enquadramento: vistoria de constatação com análise de conformidade (ABNT NBR 13752:2024). P1–P3 é critério MENSURA de risco, não tabela de norma.
- Os limites numéricos foram tirados de fontes públicas e precisam ser conferidos na edição vigente de cada norma antes do uso em laudo. Cruzamento completo em `docs/cruzamento-nbr.md`.
- As normas citadas são referência de consulta; o laudo não substitui ensaio de conformidade.
- Fotos (`fotos-m/`) de vistoria real com autorização, unidade e cliente não identificados.

© MENSURA Engenharia. Uso restrito: não redistribuir sem autorização.
