# 🧮 Projeto Calculadora Interativa

Este repositório contém o projeto de uma calculadora interativa via terminal desenvolvido em duas versões: **Python** e **Shell Script (Bash)**. O objetivo do projeto é consolidar conceitos de lógica de programação, estruturas condicionais, laços de repetição e tratamento de dados.

---

## 🐍 Explicação do Código em Python

O arquivo `calculadora.py` foi desenvolvido em Python 3 e conta com uma estrutura robusta para interagir com o usuário de forma contínua. 

### Principais Componentes e Lógica:

* **Laço de Repetição (`while True`):** Todo o programa está encapsulado dentro de um loop infinito. Isso permite que o usuário realize quantas operações desejar sem que o programa feche sozinho após um único cálculo.
* **Entrada e Conversão de Dados (`input` e `float`):** O script solicita dois números ao usuário. Como a função `input()` recebe os dados como texto (string), o código utiliza `float(num1)` e `float(num2)` para convertê-los em números decimais, permitindo operações com pontos flutuantes.
* **Menu de Opções:** Exibe na tela um menu numerado de 1 a 4 para a escolha da operação matemática.
* **Estrutura Condicional (`if / elif / else`):** Avalia a opção digitada pelo usuário e executa a operação correspondente (Soma, Subtração, Multiplicação ou Divisão).
* **Proteção contra Divisão por Zero:** Na opção 4 (Divisão), o código verifica se o segundo número é diferente de zero (`if num2 != 0`). Caso seja zero, o programa exibe uma mensagem de erro customizada em vez de quebrar a execução do sistema.
* **Critério de Parada:** Ao final de cada cálculo, o programa pergunta se o usuário deseja continuar. Se o usuário digitar qualquer coisa diferente de "s" (ou "S"), o comando `break` é acionado e o laço é encerrado.

---

## 🐚 Como Executar o Arquivo `.sh` (Bash)

O arquivo `calculadora.sh` é uma versão simplificada em Shell Script criada para rodar de forma rápida em ambientes Unix (Linux, macOS ou Git Bash no Windows).

### Passo a Passo para Execução:

1. Abra o terminal e navegue até a pasta onde o arquivo `calculadora.sh` está localizado.
2. Conceda a permissão de execução para o arquivo com o comando:
   ```bash
   chmod +x calculadora.sh
   ./executar.sh