import pandas as pd
import ast
import os
import random

# --- FUNÇÕES DE TESTE (Regras Estatísticas) ---

def contar_primos(jogo):
    primos_lista = [2, 3, 5, 7, 11, 13, 17, 19, 23]
    return len([n for n in jogo if n in primos_lista])

def analisar_pares_impares(jogo):
    pares = len([n for n in jogo if n % 2 == 0])
    impares = 15 - pares
    return pares, impares

def contar_moldura(jogo):
    moldura_lista = [1, 2, 3, 4, 5, 6, 10, 11, 15, 16, 20, 21, 22, 23, 24, 25]
    return len([n for n in jogo if n in moldura_lista])

def conferir_repetidos(jogo, ultimo_concurso):
    # Interseção entre o jogo atual e o sorteio anterior
    return len(set(jogo) & set(ultimo_concurso))

# --- MÓDULO DE CARREGAMENTO  ---

def carregar_e_analisar_dados():
    diretorio = os.path.dirname(os.path.abspath(__file__))
    caminho_csv = os.path.join(diretorio, 'historico_lotofacil.csv')

    if not os.path.exists(caminho_csv):
        print("Erro: O arquivo 'historico_lotofacil.csv' não foi encontrado!")
        print("Execute o script de coleta primeiro para gerar os dados.")
        return None, None
    
    df = pd.read_csv(caminho_csv)

    # Validação de Pré-requisito: Mínimo de 2 concursos
    if len(df) < 2:
        print("\n" + "!"*60)
        print("AVISO: Base de dados insuficiente!")
        print(f"Você possui apenas {len(df)} sorteio(s). Capture pelo menos 2.")
        print("!"*60)
        return None, None

    print(f"Arquivo encontrado em: {caminho_csv}")
    print(f"Base de dados carregada! ({len(df)} concursos analisados)")
    
    ultimo_real = ast.literal_eval(df.iloc[0]['dezenas'])
    
    todas_dezenas = []
    for lista in df['dezenas']:
        todas_dezenas.extend(ast.literal_eval(lista))
    
    frequencia = pd.Series(todas_dezenas).value_counts()
    return frequencia, ultimo_real

# --- AGENTE DE IA COM MÚLTIPLOS FILTROS ---

def gerar_jogo_estrategico():
    frequencia, ultimo_concurso = carregar_e_analisar_dados()
    if frequencia is None: return

    print("\n" + "="*60)
    print("      AGENTE DE INTELIGÊNCIA IA - MÚLTIPLOS FILTROS")
    print("="*60)
    print("ESCOLHA A ESTRATÉGIA DE BASE:")
    print("1 - Dezenas QUENTES (Maior frequência)")
    print("2 - Dezenas FRIAS (Menor frequência)")
    print("3 - Jogo EQUILIBRADO (Misto Quentes + Frias)")
    print("-" * 60)
    estrategia = input("Digite a opção da estratégia (1, 2 ou 3): ")

    print("\nMENU DE FILTROS (Escolha quantos quiser):")
    print("1 - Equilíbrio entre Pares e Ímpares (7 ou 8)")
    print("2 - Números Primos (5 a 6)")
    print("3 - Soma Total das Dezenas (180 a 220)")
    print("4 - Números na Moldura do Volante (8 a 11)")
    print("5 - Repetição do Jogo Anterior (8, 9 ou 10)")
    print("6 - Aplicar TODOS os filtros acima")
    print("0 - Nenhum Filtro (Aleatório puro)")
    print("-" * 60)
    
    escolha_usuario = input("Digite os números dos filtros separados por vírgula (ex: 1,2,4): ")
    
    # --- PROCESSAMENTO DA ESCOLHA MÚLTIPLA ---
    # Transformamos a string "1,2,4" em uma lista limpa: ['1', '2', '4']
    filtros_ativos = [f.strip() for f in escolha_usuario.split(',')]
    if '6' in filtros_ativos:
        filtros_ativos = ['1', '2', '3', '4', '5']

    # Configurações iniciais (Padrão Ouro)
    faixa_primos = [5, 6]
    faixa_pares = [7, 8]
    faixa_soma = range(180, 221)
    faixa_moldura = range(8, 12)
    faixa_repete = [8, 9, 10]

    # Pool de dezenas expandido
    quentes = frequencia.head(20).index.tolist()
    frias = frequencia.tail(20).index.tolist()
    pool_misto = list(set(quentes + frias))

    tentativas = 0
    
    while True:
        tentativas += 1
        
        # Lógica de Relaxamento Dinâmico 
        if tentativas == 20000:
            print("\nIA: Buscando com relaxamento Nível 1...")
            faixa_primos = [4, 5, 6, 7]; faixa_moldura = range(7, 13)
        elif tentativas == 50000:
            print("IA: Buscando com relaxamento Nível 2...")
            faixa_soma = range(170, 231); faixa_repete = [7, 8, 9, 10, 11]
        elif tentativas >= 100000:
            print("\nLIMITE ATINGIDO: Tente capturar mais sorteios ou usar menos filtros.")
            break

        # Geração do palpite
        if estrategia == '1': jogo = sorted(random.sample(quentes, 15))
        elif estrategia == '2': jogo = sorted(random.sample(frias, 15))
        else: jogo = sorted(random.sample(pool_misto, 15))

        # Extração de métricas
        p, i = analisar_pares_impares(jogo)
        prim = contar_primos(jogo)
        som = sum(jogo)
        mol = contar_moldura(jogo)
        rep = conferir_repetidos(jogo, ultimo_concurso)

        # --- VALIDAÇÃO POR LISTA DE ATIVAÇÃO ---
        valido = True
        if '1' in filtros_ativos and p not in faixa_pares: valido = False
        if '2' in filtros_ativos and prim not in faixa_primos: valido = False
        if '3' in filtros_ativos and som not in faixa_soma: valido = False
        if '4' in filtros_ativos and mol not in faixa_moldura: valido = False
        if '5' in filtros_ativos and rep not in faixa_repete: valido = False

        if valido:
            print(f"\nJOGO GERADO EM {tentativas} TENTATIVAS!")
            print(f"NÚMEROS: {jogo}")
            print("-" * 60)
            print(f"RESUMO: {p}P/{i}I | Primos: {prim} | Moldura: {mol} | Soma: {som} | Repetidos: {rep}")
            print("="*60)
            break

if __name__ == "__main__":
    gerar_jogo_estrategico()