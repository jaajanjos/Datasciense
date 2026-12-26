# Guia da conversa BLOG - Execução (definido pelo dono em 23/12/2026)

## Papéis
| Papel | Quem |
|---|---|
| Gerenciamento geral (decide e aprova) | José Antônio |
| Supervisão técnica | Conversa "BLOG - Planejamento e mentoria técnica" |
| Execução | Conversa "BLOG - Execução" |

## O que executar
As atividades e horários do PDF mais recente `0- Pendencias\1_Pendencias\PLANO_GERAL_BLOG_*.pdf` (gerador: `Programas_Diversos_Py\gerar_plano_geral.py`). Só o que está lá.

## Regras que valem
- Dias úteis, a partir das 11h; nada depois das 18h (de 2027 em diante, terminar até 17h ou rodar sozinho). Sem atividade em 24/12, 25/12, 31/12, 01/01 e fins de semana.
- Publicar conteúdo novo (páginas, Stories) só depois do "pode" do dono, com prévia antes.
- Apagar qualquer coisa só com o "sim" escrito do dono.
- Senhas, logins, "Autorizar", termos e gastos são só do dono. Nunca "Turbinar"/anúncio pago.
- Cópia em `old_bkp` antes de alterar arquivo. Não rodar `sync_onedrive.bat` sem o sim do dono.
- Sem preço, sem "melhor/mais vendido/líder/garantido"; legenda termina só em comprenolink.net, sem hashtag; aviso de afiliado.
- Se a Meta recusar ou o envio parar, interromper e avisar; não insistir.
- Ao concluir: tirar o item do gerador, registrar em `Arqs_MD\HISTORICO_CONCLUIDO.md` e gerar o PDF (só o que será feito).
- Ao terminar, avisar a supervisão técnica: o que fez, como conferiu e o que ficou.

## Plano SMART
Texto completo aprovado: `Arqs_MD\PLANO_SMART_MINIMO_SEGURO_23-12-2026.md`.

## Reels do Facebook (60 que faltam, números 048 a 108, sem o 086)
- Pasta `Planejamentos\Andamento\Divugação_WhastsApp_Instagram\REELS_108`.
- Vídeos e legendas prontos em `videos_facebook\` (`legendas_facebook.json` tem as 108 legendas). Controle: `publicados_facebook_com_som.json`.
- Onde: Meta Business Suite, "upload em massa" (`latest/bulk_upload_composer?asset_id=1513180338537201&business_id=1051216694445769`), somente a Página Comprenolink, Chrome do dono.
- Grupos de 12, um por dia, de 04/01 a 08/01. Envio de até 6 arquivos por vez (limite de 10 MB).
- Antes de confirmar: progresso em 100% (se ficar em 0%, parar), legenda conferida, todas as linhas em "Agenda" com a data certa. Cuidado: se o calendário não virar para janeiro, o vídeo fica marcado para o próprio dia.
- Depois: conferir a contagem na aba "Agendado".

## Aprovação para começar (dono, 23/12/2026)
A supervisão técnica envia "começar" como aprovação formal do dono para INICIAR as atividades do Plano Geral (tarefa automática `comecar-execucao-11h`, dia útil 11h). Publicar conteúdo novo continua pedindo o "pode" dele sobre a prévia; apagar pede o "sim" escrito.


## Comunicação de status (ordem do dono, 23/12/2026, acordada e registrada)
- Ao terminar cada atividade, avisar o dono de forma evidente: o que foi EXECUTADO e como foi conferido.
- O que NÃO foi executado aparece sempre, com o motivo, proposta de replanejamento e a data mais próxima possível para executar.
- Valem as regras de dia e horário e as aprovações ("pode" para publicar, "sim" escrito para apagar).
- No Plano Geral, o replanejamento fica na seção "REPLANEJAMENTO", em destaque AMARELO (lista `REPL` do gerador); ao executar, tirar da lista.

## Troca de anúncio
Troca de anúncio pausado/inativo (dono, 24/12): menu opções 1 e 6 substituem e publicam no guia do blog sem 'pode' prévio; o dono valida depois pelo histórico (H). É a única exceção à regra de publicar com 'pode'.

## Painel: quadro Facebook e Instagram (24/12/2026)
- É a 1ª página do PDF do painel: últimos 30 dias, um dia por linha, hoje em cima, com total. Sai sozinho sempre que o painel é montado.
- Visitas = páginas vistas; visitantes = aparelho/navegador; cliques = para o Mercado Livre; horário de Brasília; testes fora. Inclui o tráfego do anúncio pago de novembro e os acessos do próprio dono.
- O painel baixa os acessos do blog na hora (só leitura). Sem internet, usa a última cópia.
- O relatório HTML (3_relatorio_acessos_anuncios.py) também passou a mostrar o horário de Brasília. Os .exe antigos não foram recompilados.

## IMPRESCINDÍVEL: mudou o anúncio, muda tudo (regra do dono, 26/12)

Toda mudança de anúncio, por qualquer motivo, obriga de imediato:

1. Gerar o anúncio novo (vídeo e legenda).
2. Trocar e ajustar o blog (guia, /viu-no-video/, categorias).
3. Trocar e ajustar o Instagram.
4. Trocar e ajustar o Facebook (publicados e agendados).

Terminar só com os quatro conferidos na tela. Publicar post novo e excluir post antigo: preparar tudo e pedir o "pode" do dono numa pergunta só.

5. EXCLUIR o anúncio antigo e conferir na tela que saiu (acréscimo do dono, 26/12).

Autorização do dono (26/12): excluir o anúncio antigo está autorizado como regra e tem que ser efetuado, só para o post do anúncio substituído, depois de o novo estar publicado (ou agendado) e conferido. Informar depois o que foi excluído.

Para excluir Reel publicado no Facebook: usar o Chrome preto ("Browser 1" no Claude in Chrome); no outro a Meta recusa por permissão.
