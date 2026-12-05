# Operações matemáticas com HITS
# Utiliza-se de bibliotecas numpy para calculos matriciais
import numpy as np
# Utiliza-se de biblioteca collections para agrupar os sites com o mesmo score 

from collections import defaultdict

# Parte feita por João Victor

# Define a função para calcular a autoridade dos sites com base na matriz de adjacência fornecida.
# Com atributos de número de iterações e tolerância para o cálculo da autoridade.
def calcular_autoridade(adjacency_matrix, num_iterations: int = 100, tolerance: float = 1e-6):

    #Calcula A transposta x A
    # Inicia o vetor a0 com a soma das colunas de A normalizada pela norma eucladiana
    # Executa iterações usando método da potência até estabilizar



    # Recebe o número em linhas/colunas de matriz de adjacência.
    n = adjacency_matrix.shape[0]  

    # Transposta A recebe o np.dot que irá Calcula A transposta x A
    TranspostaA = np.dot(adjacency_matrix.T, adjacency_matrix) 

    # Vetor a0 soma das entradas de cada coluna da matriz de adjacência
    soma_colunas = np.sum(adjacency_matrix, axis = 0, dtype = float)
    # colunas A normalizado pela norma euclidiana que é uma generalização direta do Teorema de PItagoras
    norma_da_coluna = np.linalg.norm(soma_colunas)

    # Uma condição para evitar divisão por 0 caso a soma das colunas dê 0

    # Se norma da coluna receber 0
    if norma_da_coluna == 0:

        # ak = receber uma matriz interamente de 1  dividido por raiz qudrada de um numero real
        ak = np.ones(n) / np.sqrt(n)

    # Senão
    else:
        # Ak recebe a soma das colunas dividido pela norma da coluna.
        ak = soma_colunas / norma_da_coluna

    # Interação utilizando o método da potência até os vetores fiquem estabilizado

    # Para cada interação
    for i in range(num_iterations):
        # Vai multiplicar a matriz transposta(AtA) pelo vetor autoridade atual
        vec = np.dot(TranspostaA, ak)

        # norm_vec recebe um linalg para fazer calculos complexos de forma rápida com matrizes e vetores
        norm_vec = np.linalg.norm(vec)

        #Se a norma do vetor receber 0, ele vai parar
        if norm_vec == 0:
            break

        # Normalizaremos um novo vetor pela sua norma euclidiana
        ak_novo = vec / norm_vec

        # Condição de parada automática para quando a variação entre as iterações forem menor que a
        # tolerância, ou seja, quando estabilizou
        if np.linalg.norm(ak_novo - ak) < tolerance:
            ak = ak_novo
            break

        ak = ak_novo

    # Retorna o vetor de pesos de autoridade como um array unidimensional
    return ak

# -------------------------------------------------------------------

