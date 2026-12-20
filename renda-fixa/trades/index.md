# Tipos de trade

* [Barbell, bullet e ladder](barbell-e-bullet.md) - Bullet concentra num prazo; barbell divide entre curto e longo; ladder espalha igualmente. Com a mesma duration, o barbell tem mais convexidade e ganha em choques paralelos grandes, mas perde em certos movimentos de inclinação e curvatura.
* [Butterfly de curva (barbell contra bullet)](butterfly-de-curva.md) - Compra as asas (barbell) e vende o miolo (bullet), ou o contrário, em geral cash-neutral e $duration-neutral. Ganha com convexidade em choques paralelos e com movimentos específicos de inclinação e curvatura.
* [Caps, floors e collars](cap-floor-collar.md) - Cap protege um devedor flutuante contra alta de juros; floor protege um investidor contra queda; collar combina os dois para reduzir o custo.
* [Cash-and-carry e basis de futuros de títulos](cash-and-carry.md) - Comprar o título e vender o futuro (ou o contrário) quando o futuro está caro ou barato em relação ao título financiado no repo. O CTD e a opção de entrega definem o risco.
* [Derivativos de crédito (CDS, CLN, TRS, opções de spread)](derivativos-de-credito.md) - Instrumentos que transferem risco de crédito sem vender o ativo: CDS e CLN para default, opções de spread para a variação de qualidade de crédito e total return swaps para replicar o desempenho do ativo.
* [Indexação de carteira de bonds](indexacao.md) - Replicar um índice de renda fixa sem comprar todos os títulos: por células, por tracking error mínimo, por fatores ou com futuros e swaps.
* [Riding the yield curve (rolar pela curva)](riding-the-curve.md) - Comprar um título mais longo que o horizonte de investimento e vendê-lo antes do vencimento, ganhando o roll-down se a curva positiva não mudar.
* [Swaptions](swaption.md) - Opção de entrar num swap: payer (pagar fixo) protege contra alta de juros; receiver (receber fixo) contra queda. Também replica a opção de call de títulos callable.
* [Trade de convergência entre curvas](convergencia.md) - Aposta que duas curvas de juros vão se aproximar (por exemplo, um país entrando numa união monetária), por swaps forward ou por posições em pontos da curva.
* [Trade de spread de swap](swap-spread.md) - Aposta na abertura ou no fechamento do spread entre a taxa swap e a par yield soberana do mesmo prazo, usando o z-score do spread para identificar extremos.
* [Valor relativo rich/cheap (contra a curva ajustada)](rich-cheap.md) - Compara a yield de cada título com a yield teórica de uma curva zero ajustada a títulos parecidos; o desvio padronizado (z-score) sinaliza títulos caros para vender e baratos para comprar.
