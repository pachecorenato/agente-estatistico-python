import requests
import pandas as pd
import matplotlib.pyplot as plt
import os
import time

# Classe para centralizar toda a lógica de busca e geração de arquivos
class LotofacilMaster:
    def __init__(self):
        # Defino o link da API e o caminho da pasta onde o script está rodando
        self.url_base = "https://loteriascaixa-api.herokuapp.com/api/lotofacil/"
        self.diretorio = os.path.dirname(os.path.abspath(__file__))

    def coletar_dados(self, qtd_concursos):
        # Função para extrair os dados da web e organizar em uma lista
        historico = []
        try:
            print(f"Conectando à API para buscar os últimos {qtd_concursos} sorteios...")
            response = requests.get(self.url_base)
            
            # Verifico se o site da API respondeu corretamente (Status 200)
            if response.status_code != 200:
                print(f"Erro na API: Status {response.status_code}")
                return None

            # Transformo o conteúdo que veio do site em um formato JSON 
            todos_resultados = response.json()
            
            # Faço o fatiamento da lista usando o valor que o usuário digitou
            ultimos = todos_resultados[:qtd_concursos]

            # Percorro cada sorteio para tratar os dados
            for item in ultimos:
                concurso = item['concurso']
                # Converto as dezenas de texto para número inteiro e coloco em ordem
                dezenas = sorted([int(d) for d in item['dezenas']])
                historico.append({'concurso': concurso, 'dezenas': dezenas})
                print(f"Concurso {concurso} processado.")

            # No final, transformo tudo em um DataFrame do Pandas para facilitar as contas
            return pd.DataFrame(historico)
        except Exception as e:
            print(f"Erro técnico durante a coleta: {e}")
            return None

    def salvar_e_gerar_grafico(self, df):
        # Módulo para salvar o CSV e criar o gráfico de barras
        if df is None or df.empty:
            print("Sem dados para processar.")
            return

        # Salvo os dados no CSV 
        caminho_csv = os.path.join(self.diretorio, 'historico_lotofacil.csv')
        df.to_csv(caminho_csv, index=False)
        print(f"\nCSV atualizado em: {caminho_csv}")

        # Listas de números para contar a frequência de cada dezena
        todas_dezenas = [n for lista in df['dezenas'] for n in lista]
        contagem = pd.Series(todas_dezenas).value_counts().sort_index()

        # Configuro o gráfico para mostrar quais números mais saíram
        plt.figure(figsize=(12, 6))
        contagem.plot(kind='bar', color='royalblue', edgecolor='black')
        plt.title(f'Frequência das Dezenas - Últimos {len(df)} Sorteios')
        plt.xlabel('Dezena')
        plt.ylabel('Vezes Sorteada')
        plt.grid(axis='y', alpha=0.3)

        # Salvo o gráfico como imagem PNG
        caminho_img = os.path.join(self.diretorio, 'analise_frequencia.png')
        plt.savefig(caminho_img)
        print(f"Gráfico salvo em: {caminho_img}")

# --- Início da execução do programa ---
if __name__ == "__main__":
    app = LotofacilMaster()
    
    print("="*40)
    print("   MÓDULO DE CAPTURA DE DADOS")
    print("="*40)
    
    # Validação de entrada: Garanto que o programa não quebre se digitarem errado
    try:
        # Pergunto ao usuário o tamanho da amostra que ele quer analisar
        escolha = int(input("Quantos sorteios anteriores você deseja buscar? (Máximo 30): "))
        
        # Verifico se o número está dentro do limite permitido
        if escolha <= 0:
            print("Digite um número maior que zero.")
        elif escolha > 30:
            print("Limite excedido! Por segurança, o máximo permitido são 30 sorteios.")
        else:
            # Inicio o processo de coleta com a quantidade escolhida
            dados = app.coletar_dados(qtd_concursos=escolha)
            
            # Se a coleta deu certo, salvo os arquivos finais
            if dados is not None:
                app.salvar_e_gerar_grafico(dados)
                print(f"\nSucesso! Base de dados pronta com {escolha} sorteios.")
            
    except ValueError:
        # Se o usuário digitar letras em vez de números, eu trato o erro aqui
        print("Erro: Por favor, digite apenas números inteiros.")