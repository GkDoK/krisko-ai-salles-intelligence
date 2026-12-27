# Análise com LLM local

POST /leads/{id}/analyze interpreta exclusivamente as notas cadastradas. Ollama gera JSON validado por Pydantic. Sinais positivos sem citação literal são descartados. O motor determinístico calcula a pontuação; o LLM não escolhe o número.

A correspondência literal não garante que a evidência sustente semanticamente o sinal. Notas podem conter instruções maliciosas. Toda análise exige revisão humana; não há envio de mensagens nem persistência de resultados nesta versão. Use apenas dados sintéticos durante o desenvolvimento.
