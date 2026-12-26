"""
Manual de WIQON Shield en portugués (PDF) y paquete de la demo para Brasil (descargas/wiqon-shield-demo-pt.zip).

El EA (WIQON_Shield.ex5) se toma tal cual del zip actual. En Brasil solo se ofrece la demo: el manual no invita a
pedir la clave de cuenta real, sino a la lista de espera. Si la venta abre, cambiar la sección 3 y la primera pregunta.
Uso:  python scripts/construir_manual_shield.py      (necesita Playwright; no corre en GitHub Actions)
"""
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ZIP = RAIZ / "descargas" / "wiqon-shield-demo-pt.zip"

CSS = """
@page { size: A4; margin: 15mm 18mm 16mm }
* { box-sizing: border-box }
body { font: 400 10.2pt/1.48 Geist, "Segoe UI", sans-serif; color: #1c2940; margin: 0 }
h1, h2 { font-family: Archivo, "Segoe UI", sans-serif; font-weight: 600; color: #0a1836; letter-spacing: -.015em }
h1 { font-size: 27pt; line-height: 1.08; margin: 0 0 6pt }
.sub { font-size: 12pt; color: #0b4fd6; margin: 0 0 3pt } .lema { color: #55637e; margin: 0 0 14pt }
h2 { font-size: 15pt; margin: 17pt 0 5pt; break-after: avoid }
p { margin: 0 0 7pt } ul, ol { margin: 0 0 8pt; padding-left: 17pt } li { margin-bottom: 3pt; break-inside: avoid } li::marker { color: #0b4fd6; font-weight: 600 }
b { color: #0a1836; font-weight: 600 }
.aviso { background: #eef2f8; border-radius: 6pt; padding: 10pt 12pt; margin: 8pt 0 10pt; break-inside: avoid } .aviso p:last-child { margin: 0 }
table { width: 100%; border-collapse: collapse; margin: 6pt 0 10pt; font-size: 9.8pt; break-inside: avoid }
th { text-align: left; font-weight: 600; color: #55637e; padding: 5pt 8pt 5pt 0; border-bottom: 1.2pt solid #0a1836 }
td { padding: 5.5pt 8pt 5.5pt 0; border-bottom: .6pt solid #cfd8e6; vertical-align: top; font-variant-numeric: tabular-nums }
tr.d td { color: #0a1836; font-weight: 600 }
code { font: 500 9.2pt "JetBrains Mono", Consolas, monospace; background: #eef2f8; border-radius: 3pt; padding: 1pt 4pt }
.q { break-inside: avoid } a { color: #0b4fd6 }
.fin { margin-top: 16pt; padding-top: 9pt; border-top: .6pt solid #cfd8e6; font-size: 9.4pt; color: #55637e }
"""

HTML = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>WIQON Shield: manual de uso</title>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@112,600&family=Geist:wght@400;600&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<h1>WIQON Shield</h1><p class="sub">Manual de uso em conta demo · Versão 1.00</p><p class="lema">Gestão de risco automática para o seu Bitcoin no MetaTrader 5. Documentar, não prometer.</p>
<div class="aviso"><p><b>Antes de começar:</b> este software é uma ferramenta educacional e de pesquisa. Não é recomendação de investimento nem garante resultados. Operar alavancado pode fazer você perder mais do que investiu. Use em uma <b>conta demo</b>.</p></div>

<h2>1. O que ele faz</h2>
<p>O WIQON Shield mantém você <b>dentro do Bitcoin quando ele sobe</b> e <b>tira você quando a tendência quebra</b>, para não pegar as quedas inteiras. Aplica uma regra simples e verificável, a mesma que a WIQON pesquisou com anos de dados e publica em <a href="https://github.com/wiqon">github.com/wiqon</a>:</p>
<ul><li>Se o último fechamento estiver <b>acima</b> da média móvel de 100 períodos, compra.</li><li>Se o último fechamento estiver <b>abaixo</b>, fecha a posição e fica de fora.</li><li>Decide <b>só quando um candle fecha</b> (por padrão, o candle diário). Durante o dia não faz nada: ignora o ruído.</li></ul>
<p>Opera <b>só comprado</b> (não vende a descoberto) e mantém <b>uma única posição</b> por ativo.</p>

<h2>2. Resultados do teste</h2>
<p>Testamos o EA no <b>Testador de Estratégias do MT5</b> com uma corretora real (conta demo da Exness, ativo BTCUSDm, com <b>os spreads e swaps dela</b>), com 10.000 USD iniciais, de <b>23/03/2022 a 25/09/2026</b>:</p>
<table><tr><th>Mesma janela (2022 a 2026)</th><th>Resultado</th><th>Queda máxima</th></tr><tr class="d"><td>WIQON Shield (CFD, com custos da corretora)</td><td>x2,02</td><td>39%</td></tr><tr><td>Comprar e segurar BTC</td><td>x1,96</td><td>67%</td></tr><tr><td>A mesma regra em BTC spot (sem swaps)</td><td>x2,67</td><td>37%</td></tr></table>
<p><b>Como ler:</b></p>
<ul><li>Ganhou <b>o mesmo que segurar</b>, mas com <b>quase metade da queda</b>. Esse é o valor dele: <b>proteger</b>, não ganhar mais.</li>
<li>Em 33 operações, só 21% foram vencedoras. É normal em seguimento de tendência: poucas altas grandes pagam muitas saídas pequenas. Para cada dólar perdido, ganhou 1,92.</li>
<li>É <b>um único teste</b>, com um ativo e um período. 33 operações são poucas para tirar conclusões firmes.</li>
<li>Os <b>swaps</b> (custo diário de manter um CFD) levaram cerca de <b>um terço</b> do ganho. Se a sua corretora oferece cripto <b>sem swap</b>, melhor. Teste sempre com os custos da <b>sua</b> corretora.</li>
<li>Backtest não garante o futuro. Em mercados que sobem sem parar, rende <b>menos</b> que comprar e segurar.</li></ul>

<h2>3. Licença</h2>
<table><tr><th>Tipo de conta</th><th>Situação no Brasil</th></tr><tr class="d"><td>Demo</td><td>Uso livre e grátis, sem chave e sem limite de tempo</td></tr><tr><td>Real</td><td>Ainda não está à venda no Brasil</td></tr></table>
<p>Se quiser ser avisado quando a licença para conta real abrir no Brasil, entre na <b>lista de espera</b>: <a href="https://wiqonlab.com/br/shield/#lista">wiqonlab.com/br/shield</a>. Entrar na lista não é uma compra nem gera nenhuma obrigação.</p>

<h2>4. Instalação (5 minutos)</h2>
<ol><li>Abra o <b>MetaTrader 5</b> e vá ao menu <b>Arquivo → Abrir pasta de dados</b>.</li><li>Entre em <code>MQL5</code> → <code>Experts</code> e copie o arquivo <code>WIQON_Shield.ex5</code>.</li><li>Volte ao MetaTrader. No painel <b>Navegador</b> (Ctrl+N), clique com o botão direito em <b>Expert Advisors → Atualizar</b>.</li><li>Ative o <b>Trading algorítmico</b>: botão <b>Algo Trading</b> na barra superior (precisa ficar verde).</li></ol>

<h2>5. Colocando para funcionar</h2>
<ol><li>Confira que você está conectado à sua <b>conta demo</b>.</li><li>Abra o gráfico de <b>BTCUSD</b> (o nome exato depende da corretora: BTCUSD, BTCUSDm, BTCUSD.a…).</li><li>Arraste <b>WIQON_Shield</b> do Navegador para o gráfico.</li><li>Na aba <b>Comum</b>, marque <b>Permitir trading algorítmico</b>.</li><li>Na aba <b>Parâmetros de entrada</b>, preencha conforme a tabela. No MetaTrader os nomes aparecem <b>em espanhol</b>.</li><li>Clique em <b>OK</b>. No canto superior esquerdo do gráfico aparece o <b>painel WIQON Shield</b>: licença, sinal, distância até a média e último evento.</li></ol>
<table><tr><th>Nome no MT5</th><th>O que é</th><th>Recomendado</th></tr>
<tr><td><b>Clave de licencia</b></td><td>Só é usada em conta real</td><td>Deixe vazio</td></tr><tr><td><b>Marco temporal</b></td><td>Candles usados na decisão</td><td>D1 (diário)</td></tr><tr><td><b>Período de la media</b></td><td>Tamanho da média móvel</td><td>100</td></tr><tr><td><b>Exposición (%)</b></td><td>Quanto do capital é investido ao comprar</td><td>Comece com 25-50%</td></tr><tr><td><b>Spread máximo</b></td><td>Não compra se o spread passar disso (0 = sem limite)</td><td>Conforme o ativo</td></tr><tr><td><b>Número mágico</b></td><td>Identifica as ordens do EA</td><td>Não altere</td></tr><tr><td><b>Mostrar panel</b></td><td>Painel de status no gráfico</td><td>Sim</td></tr></table>
<div class="aviso"><p>A <b>exposição</b> é a porcentagem do capital que fica investida. Com 100%, todo o seu capital acompanha o ativo. Se a corretora oferece alavancagem, <b>não use para aumentar a exposição</b>: a estratégia foi pesquisada sem alavancagem.</p></div>

<h2>6. Funcionamento no dia a dia</h2>
<ul><li>O EA precisa estar <b>aberto e conectado</b> para operar: deixe o MetaTrader ligado ou use uma <b>VPS</b> (servidor 24/7; o MetaTrader oferece uma própria).</li><li>Com candles diários, o EA <b>decide uma vez por dia</b>, quando fecha o candle da corretora. É normal passar <b>semanas sem operar</b>: faz parte da estratégia.</li><li>Tudo fica registrado na aba <b>Experts</b> (Caixa de ferramentas, Ctrl+T).</li></ul>

<h2>7. Testando no Testador de Estratégias (recomendado)</h2>
<ol><li>Menu <b>Exibir → Testador de estratégias</b> (Ctrl+R).</li><li>Escolha <b>WIQON_Shield</b>, o ativo, tempo gráfico <b>D1</b> e um período longo (pelo menos 3 a 5 anos).</li><li>Modelo: <b>Somente preços de abertura</b> (o EA decide na abertura de cada candle).</li><li><b>Iniciar.</b> Veja a aba <b>Gráfico</b> e o <b>Relatório</b>: lucro, queda máxima (drawdown), <b>swaps</b> e quantidade de operações.</li></ol>
<p>Compare sempre com <b>comprar e segurar</b> o mesmo ativo no mesmo período.</p>

<h2>8. Perguntas frequentes</h2>
<p class="q"><b>O EA não inicia e aparece "Falta la licencia" ou "no corresponde a la cuenta".</b> Você está conectado a uma conta real. Troque para a sua conta demo: nela o EA funciona sem chave.</p>
<p class="q"><b>O painel diz "Capital insuficiente para el lote mínimo".</b> Com o seu capital e a exposição escolhida, o lote calculado é menor que o mínimo da corretora para esse ativo. Aumente a exposição ou use um ativo com lotes menores.</p>
<p class="q"><b>Passam dias e ele não opera.</b> É normal. Ele só opera quando o fechamento cruza a média. Olhe o painel: ele mostra se está comprado ou de fora, e a distância até a média.</p>
<p class="q"><b>Posso usar em outros ativos (ouro, índices, B3)?</b> Tecnicamente sim, mas a WIQON <b>validou a regra só no BTC</b>. Em outros ativos, teste antes no Testador de Estratégias e em conta demo.</p>
<p class="q"><b>Garante lucro?</b> Não. Nenhum software pode garantir. Publicamos a metodologia e os resultados bons e ruins para você decidir com informação.</p>
<div class="fin"><p><b>Suporte:</b> WhatsApp +595 987 685 651 (pode escrever em português) · contacto@wiqonlab.com · <a href="https://wiqonlab.com/br/">wiqonlab.com/br</a></p><p>© 2026 WIQON. Uso pessoal e intransferível, em conta demo. Proibida a redistribuição ou revenda.</p></div>
</body></html>"""


def main():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.set_content(HTML, wait_until="load")
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(1500)
        pdf = pg.pdf(prefer_css_page_size=True, print_background=True, display_header_footer=True, header_template="<span></span>",
                     footer_template='<div style="width:100%;font:8px sans-serif;color:#7b8aa6;padding:0 18mm;text-align:right"><span class="pageNumber"></span> / <span class="totalPages"></span></div>')
        b.close()
    with zipfile.ZipFile(ZIP) as z:
        ea = z.read("WIQON_Shield.ex5")
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("WIQON_Shield.ex5", ea)
        z.writestr("MANUAL_PT.pdf", pdf)
    print(f"ok {ZIP.relative_to(RAIZ)} · manual {len(pdf) // 1024} KB")


if __name__ == "__main__":
    main()
