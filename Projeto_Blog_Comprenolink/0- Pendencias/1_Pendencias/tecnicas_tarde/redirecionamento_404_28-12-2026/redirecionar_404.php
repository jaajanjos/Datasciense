// Comprenolink: redireciona (301) os endereços antigos que viraram rascunho. Ativado em 28/12 com o ok do dono.
// Só age quando a página responde 404: se um artigo for republicado, o redirecionamento dele para sozinho.
// Para desfazer: desativar este snippet.
add_action('template_redirect', function () {
    if (!is_404()) {
        return;
    }
    $mapa = array(
        'creatina-goma-ou-po'                       => 'creatina-creapure-ou-monohidratada',
        'whey-ou-creatina'                          => 'esporte-e-fitness',
        'halteres-ou-barra-fixa-de-porta'           => 'esporte-e-fitness',
        'copo-termico-ou-garrafa-termica'           => 'esporte-e-fitness',
        'monitor-24-ou-27-polegadas'                => 'tecnologia-e-informatica',
        'tablet-ou-notebook-para-estudar'           => 'tecnologia-e-informatica',
        'smart-tv-32-lg-ou-philco'                  => 'audio-e-tv',
        'caixa-de-som-jbl-boombox-4-ou-go-5'        => 'audio-e-tv',
        'fones-bluetooth'                           => 'audio-e-tv',
        'air-fryer-ou-grill-eletrico'               => 'casa-e-eletrodomesticos',
        'cafeteira-de-capsulas-ou-chaleira-eletrica' => 'casa-e-eletrodomesticos',
        'liquidificador-ou-mini-mixer'              => 'casa-e-eletrodomesticos',
        'ventilador-de-mesa-40-cm-como-escolher'    => 'casa-e-eletrodomesticos',
        'potes-plastico-ou-vidro-qual-escolher'     => 'casa-e-eletrodomesticos',
        '3-utilidades-de-cozinha-para-o-dia-a-dia'  => 'casa-e-eletrodomesticos',
        'achados-selecionados'                      => 'melhores-produtos-mercado-livre-2026',
    );
    $caminho = trim((string) wp_parse_url(isset($_SERVER['REQUEST_URI']) ? $_SERVER['REQUEST_URI'] : '', PHP_URL_PATH), '/');
    if (isset($mapa[$caminho])) {
        wp_safe_redirect(home_url('/' . $mapa[$caminho] . '/'), 301);
        exit;
    }
}, 1);
