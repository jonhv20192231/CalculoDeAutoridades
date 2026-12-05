#Resolução dos exercícios de 5 à 8.

import numpy as np

from matrix import calcular_autoridade

from collections import defaultdict

# Questão 05 -> Feito por João Victor

# Matriz fornecida da questão 05
adjacency = np.array([
    [0, 0, 1, 0],  # Site 1
    [1, 0, 0, 0],  # Site 2
    [1, 1, 0, 0],  # Site 3   <----- Matriz em algoritmo HITS caso o professor peça uma matriz para saber 
    [0, 1, 0, 0]   # Site 4       autoridades.
])


  

# **[CORRIGIDO]** Chama a função correta baseada no Exemplo 3
scores = calcular_autoridade(adjacency)
transpostaA = adjacency.T @ adjacency

# Arredonda os valores de autoridade para 5 casas decimais
scores_arredondados = np.round(scores, 5)

# Agrupa os sites que possuem o exato mesmo score (para detectar empate)
grupos = defaultdict(list)
for idx, score in enumerate(scores_arredondados):
    # Adiciona 1 ao índice para que os grupos comecem a partir de 1 (Site 1, Site 2...)
    grupos[score].append(idx + 1)

# Ordena os scores em ordem decrescente para exibir os sites com maior autoridade primeiro
scores_ordenados = sorted(grupos.keys(), reverse=True)

# Mostra o maior score encontrado
max_score = scores_ordenados[0]
# Mostra o menor score encontrado
min_score = scores_ordenados[-1]

posicao_atual = 1
for score in scores_ordenados:
    sites_no_grupo = grupos[score]
    tags = []
    
    # 1. Verifica se há empate (mais de um site com o mesmo score)
    if len(sites_no_grupo) > 1:
        tags.append("Empatado")
        
    # 2. Classifica relevância / autoridade
    if score == max_score and len(scores_ordenados) > 1:
        tags.append("Relevante (Topo)")
    elif score == min_score and len(scores_ordenados) > 1:
        tags.append("Irrelevante (Base)")
    else:
        tags.append("Relevante (Intermediário)")

    classificacao_str = " | ".join(tags)

    # Imprime cada site do grupo com sua classificação correspondente em ordem decrescente
    for site in sites_no_grupo:
        print(f" Site {site} (Autoridade: {score:.4f})  -->  [{classificacao_str}]")
        
    # Atualiza a posição atual com base no número de sites no grupo
    posicao_atual += len(sites_no_grupo)

    

# Questão 06 ==> Pablo José

# Matriz fornecida na questão 06. A linha é quem aponta e a coluna é quem recebe.
adjacency_06 = np.array([
    [0, 1, 1, 0],  # Site 1 aponta para 2 e 3.
    [0, 0, 1, 0],  # Site 2 aponta para 3.
    [1, 0, 0, 1],  # Site 3 aponta para 1 e 4.
    [1, 0, 0, 0],  # Site 4 aponta para 1.
])

# Usa a mesma função do exercício 05 para obter os pesos por A transposta vezes A.
scores_06 = calcular_autoridade(adjacency_06)
scores_arredondados_06 = np.round(scores_06, 6)

# Agrupa os sites pelo peso exibido. A numeração dos sites começa em 1.
grupos_06 = defaultdict(list)
for site_06, score_06 in enumerate(scores_arredondados_06, start=1):
    grupos_06[score_06].append(site_06)

# Ordena os pesos do maior para o menor antes de imprimir.
scores_ordenados_06 = sorted(grupos_06, reverse=True)
print("\n===> HIERARQUIA DE AUTORIDADE E CLASSIFICAÇÃO (EXERCÍCIO 6) Pablo José <===")

for score_06 in scores_ordenados_06:
    sites_no_grupo_06 = grupos_06[score_06]
    tags_06 = []

    # Dois ou mais sites com o mesmo peso ficam empatados.
    if len(sites_no_grupo_06) > 1:
        tags_06.append("Empatado")

    # Neste exercício há dois grupos. Os dois têm pesos positivos.
    if score_06 == scores_ordenados_06[0]:
        tags_06.append("Topo")
    else:
        tags_06.append("Base")

    classificacao_06 = " | ".join(tags_06)
    for site_06 in sites_no_grupo_06:
        print(f" Site {site_06} (Autoridade: {score_06:.6f})  -->  [{classificacao_06}]")

print("\n===> HIERARQUIA DE AUTORIDADE E CLASSIFICAÇÃO (EXERCÍCIO 7) Matheus <===")
# Questao 7 - Matheus
# Matriz de adjacencia da questao 7

A = [
    [0, 1, 1, 1, 0],
    [1, 0, 0, 0, 1],
    [0, 0, 0, 0, 1],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 0, 0]
]

n = len(A)


# Calcula a norma de um vetor
def norma(v):
    soma = 0

    for valor in v:
        soma += valor ** 2

    return soma ** 0.5


# Multiplica uma matriz por um vetor
def multiplicar_matriz_vetor(M, v):
    resultado = []

    for linha in M:
        soma = 0

        for j in range(len(v)):
            soma += linha[j] * v[j]

        resultado.append(soma)

    return resultado


# Calcula a transposta de A
AT = []

for j in range(n):
    linha = []

    for i in range(n):
        linha.append(A[i][j])

    AT.append(linha)


# Calcula A transposta vezes A
ATA = []

for i in range(n):
    linha = []

    for j in range(n):
        soma = 0

        for k in range(n):
            soma += AT[i][k] * A[k][j]

        linha.append(soma)

    ATA.append(linha)


# Calcula a soma das colunas de A
a = []

for j in range(n):
    soma = 0

    for i in range(n):
        soma += A[i][j]

    a.append(soma)


# Normaliza o vetor inicial
tamanho = norma(a)

for i in range(n):
    a[i] = a[i] / tamanho


# Metodo das potencias
for repeticao in range(100):

    # Multiplica ATA pelo vetor atual
    novo = multiplicar_matriz_vetor(ATA, a)

    # Normaliza o resultado
    tamanho = norma(novo)

    for i in range(n):
        novo[i] = novo[i] / tamanho

    # Verifica a diferenca entre os vetores
    diferenca = 0

    for i in range(n):
        valor = abs(novo[i] - a[i])

        if valor > diferenca:
            diferenca = valor

    # Atualiza o vetor de autoridade
    a = novo

    # Para quando os valores estabilizarem
    if diferenca < 0.000001:
        break


# Organiza os sites pela autoridade
sites = []

for i in range(n):
    sites.append((i + 1, a[i]))

sites.sort(key=lambda x: x[1], reverse=True)


# Mostra os resultados
print("Classificacao dos sites:")

for site, autoridade in sites:
    print("Site", site, ":", round(autoridade, 5))


#Questão 08 --> Mauricio

# Matriz fornecida na questão 08. A linha é quem aponta e a coluna é quem recebe.
adjacency_08 = np.array([
    [0, 1, 1, 0, 1, 1, 0, 0, 0, 1],  # Site 1 
    [0, 0, 1, 0, 0, 0, 0, 0, 0, 0],  # Site 2 
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 1],  # Site 3 
    [0, 1, 1, 0, 0, 1, 1, 0, 0, 1],  # Site 4 
    [0, 0, 0, 1, 0, 0, 0, 0, 0, 0],  # Site 5
    [0, 1, 0, 0, 0, 0, 0, 0, 0, 0],  # Site 6
    [0, 0, 0, 0, 0, 0, 0, 0, 1, 0],  # Site 7
    [0, 0, 0, 0, 0, 1, 0, 0, 0, 0],  # Site 8
    [0, 1, 1, 0, 0, 1, 0, 1, 0, 1],  # Site 9
    [0, 0, 0, 0, 0, 1, 0, 0, 0, 0],  # Site 10
])

# Usa a mesma função do exercício 03 para obter os pesos por A transposta vezes A.
scores_08 = calcular_autoridade(adjacency_08)
scores_arredondados_08 = np.round(scores_08, 8)

# Agrupa os sites pelo peso exibido. A numeração dos sites começa em 1.
grupos_08 = defaultdict(list)
for site_08, score_08 in enumerate(scores_arredondados_08, start=1):
    grupos_08[score_08].append(site_08)

# Ordena os pesos do maior para o menor antes de imprimir.
scores_ordenados_08 = sorted(grupos_08, reverse=True)
print("\n===> HIERARQUIA DE AUTORIDADE E CLASSIFICAÇÃO (EXERCÍCIO 8) Mauricio <===")

for score_08 in scores_ordenados_08:
    sites_no_grupo_08 = grupos_08[score_08]
    tags_08 = []

    # Dois ou mais sites com o mesmo peso ficam empatados.
    if len(sites_no_grupo_08) > 1:
        tags_08.append("Empatado")

    # Neste exercício há dois grupos. Os dois têm pesos positivos.
    if score_08 == scores_ordenados_08[0]:
        tags_08.append("Topo")
    else:
        tags_08.append("Base")

    classificacao_08 = " | ".join(tags_08)
    for site_08 in sites_no_grupo_08:
        print(f" Site {site_08} (Autoridade: {score_08:.8f})  -->  [{classificacao_08}]")

