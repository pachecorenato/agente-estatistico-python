# Analisador de Dados e Gerador de Estratégias da Lotofácil

Este projeto consiste em um conjunto de scripts em Python desenvolvidos para coletar, analisar e gerar combinações estatísticas baseadas em resultados reais da Lotofácil. O objetivo principal é aplicar conceitos de análise de dados, consumo de APIs e lógica de programação para criar ferramentas de automação e probabilidade.

# Tecnologias Utilizadas
- **Python 3**
- **Pandas:** Para estruturação e manipulação da base de dados (DataFrames).
- **Requests:** Para consumo da API pública de loterias.
- **Matplotlib:** Para geração de gráficos de frequência.

# Estrutura do Projeto

O projeto é dividido em dois módulos principais:

1. `coletor_lotofacil.py`: Responsável por conectar à API, extrair os últimos sorteios, tratar os dados e salvar o histórico em um arquivo CSV. Ele também gera automaticamente um gráfico de barras com a frequência de saída de cada dezena.
2. `gerador_estrategico.py`: Um agente de análise estatística que lê o histórico em CSV e aplica múltiplos filtros (números primos, pares/ímpares, soma de dezenas, repetidas e moldura) para gerar novos palpites estratégicos. Possui um sistema de "relaxamento dinâmico" para evitar loops infinitos caso os filtros sejam muito restritos.

# Como Executar

**1. Instale as dependências**
Certifique-se de ter o Python instalado. No terminal, instale as bibliotecas necessárias executando:
```bash
pip install pandas requests matplotlib
```

**2. Colete os dados**
Execute primeiro o módulo de captura para popular a sua base de dados local:
```bash
python coletor_lotofacil.py
```
*(O script solicitará a quantidade de sorteios que você deseja analisar e criará um arquivo `historico_lotofacil.csv` na mesma pasta).*

**3. Gere os palpites**
Após garantir que o arquivo CSV foi criado, execute o gerador estratégico:
```bash
python gerador_estrategico.py
```
Siga as instruções no terminal para escolher a estratégia base (dezenas quentes, frias ou mistas) e os filtros desejados.

---
*Desenvolvido como projeto prático de automação e análise de dados.*
