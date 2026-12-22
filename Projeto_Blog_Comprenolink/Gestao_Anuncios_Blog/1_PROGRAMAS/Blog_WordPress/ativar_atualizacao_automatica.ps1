# Cria (ou recria) a tarefa do Agendador que roda atualizar_categorias_auto.py em dia útil, às 11h, 14h e 17h (dono, 22/12/2026).
# Rodar pelo atalho 6_ATIVAR_ATUALIZACAO_AUTOMATICA.bat (na raiz da Gestao_Anuncios_Blog).
$nome = "Atualizar categorias blog comprenolink"
$script = Join-Path $PSScriptRoot "atualizar_categorias_auto.py"
$py = (Get-Command pythonw.exe -ErrorAction SilentlyContinue).Source
if (-not $py) { $py = Join-Path (Split-Path (Get-Command python.exe).Source) "pythonw.exe" }
$acao = New-ScheduledTaskAction -Execute $py -Argument "-X utf8 `"$script`"" -WorkingDirectory $PSScriptRoot
$gatilho = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Monday,Tuesday,Wednesday,Thursday,Friday -At '11:00'
$gatilho.Repetition = (New-ScheduledTaskTrigger -Once -At '11:00' -RepetitionInterval (New-TimeSpan -Hours 3) -RepetitionDuration (New-TimeSpan -Hours 6 -Minutes 15)).Repetition
$cfg = New-ScheduledTaskSettingsSet -ExecutionTimeLimit (New-TimeSpan -Minutes 15) -MultipleInstances IgnoreNew
Register-ScheduledTask -TaskName $nome -Action $acao -Trigger $gatilho -Settings $cfg -Force `
  -Description "Atualiza categorias, Black Friday/Natal, Escolha rapida, Inicio e menu do comprenolink.net quando o guia muda. Log: 2_DADOS\Blog_WordPress\atualizar_categorias.log" | Out-Null
$hora = (Get-Date).Hour
if ($hora -ge 11 -and $hora -lt 18 -and (Get-Date).DayOfWeek -notin "Saturday","Sunday") { Start-ScheduledTask -TaskName $nome }
Write-Host "Tarefa '$nome' ativada: dia útil, 11h, 14h e 17h."
Write-Host "Python: $py"
