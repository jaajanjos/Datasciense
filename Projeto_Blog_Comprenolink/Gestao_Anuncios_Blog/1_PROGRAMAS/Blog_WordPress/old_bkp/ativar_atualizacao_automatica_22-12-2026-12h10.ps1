# Cria (ou recria) a tarefa do Agendador que roda atualizar_categorias_auto.py a cada 3 horas, somente entre 06h e 17h, para terminar antes das 18h (dono, 22/12/2026).
# Rodar pelo atalho 6_ATIVAR_ATUALIZACAO_AUTOMATICA.bat (na raiz da Gestao_Anuncios_Blog).
$nome = "Atualizar categorias blog comprenolink"
$script = Join-Path $PSScriptRoot "atualizar_categorias_auto.py"
$py = (Get-Command pythonw.exe -ErrorAction SilentlyContinue).Source
if (-not $py) { $py = Join-Path (Split-Path (Get-Command python.exe).Source) "pythonw.exe" }
$acao = New-ScheduledTaskAction -Execute $py -Argument "-X utf8 `"$script`"" -WorkingDirectory $PSScriptRoot
$gatilho = New-ScheduledTaskTrigger -Daily -At '06:00'
$gatilho.Repetition = (New-ScheduledTaskTrigger -Once -At '06:00' -RepetitionInterval (New-TimeSpan -Hours 3) -RepetitionDuration (New-TimeSpan -Hours 9 -Minutes 15)).Repetition
$ultima = New-ScheduledTaskTrigger -Daily -At '17:00'
$cfg = New-ScheduledTaskSettingsSet -ExecutionTimeLimit (New-TimeSpan -Minutes 15) -MultipleInstances IgnoreNew
Register-ScheduledTask -TaskName $nome -Action $acao -Trigger @($gatilho, $ultima) -Settings $cfg -Force `
  -Description "Atualiza categorias, Black Friday/Natal, Escolha rapida, Inicio e menu do comprenolink.net quando o guia muda. Log: 2_DADOS\Blog_WordPress\atualizar_categorias.log" | Out-Null
$hora = (Get-Date).Hour
if ($hora -ge 6 -and $hora -lt 18) { Start-ScheduledTask -TaskName $nome }
Write-Host "Tarefa '$nome' ativada: 06h, 09h, 12h, 15h e 17h."
Write-Host "Python: $py"
