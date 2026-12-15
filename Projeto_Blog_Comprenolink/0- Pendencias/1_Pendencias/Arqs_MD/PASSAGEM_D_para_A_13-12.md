# PASSAGEM da conversa D (1- PY- Prog gerador gráfico de anúncio META - BLOG) para a A (BLOG - Execução de atividades)

Data: 13/12/2026. Ordem do dono via C: a D passa tudo para a A e depois será apagada pelo dono. Nada foi apagado. Não contém senhas.

## 1. Regras que valem (do dono)
- O dono determina com a C (BLOG - Planejamento e mentoria técnica); as conversas executam o acordado, SEM contestar e sem pedir novo "sim" (COMBINADOS_PERMANENTES.md nesta pasta). Travas do sistema continuam: senha do dono, apagar, dinheiro.
- Ao terminar cada atividade: mandar 1 linha à C (o que terminou, data/hora, resultado) e enviar o PDF de entrega ao dono como ANEXO.
- Só dado e fonte, sem achismo ("não sei" quando faltar dado). Leitura com menos de 7 dias de uma origem nova = MARCO ZERO, não tendência.
- Anúncio pago NUNCA mais; nada na conta Meta. 1 versão de cada relatório na pasta; as antigas vão para old_bkp (os programas já fazem isso). old_bkp antes de alterar programa.

## 2. Pendências e datas
| Data | Atividade | Como |
|---|---|---|
| seg 14/12 20:35 | Leitura 3 do rastreador (3 semanas de orgânico); base para decidir continuar/reduzir | Programa LEITURA_RASTREADOR_ORGANICO.py (seção 3). Incluir na conclusão os números do Pinterest (seção 5) — os 10 Pins foram publicados em 11/12, então Pinterest é MARCO ZERO |
| ter 15/12 até 12h | 2 pares de produtos da MESMA categoria com mais cliques → C (página de comparação T2) | Rodar de novo MAPA_CLIQUES_PRODUTO.py e escolher. No mapa de 11/12 o grupo com mais cliques foi creatina/esporte (Creatina Dux Creapure 300g, Creatina Gummy YouMint, Whey Bodybuilders 2 kg, "Comparativo rápido" da /creatina-goma-ou-po/ com 2). Números pequenos: dizer isso à C |
| qua 16/12 20:00 | Comparar as leituras com a linha de base e propor 3 faixas de meta (mínimo / meta / ousada), em PDF | Usar os CSVs LEITURA_ORGANICO_* (o atual + old_bkp) e a linha de base |
| sex 18/12 20:35 | Leitura final (com Pinterest) | Mesmo programa da leitura |
| sex 18/12 até 16h | Antes x depois dos cliques por página das páginas com título trocado em 08/12 (semana 01–07/12 x 09–15/12) → C | Filtrar os acessos por "pagina" e tipo=clique nas duas semanas, com as mesmas exclusões; quais páginas tiveram título trocado: perguntar/consultar a C (T1 de 08/12) |
| seg 21/12 20:00 | Insumos para o fechamento da fase 0 → C | Números consolidados: leituras, mapa por produto, fechamento do anúncio (R$ 105,04 gastos no total, 0 venda provada) |
| toda segunda | 1 linha à C: fez / pendente / precisa do dono | — |

## 3. Programas (pasta D:\Projeto_Blog_Comprenolink\Programas_Diversos_Py)
- **LEITURA_RASTREADOR_ORGANICO.py** — leitura do orgânico.
  `python -X utf8 "D:\Projeto_Blog_Comprenolink\Programas_Diversos_Py\LEITURA_RASTREADOR_ORGANICO.py" --titulo "Leitura 3"`
  (`--sem-baixar` reaproveita o último CSV). Saída: `0- Pendencias\4_Relatorio_Ativ_Claude_no_Blog\LEITURA_ORGANICO_DD_MM_AAAA_HHhMM.pdf/.csv`.
  Compara 7 dias x 7 anteriores x linha de base/dia x desde 29/11, por origem. Backup da versão anterior: `old_bkp\LEITURA_RASTREADOR_ORGANICO_07-12-2026-20h48.py`.
- **MAPA_CLIQUES_PRODUTO.py** (novo, 11/12) — cliques por produto e por página.
  `python -X utf8 "D:\Projeto_Blog_Comprenolink\Programas_Diversos_Py\MAPA_CLIQUES_PRODUTO.py" [--desde 2026-11-29] [--sem-baixar]`
  Saída: `4_Relatorio_Ativ_Claude_no_Blog\MAPA_CLIQUES_PRODUTO_*.pdf/.csv`. Usa as mesmas regras da leitura (importa o programa acima).
- **Download dos acessos** (usado pelos dois): `Relatorios_Diarios_Anuncios\programas_fontes_python\3_relatorio_acessos_anuncios.py` (baixar_dados + salvar_copia → `Relatorios_Diarios_Anuncios\dados_acessos\acessos_AAAAMMDD_HHMM.csv`).
- **Parados (não usar):** `gerar_relatorio_py_grafico_meta.py` (PDF diário de status, parado desde 29/11 por ordem do dono) e `GERA_GRAFICO_ANUNCIO_META.py` (anúncio pago, encerrado).

## 4. Dados de base e regras de cálculo
- CSV de acessos, separador `;`. Colunas: id; criado_em; tipo; visitante; sessao; pagina; origem; meio; campanha; conteudo; referencia; app; dispositivo; sistema; navegador; produto; link.
- `criado_em` está em UTC → Brasília = −3 h. `tipo`: visita ou clique (clique = saída para o Mercado Livre).
- **Exclusões:** campanhas pagas (bf_26_entrada, teste_11a13_11, meio paid/cpc/ppc); testes (campanha começando com teste_rastreio, origem "teste", referência 127.0.0.1).
- **Rajada (autorizado pelo dono via C, 07/12):** uma sessão com 4 ou mais cliques em 15 minutos conta só 1 clique. O PDF mostra os números bruto e descontado; os dados brutos não são apagados.
- **Origens, nesta ordem:**
  - Instagram (ManyChat), quando meio = manychat (o ManyChat está PAUSADO desde 07/12).
  - Pinterest.
  - Instagram (bio), quando meio = bio ou campanha = organico_reels.
  - Instagram/social sem etiqueta.
  - Facebook.
  - Google/busca.
  - Direto.
  - Outros.
- **Linha de base:** `4_Relatorio_Ativ_Claude_no_Blog\LINHA_BASE_ORGANICO_16_28_11.csv` (13 dias, 16 a 28/11, sem anúncio e sem teste) = 2,0 cliques/dia no total.
- **Leituras feitas (descontado):**

  | Data | Visitas em 7 dias | Cliques em 7 dias | Desde 29/11 |
  |---|---|---|---|
  | 30/11 (marco zero) | 63 | 8 | 1 clique |
  | 03/12 (marco zero) | 40 | 4 | 2 cliques |
  | 07/12 | 20 | 4 (brutos 15; uma sessão fez 11 cliques às 20:27–20:40) | 5 cliques, ~0,6/dia (base 2,0/dia); tendência CAINDO |

- **Mapa por produto (11/12):** desde 29/11, 18 cliques descontados (30 brutos) em 14 produtos.
  - Escolha rápida do guia: 3.
  - Comparativo rápido (creatina): 2.
  - Halteres 5 kg (home): 2.
  - Os demais: 1 cada.
- **Pinterest:** números em `Relatorios_Diarios_Anuncios\dados_pinterest\pinterest_numeros.csv` (painel da C); 10 Pins publicados em 11/12.
- Clique não é venda: a venda aparece no ML Afiliados com atraso, e o pagamento sai em cerca de 60 dias.

## 5. Tarefas agendadas que apontam para a D (a redirecionar)
- **acionar-leitura-rastreador-14-12** (seg 14/12 20:35, ATIVA): manda mensagem para a D pedir a leitura 3. A D vai ser apagada, então **redirecionar para a A** ou trocar a tarefa pela execução direta do programa da seção 3. Até aqui o aviso dela nunca chegou na hora certo (ficou preso numa aprovação em 03/12 e 07/12).
- **Ainda não existe tarefa** para 15/12, 16/12, 18/12 e 21/12 da D. Criar na A, se o dono e a C quiserem.
- **Desligadas, não reativar:**
  - graficos-diarios-anuncio-meta, pixel-meta-evolucao-diaria e relatorio-atividades-manha (eram do anúncio pago).
  - fechamento-anuncio-28-11 e linha-confianca-blog-29-11 (já rodaram).
- **bfnatal-7-avaliacao-final-14-12** (seg 28/12 20:30, ATIVA): resumo final do anúncio pago, só leitura. Não sei de qual conversa é; conferir.

## 6. Memórias relevantes (pasta de memória do Claude)
- determinacao-plano-geral-virada-organico.md: agenda e regras das medições.
- feedback-ordem-c-executar-sem-questionar.md e feedback-aviso-final-sem-excecao.md: o dono determina com a C; executar sem contestar.
- combinado-c-pede-conversas-respondem.md.
- decisao-fechamento-anuncio-28-11.md: nunca mais anúncio pago.
- feedback-so-dado-sem-achismo-ajuste-com-estudo.md.

## 7. Pontos de atenção
- Os números ainda são pequenos (poucos cliques por semana). Não chamar de tendência o que é 1 ou 2 cliques de diferença.
- Antes de concluir uma leitura, olhar se apareceu nova rajada ou novo teste com outro nome. Se aparecer, o programa precisa ser ajustado (com old_bkp antes).
- O PDF de leitura vai ao dono como anexo, e o resumo à C em até 3 linhas, sempre citando o arquivo-fonte.
