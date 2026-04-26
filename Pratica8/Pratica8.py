from sklearn.datasets import load_breast_cancer
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
print("Questão 1:")
print("")

data = load_breast_cancer()
matriz = data.data
vetor_alvo = data.target
nomes_atributos = data.feature_names
nomes_classes = data.target_names
descricao = data.DESCR

print("Matriz de dados (shape):", matriz.shape)
print("Vetor alvo (shape):", vetor_alvo.shape)
print("Nomes dos atributos:", nomes_atributos)
print("Nomes das classes:", nomes_classes)
print("Descrição textual:\n", descricao)
df = pd.DataFrame(matriz, columns=nomes_atributos)
df['target'] = vetor_alvo
print("\nDataFrame:")
print(df)

maligno = (df['target'] == 0).sum()
benigno = (df['target'] == 1).sum()

print("""
D)

a) Objetivo do problema:
Prever se um tumor de mama é maligno ou benigno com base em
características extraídas de imagens de biópsias.

b) Classificação ou regressão?
Classificação. A variável alvo assume apenas dois valores
discretos: 0 (maligno) e 1 (benigno).

c) Classes do problema:
Existem 2 classes:
  0 - maligno: tumor cancerígeno.""")
print(f"      Total de amostras: {maligno}")
print("""  1 - benigno: tumor não cancerígeno.""")
print(f"      Total de amostras: {benigno}")

print("""
d) O que representa cada amostra?
Cada amostra representa o exame de biópsia de um tumor de mama
de uma paciente, com seu respectivo diagnóstico como alvo.
""")

print("-" * 60)
print("Questão 2:")
print("")

print("A) Primeiras linhas:\n")
print(df.head())

print("\nB) Tipos de dados:\n")
print(df.dtypes)

print("\nC) Estatísticas descritivas:\n")
print(df.describe())

print("\nD) Análise de escala:")
print("Mínimos:\n", df.min())
print("\nMáximos:\n", df.max())

print("""
E)

a) Todas as variáveis preditoras são numéricas?
Sim. Todas as 30 variáveis preditoras são float64.

b) Por que é importante entender a escala dos atributos?
Algoritmos como KNN e SVM são sensíveis à escala. Atributos
com amplitude maior dominam os cálculos, prejudicando o modelo.

c) O que média, desvio padrão, mínimo e máximo informam?
Média: valor central. Desvio padrão: dispersão. Mínimo e máximo:
amplitude total e possíveis outliers.

d) A variável alvo deve ser tratada como os preditores?
Não. O target é um rótulo de classe e deve ser analisado
separadamente, verificando o balanceamento entre as classes.
""")

print("-" * 60)
print("Questão 3:")
print("")

print("A) Valores possíveis da variável alvo:")
print(df['target'].unique())
print(df['target'].value_counts())

print("""
B) Por que é classificação supervisionada?
Cada amostra possui um rótulo conhecido (0 ou 1) e o modelo
aprende a prever a classe de novos dados com base nesses rótulos.

C)

a) O que caracteriza classificação?
A variável alvo assume valores discretos (categorias).

b) O que caracteriza regressão?
A variável alvo assume valores contínuos, como preço ou temperatura.

c) Por que não é regressão?
O alvo só assume 0 ou 1, valores discretos, não contínuos.

d) Exemplos reais:
Classificação: detectar spam em e-mails.
Regressão: prever o preço de um imóvel.
""")

print("-" * 60)
print("Questão 4:")
print("")

X = df.drop(columns=['target'])

print("A) Valores ausentes por coluna:\n")
print(X.isnull().sum())
print(f"\nTotal de valores ausentes: {X.isnull().sum().sum()}")

print("""
B) Não há valores ausentes, nenhum tratamento é necessário.
Caso houvesse, as estratégias seriam:
  Remoção:                  df.dropna()
  Substituição pela média:  df.fillna(df.mean())
  Substituição pela mediana: df.fillna(df.median())

C)

a) O dataset possui valores ausentes?
Não. Todas as 30 colunas têm 569 entradas completas.

b) Diferença entre eliminar e substituir?
Eliminar remove a amostra inteira. Substituir mantém a amostra
e preenche o campo com um valor estimado.

c) Quando a média não é a melhor escolha?
Quando há outliers, pois eles distorcem a média.

d) Por que a mediana pode ser mais adequada?
A mediana é robusta a outliers, representando o valor central real.

e) Riscos de remover muitas amostras?
Perda de informação, possível viés no modelo e menor desempenho.
""")

print("-" * 60)
print("Questão 5:")
print("")

corr = X.corr()

print("A) Matriz de correlação (primeiros 5x5):\n")
print(corr.iloc[:5, :5].round(2))

print("\nB) Gerando mapa de calor...\n")
plt.figure(figsize=(14, 10))
sns.heatmap(corr, annot=False, cmap='coolwarm')
plt.title('Mapa de Calor - Correlação')
plt.tight_layout()
plt.savefig('heatmap.png', dpi=150)
plt.close()
print("Salvo em heatmap.png")

print("\nC) Pares com correlação > 0.9:\n")
for i in range(len(corr.columns)):
    for j in range(i + 1, len(corr.columns)):
        val = corr.iloc[i, j]
        if abs(val) > 0.9:
            print(f"  {corr.columns[i]} x {corr.columns[j]}: {round(val, 3)}")

print("""
D) Atributos muito correlacionados carregam informações parecidas,
sendo potencialmente redundantes e desnecessários juntos no modelo.

E)

a) O que significa alta correlação?
As variáveis variam juntas: quando uma sobe, a outra também
tende a subir (positiva) ou descer (negativa).

b) Correlação implica causalidade?
Não. Correlação é associação estatística, não causa e efeito.

c) Por que atributos correlacionados são redundantes?
Porque fornecem informações semelhantes sem acrescentar nada novo.

d) Limitações da correlação como critério?
Detecta apenas relações lineares e não garante relevância preditiva.
""")

print("-" * 60)
print("Questão 6:")
print("")
corr_target = df.corr()['target'].drop('target').abs().sort_values(ascending=False)

print("A) Correlação com a variável alvo:\n")
print(corr_target.round(3))
selecionados = corr_target[corr_target >= 0.5].index.tolist()
print(f"\nAtributos selecionados (correlação >= 0.5): {len(selecionados)}")
print(selecionados)
para_remover = []
for i in range(len(selecionados)):
    for j in range(i + 1, len(selecionados)):
        a1 = selecionados[i]
        a2 = selecionados[j]
        if abs(corr.loc[a1, a2]) > 0.95:
            
            if corr_target[a1] < corr_target[a2]:
                if a1 not in para_remover:
                    para_remover.append(a1)
            else:
                if a2 not in para_remover:
                    para_remover.append(a2)

atributos_finais = [a for a in selecionados if a not in para_remover]
df_selecionado = df[atributos_finais + ['target']].copy()

print(f"\nApós remover redundantes: {len(atributos_finais)} atributos")
print(f"Dimensão final: {df_selecionado.shape}")

print("""
D) Mantivemos atributos com correlação >= 0.5 com o target e
removemos os redundantes (correlação > 0.95 entre si), priorizando
sempre o de maior correlação com a variável alvo.

E)

a) O que é seleção de atributos?
Escolher um subconjunto das variáveis originais que melhor
contribui para a predição.

b) Irrelevantes vs redundantes?
Irrelevantes: sem relação com o alvo.
Redundantes: relevantes, mas com informação duplicada.

c) Por que a seleção preserva o significado original?
Os atributos selecionados continuam sendo as mesmas variáveis
originais, com interpretação intacta.

d) Vantagens?
Menor custo computacional, modelos mais simples e menos overfitting.
""")

print("-" * 60)
print("Questão 7:")
print("")

print("A) Desvio padrão dos atributos originais (escala variada):\n")
print(X.std().round(3))
scaler = StandardScaler()
X_pad = scaler.fit_transform(X)
X_pad_df = pd.DataFrame(X_pad, columns=X.columns)

print("\nB) Padronização aplicada com StandardScaler (z-score).\n")

print("C) Após padronização:")
print(f"  Média geral:         {X_pad_df.mean().mean():.6f}")
print(f"  Desvio padrão geral: {X_pad_df.std().mean():.6f}")

print("""
D)

a) O que é padronizar?
Transformar cada atributo para média 0 e desvio padrão 1.

b) Por que é importante antes do PCA?
O PCA é baseado em variância. Sem padronização, atributos com
maior escala dominam os componentes gerados.

c) Todo algoritmo exige padronização?
Não. Árvores de decisão e Random Forest são invariantes à escala.
KNN, SVM e PCA exigem padronização.

d) Diferença de interpretação?
Dados originais têm unidades reais (mm, mg...). Dados padronizados
são expressos em desvios padrão em relação à média.
""")

print("-" * 60)
print("Questão 8:")
print("")
pca_full = PCA()
pca_full.fit(X_pad)
var_exp = pca_full.explained_variance_ratio_

print("A) PCA aplicado aos dados padronizados.\n")

print("B) Variância explicada por componente:\n")
acumulado = 0
for i, v in enumerate(var_exp[:10]):
    acumulado += v
    print(f"  PC{i+1}: {v*100:.2f}%  (acumulado: {acumulado*100:.2f}%)")
pca2 = PCA(n_components=2)
X_pca2 = pca2.fit_transform(X_pad)

pca3 = PCA(n_components=3)
X_pca3 = pca3.fit_transform(X_pad)

print(f"\nC) PCA com 2 componentes: variância = {pca2.explained_variance_ratio_.sum()*100:.2f}%")
print(f"   PCA com 3 componentes: variância = {pca3.explained_variance_ratio_.sum()*100:.2f}%")

print(f"\nD) Dimensão original:      {X_pad.shape}")
print(f"   Dimensão com 2 comp.:   {X_pca2.shape}")
print(f"   Dimensão com 3 comp.:   {X_pca3.shape}")
plt.figure(figsize=(8, 5))
plt.plot(range(1, len(var_exp) + 1), np.cumsum(var_exp) * 100, marker='o', markersize=4)
plt.axhline(y=95, color='r', linestyle='--', label='95%')
plt.xlabel('Número de Componentes')
plt.ylabel('Variância Explicada Acumulada (%)')
plt.title('PCA - Variância Explicada Acumulada')
plt.legend()
plt.tight_layout()
plt.savefig('pca_variancia.png', dpi=150)
plt.close()
print("\nGráfico salvo em pca_variancia.png")

print("""
E)

a) O que é PCA?
Técnica que transforma os dados em novos eixos (componentes)
que capturam o máximo de variância, reduzindo a dimensionalidade.

b) Por que PCA é extração e não seleção?
Os componentes são combinações lineares de todos os atributos,
ou seja, são variáveis novas, não um subconjunto das originais.

c) O que é variância explicada?
A proporção da variação total dos dados capturada por cada
componente. Quanto maior, mais informação é retida.

d) O que se perde e o que se ganha?
Perde-se: interpretabilidade das variáveis originais.
Ganha-se: menos dimensões, menos ruído e dados mais compactos.
""")

print("-" * 60)
print("Questão 9:")
print("")

print("A) Comparação:")
print(f"   Seleção de atributos:  {len(atributos_finais)} atributos originais mantidos")
print(f"   PCA com 2 componentes: {X_pca2.shape[1]} componentes sintéticos")
print(f"   PCA com 3 componentes: {X_pca3.shape[1]} componentes sintéticos")

print("""
B) Na seleção, os atributos mantidos são variáveis reais com
significado claro. No PCA, os componentes são matemáticos e
não têm interpretação direta.

C)

a) Diferença entre seleção e extração?
Seleção escolhe variáveis existentes. Extração cria variáveis novas.

b) Em qual o significado original é preservado?
Na seleção de atributos.

c) Em qual surgem novas representações?
No PCA, com os componentes principais.

d) Quando usar seleção?
Quando a interpretabilidade é essencial, como em diagnósticos
médicos onde é preciso explicar as decisões do modelo.

e) Quando usar PCA?
Quando o objetivo é reduzir muito a dimensionalidade mantendo
o máximo de variância, especialmente para visualização em 2D/3D.
""")
