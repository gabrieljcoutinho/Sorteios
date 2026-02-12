# PROJETO: SLIDER DINÂMICO & SISTEMA DE SORTEIO

Este repositório contém a integração de uma interface visual moderna (Slider/SVG) com uma lógica de backend para sorteio de elementos.

---

## 🛠 TECNOLOGIAS UTILIZADAS

* **Frontend**: HTML5, CSS3 (Flexbox/Animations) e JavaScript.
* **Gráficos**: SVG Low Poly com filtros de limpeza de borda (`edgeClean`).
* **Backend/Logic**: Python 3 para processamento de sorteios aleatórios.

---

## 🖼 ESTRUTURA DO INTERFACE

### 1. Slider Moderno
O slider utiliza uma lista de itens ativos e miniaturas (thumbnails) sincronizadas.
* **Navegação**: Botões de `prev` e `next` para controle manual.
* **Visual**: Conteúdo sobreposto com títulos dinâmicos e descrições.

### 2. Ilustração SVG
Uma figura geométrica complexa construída com polígonos simétricos, dividida entre os grupos `Izquierda` e `Derecha`, estilizada via classes CSS de `.st0` a `.st59`.

---

## 🎲 MÓDULO DE SORTEIO (PYTHON)

A lógica de seleção de itens ou participantes é feita através do script de sorteio. Ele garante que a escolha seja aleatória e sem repetições dentro do mesmo grupo.

```python
import random

# Lista de entrada
Alunos = ["Gabriel", "Gustavo", "Lucas", "Camila", "Joao", "Gabriela"]

# Sorteio de 3 itens sem repetição
sorteados = random.sample(Alunos, 3)

print(sorteados)
