# 📌 Análise de Algoritmos de Grafos Aplicados aos Estados Brasileiros

Este projeto implementa e analisa quatro algoritmos clássicos de grafos — **BFS, DFS, Dijkstra e Bellman-Ford** — aplicados a um grafo que representa os **27 estados do Brasil**, onde cada aresta contém a distância aproximada entre unidades federativas.

---

## 📁 Estrutura do Projeto
Algoritmos-Grafos/
│── main.py # Código principal contendo o grafo e os algoritmos
│── README.md # Este arquivo

---

## 🗺️ Representação do Grafo

- **27 vértices** (estados brasileiros)  
- **Arestas ponderadas** (distâncias aproximadas)
- **Grafo não direcionado**
- Armazenado em **lista de adjacência**

---

## ⚙️ Algoritmos Implementados

### 🔵 **BFS — Breadth-First Search**
- Explora o grafo por camadas  
- Garante o menor número de **arestas** até cada vértice  

### 🟣 **DFS — Depth-First Search**
- Exploração profunda  
- Implementado em duas versões:
  - Iterativa  
  - Recursiva  
- Não garante menor caminho, mas percorre todo o grafo  

### 🟢 **Dijkstra**
- Calcula o menor caminho ponderado  
- Funciona apenas com pesos positivos  
- Ideal para este grafo  

### 🔴 **Bellman-Ford**
- Aceita pesos negativos  
- Detecta ciclos negativos  
- Como todas as arestas são positivas:  
  → retorna os mesmos caminhos que Dijkstra

---

## 📊 Resultados Obtidos

### ✔️ **Menor caminho entre SP → AM**
Identificado por **Dijkstra** e **Bellman-Ford**:
SP → MS → MT → AM


### ✔️ **Comportamento dos Algoritmos**
- **BFS**: percorre vizinhos de SP primeiro  
- **DFS**: exploração profunda seguindo a ordem das adjacências  
- **Dijkstra/Bellman-Ford**: retornam os mesmos valores  

---

## ▶️ Como Executar

1. Tenha Python instalado  
2. Abra o projeto no VS Code  
3. No terminal execute:

```bash
python main.py

🧾 Créditos

Projeto desenvolvido como parte da disciplina de Teoria de Grafos utilizando Python.
