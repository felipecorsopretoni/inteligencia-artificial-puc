#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np

# ==============================
# 1. Inicializacao de variaveis
# ==============================
np.random.seed(42)

n_amostras = 100
n_atributos = 3
n_hipoteses = 100

# ==============================
# 2. Matriz de entrada X: 100 linhas e 3 colunas
# ==============================
X = np.random.uniform(low = -10, high = 10, size = (n_amostras, n_atributos))

# ==============================
# 3. Função verdadeira usada para gerar a saída y
# ==============================
w_true = np.array([2.0, 1.5, -0.8, 3.0])  # [bias, w1, w2, w3]

# Separando as colunas de X
x1 = X[:, 0]
x2 = X[:, 1]
x3 = X[:, 2]

# Ruído aleatório
ruido = np.random.normal(loc = 0.0, scale = 0.5, size = n_amostras)

# Vetor de saídas reais
y = w_true[0] + w_true[1] * x1 + w_true[2] * x2 + w_true[3] * x3 + ruido

# ==============================
# 4. Conjunto de hipóteses H. Cada hipótese terá 4 parâmetros: [bias, w1, w2, w3]
# ==============================
H = np.random.uniform(low = -5, high = 5, size = (n_hipoteses, n_atributos + 1))

# ==============================
# 5. Verificação das variáveis de início
# ==============================
print("Formato de X:", X.shape)   # Esperado: (100, 3)
print("Formato de y:", y.shape)   # Esperado: (100,)
print("Formato de H:", H.shape)   # Esperado: (100, 4)

print("\nPrimeiras 3 amostras de X:")
print(X[:3])

print("\nPrimeiros 3 valores de y:")
print(y[:3])

print("\nPrimeiras 3 hipóteses de H:")
print(H[:3])

def calcular_mse(h_params, X, y):
    y_pred = h_params[0] + X @ h_params[1:]
    return np.mean((y - y_pred) ** 2)

mse_hipoteses = np.array([calcular_mse(H[i], X, y) for i in range(n_hipoteses)])

melhor_idx   = np.argmin(mse_hipoteses)
melhor_mse   = mse_hipoteses[melhor_idx]
melhor_params = H[melhor_idx]

melhor_modelo = {
    "indice":     melhor_idx,
    "parametros": melhor_params,
    "mse":        melhor_mse
}

print(" ")
print("RESULTADOS - Minimização do Risco Empírico")
print(" ")
print(f"Melhor hipótese (índice): {melhor_modelo['indice']}")
print(f"Parâmetros [bias, w1, w2, w3]: {melhor_modelo['parametros'].round(4)}")
print(f"MSE da melhor hipótese: {melhor_modelo['mse']:.4f}")

analise = """
O processo segue o princípio da ERM: cada hipótese é avaliada pelo MSE
nos dados de treinamento e a que apresenta menor erro é selecionada.
Como o risco real é desconhecido, o erro médio sobre as N amostras é
usado como aproximação. As 100 hipóteses são funções lineares com
parâmetros aleatórios, e a melhor é encontrada por força bruta.
Como H é pequeno e aleatório, o resultado pode não ser o ótimo global,
o que justifica o uso de algoritmos de otimização em problemas reais.
"""
print(analise)
