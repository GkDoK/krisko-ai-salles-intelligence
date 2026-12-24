# Lead Scoring v1

O motor é determinístico e recebe sinais confirmados pelo operador. Não estima probabilidade de conversão.

| Critério | Pontos máximos |
|---|---:|
| Adequação ao serviço | 30 |
| Necessidade confirmada | 25 |
| Orçamento confirmado | 20 |
| Decisor confirmado | 15 |
| Prazo confirmado | 10 |

Prioridade baixa: 0–39; média: 40–74; alta: 75–100.
Sinais desconhecidos não pontuam. Os pesos são hipóteses iniciais, não calibrados com vendas reais. O endpoint calcula sob demanda e ainda não persiste avaliações. A IA futura deverá extrair sinais com evidências, sem definir diretamente a pontuação. Revisão humana necessária.
