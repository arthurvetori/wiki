---
type: Concept
title: "Volatilidade histórica: estimadores e previsão"
description: "Como medir a vol realizada (close-to-close, Parkinson, Garman-Klass) e como prevê-la (médias ponderadas pelo prazo, EWMA, GARCH), com os trade-offs de cada método."
tags: [volatilidade, historica, realizada, parkinson, garman-klass, ewma, garch, cone]
sources:
  - id: natenberg2015
    resource: ../fontes/natenberg-2015-option-volatility-pricing.md
  - id: wystup2006
    resource: ../fontes/wystup-2006-fx-options-structured-products.md
  - id: classicos
    resource: ../fontes/artigos-classicos-de-modelos.md
generated:
  by: claude-code/claude-opus-5-5
  at: "2026-12-19"
---

# Volatilidade histórica: estimadores e previsão

## 1. Medir: os estimadores

| Estimador | Usa | Fórmula (por período, depois × períodos/ano) | Prós | Contras |
|---|---|---|---|---|
| **Close-to-close** | fechamentos | média de `ln(Cᵢ/Cᵢ₋₁)²` (média zero) | padrão de mercado; simples | ignora o que acontece durante o dia; precisa de muitos dias |
| **Parkinson (1980)** | máxima e mínima | média de `ln(H/L)² / (4 ln 2)` | ~5× mais eficiente; útil sem fechamento oficial | subestima com amostragem discreta e mercados que fecham; ignora gaps |
| **Garman-Klass (1980)** | abertura, máxima, mínima, fechamento | `½ ln(H/L)² − (2 ln 2 − 1) ln(C/O)²` | ainda mais eficiente | mesmo viés do Parkinson; ignora o gap da noite |
| **EWMA** | retornos, pesos decrescentes | `σ²ₜ = λσ²ₜ₋₁ + (1−λ)r²ₜ` (λ≈0,94) | reage rápido; padrão de gestão de risco | não tem reversão à média |

**Escolhas práticas (Natenberg, cap. 20):**[^natenberg2015]
- Use **média zero**: um ativo que sobe 1% por dia, todo dia, "deveria" ter vol, mas teria zero com a média subtraída.
- Use **dias úteis** (250–260 por ano). Usar 365 dias com retorno zero nos dias fechados dá números parecidos e ajuda a comparar mercados com calendários diferentes.
- Retornos **diários** dão mais pontos que semanais e um número mais estável. O nível médio é parecido.
- Para mercados que ficam fechados parte do dia, Garman e Klass sugerem combinar o estimador intradiário com o close-to-close. Um peso igual é uma solução prática.
- O método importa **menos** que a interpretação: todos dão resultados parecidos.

## 2. Ler: características da vol
- **Reversão à média:** cada ativo tem uma faixa "normal" (por exemplo, S&P 500 entre 15% e 20%, Bund ≈ 5% e ouro entre 10% e 20% em 2001–2010, segundo Natenberg).
- **Correlação serial:** a vol do próximo período tende a ficar perto da do último período de **mesma duração**.
- **Cone de volatilidade:** mínimos, médias e máximos da vol realizada para cada janela (2 semanas, 1 mês... 5 anos). O cone se estreita com o prazo, porque a vol de longo prazo é mais estável. Wystup (seção 1.3.10) usa o cone para ver se uma vol implícita está alta ou baixa para o prazo.

## 3. Prever: três abordagens

| Abordagem | Como | Quando usar |
|---|---|---|
| **Média ponderada de janelas** | pondere as vols de 6, 12, 26 e 52 semanas, com mais peso na janela **mais próxima do prazo da opção** | intuitiva; é como muitos traders fazem |
| **EWMA** | série temporal de retornos com decaimento exponencial | horizonte curto; risco diário |
| **GARCH(1,1)** | `σ²ₜ = ω + α r²ₜ₋₁ + β σ²ₜ₋₁`; prevê convergência para `ω/(1−α−β)` | incorpora clusters **e** reversão à média; bom para vários prazos |

**Regra de Natenberg:** para opções curtas, a vol recente pesa mais. Para opções longas, a melhor previsão converge para a **média de longo prazo**. Veja [Preveja a vol combinando a vol recente com a média de longo prazo](../regras/volatilidade/previsao-mistura-recente-e-media.md).

## Implementação
```python
from opcoes import vol_close_to_close, vol_parkinson, vol_garman_klass, vol_ewma, garch11_forecast
vol_close_to_close(fechamentos)              # anualizada, média zero
vol_garman_klass(abert, max_, min_, fech)
garch11_forecast(omega, alpha, beta, var_hoje, horizonte=63)  # variância média dos próximos 63 dias
```
Código em [`opcoes.py`](../codigo/opcoes.py). Os testes simulam um movimento browniano geométrico e mostram que Parkinson e Garman-Klass **subestimam** quando há poucas observações intradiárias. O viés cai quando a amostragem aumenta.

[^natenberg2015]: Natenberg (2015), cap. 20, "Historical Volatility" e "Volatility Forecasting".
