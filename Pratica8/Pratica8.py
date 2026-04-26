from sklearn.datasets import load_breast_cancer
import pandas as pd
import numpy as np


print("Questão 1: ")
print("")
data = load_breast_cancer(as_frame=True)

feature_names = data.feature_names
target_names = data.target_names
description = data.DESCR
df = data.frame
print(df)

maligno = (df['target'] == 0).sum()
benigno = (df['target'] == 1).sum()

print("""
      
D)
      
a) OBJETIVO DO PROBLEMA
O objetivo é prever se um tumor de mama é maligno ou benigno
com base em características extraídas de imagens de biópsias,
como raio, textura, perímetro e área das células. O objetivo é
auxiliar no diagnóstico médico de forma automatizada.
""")

print("""
b) CLASSIFICAÇÃO OU REGRESSÃO?
É uma tarefa de classificação binária. A variável alvo (target)
assume apenas dois valores discretos: 0 (maligno) e 1 (benigno).
""")

print(f"""
c) CLASSES DO PROBLEMA
Existem 2 classes no problema:

  0 - malignant (maligno): tumor cancerígeno que pode invadir
      tecidos vizinhos. Total de amostras: {maligno}

  1 - benign (benigno): tumor não cancerígeno, sem risco de
      invasão. Total de amostras: {benigno}
""")

print("""
d) O QUE REPRESENTA CADA AMOSTRA?
Cada amostra representa o exame de biópsia de um tumor de mama
de uma paciente. A variável alvo indica o diagnóstico
final: maligno (0) ou benigno (1).
""")

print("-"*60)
print("Questão 2: ")
print("")
print("A)\n")
print(df.head())
print("\n" + "-"*20)
print("B)\n")
print(df.info())
print("\n" + "-"*20)
print("C)\n")
print(df.describe())
print("\n" + "-"*20)
print("D) Sim, existem variáveis com amplitudes muito distintas.")
print("-"*60)
print("E)\n")
print("a) Todas as variáveis preditoras são numéricas?\n\nSim. Todas as 30 variáveis preditoras são do tipo float64, valores numéricos contínuos. Não há variáveis categóricas.\n")
print("b) Por que é importante compreender a escala dos atributos?\n\nAlgoritmos como KNN e SVM são sensíveis à escala. Atributos com amplitudes maiores dominam o cálculo, prejudicando o modelo. Por isso é necessário normalizar ou padronizar os dados antes do treinamento.\n")
print("c) O que média, desvio padrão, mínimo e máximo informam?\n\nMédia: valor central do atributo. Desvio padrão: dispersão dos valores. Mínimo e máximo: amplitude total e possíveis outliers. Juntos, ajudam a entender a distribuição e identificar atributos que precisam de tratamento.\n")
print("d) A variável alvo deve ser tratada como os atributos preditores?\n\nNão. O target representa um rótulo de classe, não uma medida contínua. Ele é analisado separadamente com value_counts() para verificar o balanceamento do dataset, e não deve ser normalizado.\n")
print("-"*60)