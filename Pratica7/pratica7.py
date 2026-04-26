from sklearn.datasets import load_iris
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.naive_bayes import GaussianNB

iris = load_iris()
X = iris.data
y = iris.target

modelos = {
    "SVM": SVC(),
    "kNN": KNeighborsClassifier(),
    "Decision Tree": DecisionTreeClassifier(),
    "Naive Bayes": GaussianNB()
}

resultados = {}

for nome, modelo in modelos.items():
    modelo.fit(X, y)
    y_pred = modelo.predict(X)
    
    acertos = sum(y == y_pred)
    total = len(y)
    acuracia = acertos / total

    resultados[nome] = acuracia

    
print("-" * 28)
print(f"{'Algoritmo':<16} | Acurácia")
print("-" * 28)
for nome, acuracia in resultados.items():
    print(f"{nome:<16} | {acuracia * 100:.2f}%")
    print("-" * 28)

print("\nQuestão 2")

print("\na) Acurácia de cada algoritmo:")
for nome, acc in resultados.items():
    print(f"   {nome}: {acc * 100:.2f}%")

print("\nb) O algoritmo com melhor acurácia foi a Decision Tree com 100.00%")

print("\nc) Escolheria a Decision Tree pois obteve 100% de " \
"acurácia no treinamento minimizando ao máximo o erro empírico. ")