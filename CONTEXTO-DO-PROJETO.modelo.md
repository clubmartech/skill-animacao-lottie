# Contexto do projeto

Preencha uma vez por projeto e salve como `CONTEXTO-DO-PROJETO.md` na raiz (ou aponte `CONTEXTO_PROJETO` para
outro caminho). As skills leem só os campos de que precisam; campo vazio faz o agente perguntar na hora.
Não coloque senha, token nem dado pessoal de cliente aqui.

## marca
- `marca.nome`: Empresa Exemplo
- `marca.site`: https://exemplo.com
- `marca.descricao`: uma frase sobre o que a empresa faz e para quem
- `marca.tom_de_voz`: ex.: direto e próximo; técnico e sóbrio; divertido
- `marca.palavras_evitar`: termos que a marca não usa
- `marca.config_visual`: caminho do `marca.json` (paleta, fontes, logo)
- `marca.universos`: vozes que a marca usa, ex.: institucional (a empresa) e pessoal (o fundador ou porta-voz), com o tom de cada uma

## mercado
- `mercado.paises`: ex.: Brasil; Portugal; México; Estados Unidos
- `mercado.idioma`: ex.: pt-BR, pt-PT, es-MX, en-US
- `mercado.moeda`: ex.: BRL, EUR, MXN, USD
- `mercado.fuso`: ex.: America/Sao_Paulo, Europe/Lisbon
- `mercado.segmento`: ex.: educação, SaaS B2B, varejo, saúde
- `mercado.modelo`: B2B, B2C ou B2B2C
- `mercado.jurisdicao_privacidade`: ex.: LGPD, GDPR, CCPA/CPRA, nenhuma específica

## publico
- `publico.principal`: quem compra/usa, em uma frase
- `publico.dores`: 3 a 5 dores
- `publico.nivel`: iniciante, intermediário, avançado

## oferta
- `oferta.produtos`: lista curta com nome e para quem
- `oferta.preco_e_modelo`: assinatura, venda única, serviço, freemium…
- `oferta.plataforma_pagamento`: ex.: Stripe, Hotmart, Kajabi, Shopify, Mercado Pago
- `oferta.provas`: números e casos que podem ser citados, cada um com fonte

## canais
- `canais.ativos`: site, blog, e-mail, Instagram, LinkedIn, YouTube, WhatsApp, comunidade, mídia paga…
- `canais.cms`: ex.: WordPress, Webflow, Ghost, Shopify, site estático
- `canais.cms_conector`: nome do conector MCP ou API do CMS, se houver
- `canais.esp`: ferramenta de e-mail (ex.: Mailchimp, RD Station, Brevo, HubSpot)
- `canais.crm`: ex.: HubSpot, Pipedrive, Salesforce, planilha

## dados
- `dados.analytics`: ex.: GA4, Matomo, Plausible
- `dados.tag_manager`: ex.: Google Tag Manager, server-side
- `dados.metricas_norte`: 1 a 3 métricas que decidem
- `dados.padrao_utm`: link para o registro de campanhas, se houver

## operacao
- `operacao.automacao`: ex.: n8n, Make, Zapier
- `operacao.repositorio_ativos`: onde ficam imagens, vídeos, sons (ver `ATIVOS_DIR`)
- `operacao.aprovacao`: quem aprova antes de publicar
- `operacao.regras_do_projeto`: arquivo de regras/guardrails do projeto, se houver


## Campos específicos de algumas skills

Só preencha se usar a skill indicada. O `references/contexto-do-projeto.md` de cada uma explica o campo.


### ads

- `ads.conversao_instrumentada`: — usado por `google-ads-operacao`
- `ads.custo_aceitavel_por_cliente`: — usado por `google-ads-operacao`
- `ads.dados_de_palavras`: — usado por `google-ads-operacao`
- `ads.homonimos_negativos`: — usado por `google-ads-operacao`
- `ads.pagina_de_destino`: — usado por `google-ads-operacao`
- `ads.termos_do_negocio`: — usado por `google-ads-operacao`

### canais

- `canais.cms_caches`: — usado por `ferramentas-html`, `site-wordpress`
- `canais.cms_espelho_local`: — usado por `site-wordpress`
- `canais.cms_meta_fields`: — usado por `site-wordpress`
- `canais.cms_plugin_seo`: — usado por `site-wordpress`
- `canais.cms_ssh_host`: — usado por `site-wordpress`
- `canais.cms_tipos`: — usado por `site-wordpress`
- `canais.cms_wp_path`: — usado por `site-wordpress`
- `canais.ferramentas_prefixo`: — usado por `ferramentas-html`
- `canais.ferramentas_publicacao`: — usado por `ferramentas-html`
- `canais.ferramentas_repositorio`: — usado por `ferramentas-html`
- `canais.prefixo_css`: — usado por `redacao-editorial`

### conversacional

- `conversacional.canais_de_mensagem`: — usado por `marketing-conversacional`
- `conversacional.jobs_candidatos`: — usado por `marketing-conversacional`
- `conversacional.numero_e_provedor`: — usado por `marketing-conversacional`
- `conversacional.quem_atende`: — usado por `marketing-conversacional`
- `conversacional.registro_de_duvidas`: — usado por `marketing-conversacional`
- `conversacional.templates_de_automacao`: — usado por `marketing-conversacional`

### crm

- `crm.dominio_de_envio`: — usado por `crm-lifecycle`
- `crm.estado_atual`: — usado por `crm-lifecycle`
- `crm.estagios`: — usado por `crm-lifecycle`
- `crm.segmentos`: — usado por `crm-lifecycle`
- `crm.templates_de_automacao`: — usado por `crm-lifecycle`

### curso

- `curso.camadas`: — usado por `acervo-do-curso`
- `curso.carga_horaria`: — usado por `acervo-do-curso`
- `curso.dossies`: — usado por `acervo-do-curso`
- `curso.escopo_oficial`: — usado por `acervo-do-curso`
- `curso.estrutura`: — usado por `acervo-do-curso`
- `curso.indice_de_aulas`: — usado por `acervo-do-curso`
- `curso.nome`: — usado por `acervo-do-curso`
- `curso.transcricoes_dir`: — usado por `acervo-do-curso`

### dados

- `dados.conversao_instrumentada`: — usado por `dados-e-metricas`
- `dados.views_e_documentacao`: — usado por `dados-e-metricas`
- `dados.warehouse`: — usado por `dados-e-metricas`

### editorial

- `editorial.categorias`: — usado por `redacao-editorial`
- `editorial.exemplos_de_referencia`: — usado por `redacao-editorial`
- `editorial.formatos`: — usado por `redacao-editorial`
- `editorial.tipos_de_conteudo`: — usado por `redacao-editorial`
- `editorial.validador_config`: — usado por `redacao-editorial`

### governanca

- `governanca.banner_consentimento`: — usado por `governanca-e-privacidade`
- `governanca.base_legal_email`: — usado por `governanca-e-privacidade`
- `governanca.canal_do_titular`: — usado por `governanca-e-privacidade`
- `governanca.indice_de_autorizacoes_de_imagem`: — usado por `governanca-e-privacidade`
- `governanca.pendencias_de_segredo`: — usado por `governanca-e-privacidade`
- `governanca.prazo_retencao`: — usado por `governanca-e-privacidade`
- `governanca.registro_de_acessos`: — usado por `governanca-e-privacidade`
- `governanca.responsavel_privacidade`: — usado por `governanca-e-privacidade`

### ia

- `ia.acervo_de_prompts`: — usado por `ia-aplicada`
- `ia.fluxos_em_producao`: — usado por `ia-aplicada`
- `ia.material_de_direcao_criativa`: — usado por `ia-aplicada`
- `ia.orcamento_de_api`: — usado por `ia-aplicada`
- `ia.politica_de_disclosure`: — usado por `ia-aplicada`
- `ia.relatorios_de_referencia`: — usado por `ia-aplicada`

### marca

- `marca.autor_cargo`: — usado por `redacao-editorial`
- `marca.autor_nome`: — usado por `redacao-editorial`
- `marca.autor_perfil_social`: — usado por `redacao-editorial`
- `marca.autor_url`: — usado por `redacao-editorial`

### noticias

- `noticias.campo_fontes`: — usado por `noticias-automacao`
- `noticias.fontes`: — usado por `noticias-automacao`
- `noticias.impacto`: — usado por `noticias-automacao`
- `noticias.publicacao`: — usado por `noticias-automacao`
- `noticias.radar`: — usado por `noticias-automacao`
- `noticias.tamanho_palavras`: — usado por `noticias-automacao`
- `noticias.temas`: — usado por `noticias-automacao`

### oferta

- `oferta.restricoes_de_comunicacao`: — usado por `estilos-de-copywriting`

### operacao

- `operacao.agente_verificador`: — usado por `engenharia-de-loop`
- `operacao.areas_do_acervo`: — usado por `organizacao-do-acervo`
- `operacao.catalogo_de_skills`: — usado por `roteador-de-skills`
- `operacao.dns_provedor`: — usado por `infra-web`
- `operacao.dominio`: — usado por `infra-web`
- `operacao.email_provedor`: — usado por `infra-web`
- `operacao.gerenciador_segredos`: — usado por `automacoes-integracoes`, `organizacao-do-acervo`
- `operacao.hospedagem`: — usado por `infra-web`
- `operacao.indice_raiz`: — usado por `organizacao-do-acervo`
- `operacao.loops_registro`: — usado por `engenharia-de-loop`
- `operacao.loops_regra`: — usado por `engenharia-de-loop`
- `operacao.loops_script`: — usado por `engenharia-de-loop`
- `operacao.plugin_mcp_destino`: — usado por `plugin-mcp-wordpress`
- `operacao.plugin_mcp_prefixo`: — usado por `plugin-mcp-wordpress`
- `operacao.plugin_mcp_repositorio`: — usado por `plugin-mcp-wordpress`
- `operacao.plugin_mcp_suite`: — usado por `plugin-mcp-wordpress`
- `operacao.polo_de_codigo`: — usado por `organizacao-do-acervo`
- `operacao.propostas`: — usado por `negocio-loop`
- `operacao.registro_decisoes_ia`: — usado por `skills-e-agentes`
- `operacao.registro_negocio`: — usado por `negocio-loop`
- `operacao.repositorio_templates`: — usado por `automacoes-integracoes`
- `operacao.runtimes`: — usado por `skills-e-agentes`
- `operacao.sinais`: — usado por `negocio-loop`
- `operacao.skills_catalogo`: — usado por `skills-e-agentes`
- `operacao.skills_fonte`: — usado por `skills-e-agentes`
- `operacao.skills_instalador`: — usado por `skills-e-agentes`
- `operacao.skills_verificador`: — usado por `skills-e-agentes`
- `operacao.validador_skills`: — usado por `negocio-loop`
- `operacao.waf_cdn`: — usado por `infra-web`

### operacoes

- `operacoes.local_de_atas_e_pendencias`: — usado por `operacoes-marketing`
- `operacoes.local_dos_sops`: — usado por `operacoes-marketing`
- `operacoes.playbook_de_referencia`: — usado por `operacoes-marketing`
- `operacoes.tamanho_da_equipe`: — usado por `operacoes-marketing`

### pesquisa

- `pesquisa.acervo_proprio`: — usado por `pesquisa-de-mercado`
- `pesquisa.cobertura_do_material`: — usado por `sintese-de-pesquisa`
- `pesquisa.destino_do_material_novo`: — usado por `sintese-de-pesquisa`
- `pesquisa.estado_da_pesquisa`: — usado por `pesquisa-de-mercado`
- `pesquisa.fatos_ja_consolidados`: — usado por `sintese-de-pesquisa`
- `pesquisa.fontes_publicas_do_pais`: — usado por `pesquisa-de-mercado`
- `pesquisa.material_qualitativo`: — usado por `sintese-de-pesquisa`
- `pesquisa.relatorios_coletados`: — usado por `pesquisa-de-mercado`
- `pesquisa.vias_de_leitura`: — usado por `sintese-de-pesquisa`

### receita

- `receita.custo_de_entrega`: — usado por `arquitetura-de-receita`
- `receita.fontes_da_conta`: — usado por `arquitetura-de-receita`
- `receita.regime_tributario`: — usado por `arquitetura-de-receita`
- `receita.taxa_de_refund`: — usado por `arquitetura-de-receita`
- `receita.taxas_e_comissoes`: — usado por `arquitetura-de-receita`

### seo

- `seo.console_de_busca`: — usado por `seo-e-geo`
- `seo.diagnostico_de_referencia`: — usado por `seo-e-geo`
- `seo.llms_txt`: — usado por `seo-e-geo`
- `seo.mapa_de_palavras`: — usado por `seo-e-geo`
- `seo.plugin`: — usado por `seo-e-geo`
- `seo.politica_crawlers_ia`: — usado por `seo-e-geo`
- `seo.suites`: — usado por `seo-e-geo`

### stack

- `stack.base_de_vendors`: — usado por `stack-martech`
- `stack.camadas`: — usado por `stack-martech`
- `stack.lacunas_conhecidas`: — usado por `stack-martech`
- `stack.orcamento_mensal`: — usado por `stack-martech`
- `stack.relatorios_de_mercado`: — usado por `stack-martech`
- `stack.templates_de_automacao`: — usado por `stack-martech`

### utm

- `utm.dominios_proprios`: — usado por `padrao-de-utm`
- `utm.gerador`: — usado por `padrao-de-utm`
- `utm.plataformas_com_custo_importado`: — usado por `padrao-de-utm`
- `utm.registro_de_campanhas`: — usado por `padrao-de-utm`
- `utm.taxonomia_de_origens`: — usado por `padrao-de-utm`

### vendas

- `vendas.local_do_registro`: — usado por `processo-de-vendas`
- `vendas.modo_por_produto`: — usado por `processo-de-vendas`
- `vendas.motivos_de_perda`: — usado por `processo-de-vendas`
- `vendas.quem_vende`: — usado por `processo-de-vendas`
