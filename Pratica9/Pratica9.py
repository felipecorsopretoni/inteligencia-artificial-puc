import numpy as np
import matplotlib.pyplot as plt

# Semente para reprodutibilidade
np.random.seed(42)

# a) Gerar dados sintéticos 
def gerar_dados(peso=2.5, vies=1.0, desvio=5.7, num_amostras=100):
    """Gera n amostras sintéticas com y = w*x + b + ruído."""
    entrada = np.random.uniform(0, 10, num_amostras)
    ruido = np.random.normal(0, desvio, num_amostras)
    saida = peso * entrada + vies + ruido
    return entrada, saida

# b) Estimar parâmetros pelo Método dos Mínimos Quadrados
def calcular_parametros(entrada, saida):
    media_x = np.mean(entrada)
    media_y = np.mean(saida)
    numerador   = np.sum((entrada - media_x) * (saida - media_y))
    denominador = np.sum((entrada - media_x) ** 2)
    peso_est = numerador / denominador
    vies_est = media_y - peso_est * media_x
    return peso_est, vies_est

# c) Realizar predições
def calcular_predicao(entrada, peso, vies):
    return peso * entrada + vies

# d) Métricas de erro
def calcular_mse(saida_real, saida_pred):
    return np.mean((saida_real - saida_pred) ** 2)

def calcular_rmse(saida_real, saida_pred):
    return np.sqrt(calcular_mse(saida_real, saida_pred))

def calcular_mae(saida_real, saida_pred):
    return np.mean(np.abs(saida_real - saida_pred))

# e) Gráfico
def exibir_grafico(entrada, saida_real, saida_pred, peso_est, vies_est):
    plt.figure(figsize=(8, 5))
    plt.scatter(entrada, saida_real, color='steelblue', alpha=0.6, label='Dados reais')
    entrada_ord = np.sort(entrada)
    plt.plot(entrada_ord, peso_est * entrada_ord + vies_est, color='tomato', linewidth=2,
             label=f'Reta ajustada: y = {peso_est:.4f}x + {vies_est:.4f}')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title('Regressão Linear Simples — Mínimos Quadrados')
    plt.legend()
    plt.tight_layout()
    plt.savefig('grafico_regressao.png', dpi=150)
    plt.show()
    print("Gráfico salvo em grafico_regressao.png")

if __name__ == "__main__":
    entrada, saida_real = gerar_dados()

    peso_est, vies_est = calcular_parametros(entrada, saida_real)
    print(f"Parâmetros reais  → w = 2.5000 | b = 1.0000")
    print(f"Parâmetros estimados → w = {peso_est:.4f} | b = {vies_est:.4f}")

    saida_pred = calcular_predicao(entrada, peso_est, vies_est)

    mse  = calcular_mse(saida_real, saida_pred)
    rmse = calcular_rmse(saida_real, saida_pred)
    mae  = calcular_mae(saida_real, saida_pred)
    print(f"\nMétricas de erro:")
    print(f"  MSE  = {mse:.4f}")
    print(f"  RMSE = {rmse:.4f}")
    print(f"  MAE  = {mae:.4f}")

    exibir_grafico(entrada, saida_real, saida_pred, peso_est, vies_est)