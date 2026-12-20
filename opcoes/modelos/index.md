# Modelos de apreçamento

* [Black-Scholes, Garman-Kohlhagen e Black-76](black-scholes.md) - O modelo de referência: preço lognormal com vol constante, sem arbitragem por hedge dinâmico. As variantes para dividendos, câmbio e futuros mudam só o carrego.
* [Comparativo de modelos de opções: o que cada um acerta e erra](comparativo-de-modelos.md) - Black-Scholes, binomial, vanna-volga, SABR, volatilidade local, Heston e LSV comparados em calibração, dinâmica do smile, custo computacional e uso típico.
* [Heston (volatilidade estocástica)](heston.md) - A variância segue um processo com reversão à média e é correlacionada com o preço. Gera smile e skew com 5 parâmetros, tem preço semi-fechado por Fourier e uma dinâmica de smile realista.
* [Métodos numéricos: fórmula fechada, Fourier, árvores, PDE e Monte Carlo](metodos-numericos.md) - Como calcular o preço quando não há fórmula: o que cada método faz bem, quanto custa e quando falha.
* [SABR](sabr.md) - Modelo de vol estocástica para o forward de um único prazo, com fórmula assintótica para a vol implícita. Padrão em juros (swaptions, caps) e muito usado para interpolar smiles.
* [Vanna-volga (a regra de bolso dos traders de FX)](vanna-volga.md) - Ajusta o preço Black-Scholes somando o custo de hedgear o vega, a vanna e a volga com três opções líquidas (25Δ put, ATM, 25Δ call). Serve para interpolar o smile e, com cuidado, para exóticos.
* [Volatilidade local (Dupire)](volatilidade-local.md) - Uma vol que depende do preço e do tempo, σ(S,t), escolhida para reproduzir exatamente todas as vanillas de hoje. Fita a superfície, mas prevê um smile futuro achatado demais.
* [Volatilidade local-estocástica (LSV)](lsv.md) - Combina uma vol estocástica (Heston) com um fator local A(S,t) calibrado para fitar as vanillas. O 'mix' entre as partes controla a dinâmica do smile e o preço das barreiras.
* [Árvore binomial (Cox-Ross-Rubinstein)](binomial.md) - Discretiza o preço em sobe/desce com probabilidade neutra ao risco e resolve de trás para frente. Converge para o Black-Scholes e é o jeito mais simples de precificar americanas.
