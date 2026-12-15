# PASSAGEM: conversa B (BLOG - Ajustes Instagram) para A (BLOG - Execução de atividades)
Escrita em 13/12/2026 (tarde). Pedido do dono, via C. Sem senhas. Nada foi apagado.

## 1. PENDÊNCIAS E DATAS
| Quando | O quê | Estado |
|---|---|---|
| Agora | Reel item 202 (Forma de Bolo e Pudim Tramontina 24 cm): publicar IG + Página | **NÃO publicado.** O sistema bloqueou o "Compartilhar"; precisa do "sim" escrito do dono na conversa que for publicar. Arquivos: `REELS_NOVO_BLOG\18_NOVO_13-12\item202_forma_de_bolo_e_pudim_tr\` (reels.mp4, reels_capa.jpg, 2_LEGENDA_REELS.txt). O rascunho aberto na tela do Meta se perde ao fechar a aba: refazer pelo passo da seção 4. |
| 14/12 10:00 | Apagar o Reel duplicado "Cobertor ... Aconchego" (11/12 11:33) da Página | Tarefa agendada `apagar-cobertor-aconchego-facebook` (independe desta conversa). Em 11/12 o Meta recusou: "Permissão insuficiente"; não é anúncio. facebook.com pede login (só o dono digita). |
| 14/12 | Atividades semanais do Plano Geral (e a de 16/12) | Conferir no Plano Geral PDF mais recente (só a C gera). |
| Até 26/12 | Reels agendados saem sozinhos | Ver seção 2. |
| 18/12 13:30 | Vaga na Página (Espelho) | Deixada vazia de propósito: o Espelho já está publicado (11/12 11:31) e o dono mandou "nada duplicado". |

## 2. FILA DE REELS (conferida no Meta em 13/12 ~15h)
- Instagram: **26 agendados**, 14/12 a 26/12, 13:30 e 20:00.
- Página Facebook: **25 agendados** (mesmos horários, menos 18/12 13:30). Rascunhos: nenhum.
- 13/12: o das 13:30 saiu no horário; o das 20h (Panos de Prato) foi publicado antecipado (IG 14:57, FB 14:58).
- Lista item/dia e origem dos vídeos: `REELS_NOVO_BLOG\fila_facebook_11-12.txt`; pastas `14_AZUL_08-12\agendados_14_a_26-12\` e `16_20H_11-12_e_14-12\`.
- Histórico: `Divugação_WhastsApp_Instagram\Registro_sync_Reels_Pagina_Facebook.txt` (registrar tudo lá).
- Há 213 itens no guia e 125 sem número em nenhum Reel gerado (13/12): boa reserva para Reels novos.

## 3. REGRAS
- Modelo AZUL e amarelo (o claro/branco foi recusado). Os escuros antigos de novembro não são "atuais".
- Sem preço; sem "mais vendido/melhor/líder/oferta do mês/garantido"; sem "Mercado Livre" como botão no vídeo.
- Sem hashtag; a legenda termina só em `comprenolink.net`. "Comente BLOG" só no Reel da JBL Boombox 4.
- **Nada duplicado** (ordem de 11/12). Nunca anúncio pago/Boost. WhatsApp só com venda comprovada.
- Antes de alterar arquivo: cópia em `old_bkp\`. Arquivos só dentro do projeto; nada na raiz C:\Users\SVR_RYZEN_JAA.
- O que a C manda se executa (ordem do dono); 1 linha à C ao terminar. Responder em PT-BR, curto, com "Uso estimado". Parar em 80% do uso semanal.

## 4. COMO GERAR E PUBLICAR/AGENDAR
Base: `D:\Projeto_Blog_Comprenolink\Planejamentos\Andamento\Divugação_WhastsApp_Instagram`
1. Gerar: `python -X utf8 _fonte\gerar_reels_novo.py <subpasta> <nº do item do guia>` (grava em `REELS_NOVO_BLOG\<subpasta>\itemN_...`; lê o guia no blog, precisa de internet). Correção de texto por item: dicionário `FICHA_FIXA` no script (cópia em `_fonte\old_bkp` antes).
2. Abrir a capa e a legenda e conferir (contradições já apareceram na ficha, ex.: duas cores).
3. Meta Business Suite pelo Claude in Chrome. asset_id=1513180338537201, business_id=1051216694445769.
   - Criar: `https://business.facebook.com/latest/reels_composer?asset_id=...&business_id=...`
   - "Publicar em": marcar Página Comprenolink e/ou blogcomprenolink (o padrão vem só Instagram).
   - Upload: antes de "Adicionar vídeo", por JavaScript fazer o input de arquivo aparecer (patch de `HTMLInputElement.prototype.click`), achar com `find` e usar `file_upload` (mp4 e o .txt da legenda em um input extra).
   - Legenda: texto depois da linha `====`, colado com evento de colar (ClipboardEvent); conferir se ficou igual.
   - Próximo, Próximo; depois "Compartilhar agora" ou "Agenda". Agendando: digitar data "Dec N, 2026" + Enter, clicar o dia no calendário, hora e minuto, e **conferir data/hora antes de clicar Agenda**.
4. Publicar um agendado agora: aba Agendado, abrir a linha (painel "Detalhes da postagem"), "Publicar agora" > "Publicar". IG e FB são linhas separadas.
5. Listas carregam aos poucos: rolar até o fim antes de contar. Conferir sempre em Agendado/Publicado/Rascunhos.
6. Excluir: menu "..." > Gerenciar postagem > Excluir postagem; esperar terminar antes de navegar.

**O que o sistema bloqueia / exige o dono:**
- Exclusão pedida só por mensagem de outra conversa: bloqueada; o "sim" tem de ser digitado pelo dono na conversa.
- Publicar Reel novo em 13/12 com ordem só repassada pela C: bloqueado no clique "Compartilhar". Não contornar; pedir o "sim".
- Senhas e logins: só o dono. Anúncios pagos: não mexer.

## 5. KIT SOCIAL (mesma pasta base)
`00_LEIA-ME_COMECE_AQUI.txt`, `01_GUIA_COMPLETO_DIVULGACAO.pdf`, `02_CHECKLISTS_IMPRIMIVEIS.pdf`, `03_TEXTOS_PRONTOS_PARA_COPIAR.txt`, `04_CALENDARIO_POSTS_NOV_DEZ.xlsx`, `05_LINKS_RASTREAVEIS.txt`, `06_CATALOGO_WHATSAPP\`, `07_PACOTE_DO_DIA\`, `08_PASSO_A_PASSO_WHATSAPP_NO_CELULAR.pdf`, `09_LOGO\`, `10_POST_BOAS_VINDAS\`, `11_INSTAGRAM_RESPOSTAS_SALVAS.txt`. Scripts em `_fonte\` (gerar_divulgacao, gerar_logo, gerar_artes_catalogo, gerar_calendario_instagram, gerar_reels*).

## 6. LEMBRETES E TAREFAS QUE DEPENDEM DESTA CONVERSA
- CronCreate `4b0c8e5b` (14/12 09:07, só desta sessão; **some** quando a conversa for apagada). Manda abrir com "MUDANÇA DE ESTRATÉGIA" sobre o fim do anúncio em 22/12. **Está desatualizado** (anúncio encerrado em 28/11, sem novos anúncios). Sugestão: não recriar.
- Tarefa ativa `orquestracao-relatorio-geral-segunda` (segunda 21:00) cita a sessão desta conversa (a9d14137): **atualizar o texto dela** para tirar a B e apontar para A.
- Desligadas que citavam a B (sem ação): acionar-a-b-conferencias-02-12, manychat-gratis-04-12, fechamento-dia-plano-geral-03-12, biziva-*, conferir-webcam-pagina-25-11.
- Outras tarefas ativas do blog (não dependem da B): apagar-cobertor-aconchego-facebook (14/12 10h), tecnicas-blog-tarde-1615, lembrete-reels-facebook-11h (dias úteis 11h; hoje os Reels já saem nos dois pelos agendados), bloco-videos-atualizar-14-12, melhorias-avaliacao-antes-depois-14-12, acionar-leitura-rastreador-14-12, conferir-t2-comparacao-17-12, melhorias-decisao-expansao-22-12, bfnatal-7 (28/12), artes-janeiro-2027-replanejar.

## 7. MEMÓRIAS RELEVANTES (`C:\Users\SVR_RYZEN_JAA\.claude\projects\C--Users-SVR-RYZEN-JAA\memory\`, valem para todas as conversas)
feedback-ordem-c-executar-sem-questionar, combinado-c-pede-conversas-respondem, feedback-aviso-final-sem-excecao, feedback-reels-azul-amarelo, feedback-hashtags-so-comprenolink, politica-sem-preco-blog, feedback-anuncios-fortes-e-quadros-organicos, sync-reels-instagram-facebook-pagina, instagram-agendamento-upload, troca-reels-08-13-12, feedback-simular-antes-de-publicar, regra-old-bkp, feedback-arquivos-so-no-projeto, feedback-nao-gravar-na-raiz-c.
Regras permanentes: `0- Pendencias\1_Pendencias\COMBINADOS_PERMANENTES.md`.

## 8. PONTOS DE ATENÇÃO
- Cobertor continua duplicado na Página até apagar o Aconchego (Cerejas é o que fica).
- Não abri o vídeo antigo do Aconchego para ver se tem "Poá" (só a legenda, sem "Poá").
- A pasta do cobertor antigo com "Poá" continua no disco (`14_AZUL_08-12\agendados_08_a_13-12\05_item38_...`): não reutilizar.
- A memória "simular antes de publicar" vale para material novo de modelo/layout; o item 202 usa o modelo já aprovado.

## 9. "SIM" DO DONO AINDA AGUARDADO
- **Um só:** publicar o Reel item 202 (Forma de Bolo) no Instagram e na Página. Sem o "sim" escrito, não publicar.
- **Cobertor Aconchego:** já autorizado pelo dono nesta conversa (11/12: apagar pelo Gerenciador e depois agendar para 14/12 10h). Não falta "sim"; falta o Meta aceitar (ou o dono apagar logado no Facebook).

## 10. ROTINAS
- Dia útil 11h15/16h15: `tecnicas-blog-tarde-1615`; dia útil 11h: `lembrete-reels-facebook-11h`; segunda 21h: `orquestracao-relatorio-geral-segunda` (corrigir a referência à B).
- A B não tem outra rotina própria: os Reels até 26/12 saem sozinhos pelos agendados.

## 11. O QUE NÃO REPETIR
- Não recriar o Reel do Espelho em 18/12 na Página (apagado por ordem "nada duplicado").
- Não carregar de novo na Página os Reels já publicados ou agendados (carga total feita em 11/12).
- Não republicar o Panos de Prato (13/12, já saiu nos dois).
- Não recriar o cron 4b0c8e5b (fala do anúncio pago, já encerrado).
- Não reutilizar o cobertor antigo "Poá" nem os modelos claro/escuro.
- Não mexer nos anúncios do Gerenciador (bf_26_entrada_v1, teste_11a13_11_anuncio).
