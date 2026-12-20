# Tipos de trade

* [Barreiras, digitais e touch](barreiras-e-touch.md) - Opções que nascem ou morrem quando o spot toca um nível (knock-in, knock-out) e apostas binárias (one-touch, no-touch, double-no-touch). Muito sensíveis ao modelo de smile.
* [Butterfly (opções)](butterfly.md) - Compra uma asa, vende duas no meio e compra a outra asa (1:-2:1). Risco limitado; aposta que o preço fica perto do strike central e que a vol cai.
* [Calendar spread (e time butterfly)](calendar.md) - Vende um vencimento e compra outro no mesmo strike. O long calendar ganha com o mercado parado e com alta da vol implícita longa; também opera a estrutura a termo.
* [Collar e seagull](collar.md) - Collar: ativo mais put comprada mais call vendida, uma proteção barata com teto de ganho. Seagull: collar com uma terceira opção vendida para baratear ainda mais, ao custo de uma proteção incompleta.
* [Condor](condor.md) - Como o butterfly, mas com os strikes do meio separados (+1, −1, −1, +1). Faixa de lucro mais larga e ganho máximo menor.
* [Hedge com opções (put protetora e venda coberta)](hedge-com-opcoes.md) - Put comprada sobre uma posição comprada (seguro) ou call vendida contra ela (venda coberta, que troca alta por renda). As duas mudam o perfil de risco, não o eliminam.
* [Ratio spread e backspread](ratio-spread.md) - Compra e vende quantidades diferentes de opções do mesmo tipo (por exemplo, compra 1 ATM e vende 2 OTM). O backspread (mais compradas que vendidas) é comprado em vol; o ratio vertical, vendido.
* [Risk reversal](risk-reversal.md) - Compra uma call OTM e vende uma put OTM (ou o contrário), em geral 25Δ. Com hedge de delta, é uma aposta pura no skew; sem hedge, é uma visão direcional financiada.
* [Straddle](straddle.md) - Call e put no mesmo strike (em geral ATM). Comprado: aposta em vol realizada acima da implícita; vendido: o contrário. É a exposição mais pura a gamma e vega.
* [Strangle](strangle.md) - Put fora do dinheiro mais call fora do dinheiro. Mais barato que o straddle e com gamma mais concentrado nas pontas. Em FX, o 25Δ strangle mede a curvatura do smile.
* [Variance swap e contratos de volatilidade](variance-swap.md) - Troca a variância realizada por um strike fixado hoje. É a exposição mais pura à vol realizada, sem precisar de hedge de delta, e pode ser replicada por uma faixa de opções ponderada por 1/K².
* [Vertical spread (bull e bear)](vertical.md) - Compra e vende opções do mesmo tipo e vencimento com strikes diferentes. É uma aposta direcional com risco e ganho limitados; a escolha dos strikes define a exposição à vol.
