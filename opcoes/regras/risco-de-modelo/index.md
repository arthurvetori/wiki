# Risco de modelo e exóticos

* [Barreiras dependem do mix entre vol local e estocástica](barreiras-dependem-do-mix-lv-sv.md) - Modelos que fitam as mesmas vanillas dão preços muito diferentes para one-touches e double-no-touches. Calibre o mix do LSV a exóticos líquidos; os DNTs de ~10% são os mais sensíveis.
* [Não use vol local pura para produtos que dependem do smile forward](vol-local-nao-serve-para-smile-forward.md) - A vol local fita as vanillas de hoje, mas prevê um smile futuro achatado demais. Forward starts, cliquets e opções compostas ficam mal precificados; use vol estocástica ou LSV.
* [Use o vanna-volga como regra de bolso, não como modelo](vanna-volga-com-cuidado.md) - O vanna-volga ajusta o preço Black-Scholes pelo custo de hedgear vanna e volga com RR e BF. É rápido e intuitivo, mas assume que o RR não tem volga e o BF não tem vanna, e precisa de ajustes por produto.
