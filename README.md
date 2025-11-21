# Sistema de Estoque — Atividades Guiadas (Módulo 2)

Este repositório contém o desenvolvimento das atividades propostas no **Estudo Dirigido — Módulo 2**, envolvendo práticas fundamentais de programação aplicada a sistemas de controle de estoque.

---

## 📌 Atividade 1 — Cadastro e Validação de Itens

### Objetivo
Criar um sistema para cadastrar itens com:
- **Nome**
- **Código**
- **Quantidade**

### Requisitos
- Receber dados via `input()`.
- Validar se a quantidade é um inteiro positivo.
- Armazenar itens em uma **lista de dicionários**.

### Funções Esperadas
- `ler_item()`
- `validar_quantidade(qtd)`
- `salvar_item(lista, item)`
- `mostrar_estoque()`

### Extra
- Permitir cadastro contínuo até o usuário digitar **"sair"**.

---

## 📌 Atividade 2 — Verificação de Reposição Automática

### Objetivo
Identificar itens que precisam de reposição com base em:
- `qtd_atual`
- `qtd_minima`

### Funções Esperadas
- `verificar_reposicao(item)`
- `listar_alertas(estoque)`

### Extra
- `enviar_alerta_email(item)` (simulado com `print`)
- Exibir total de itens:
  - **Críticos**
  - **Dentro do limite**

---

## 📌 Atividade 3 — Entrada e Saída de Produtos

### Objetivo
Simular movimentações de entrada e saída de produtos via terminal.

### Requisitos
- Exibir menu com opções:
  - Entrada
  - Saída
  - Exibição do estoque
  - Sair
- Atualizar o estoque conforme a operação.

### Funções Esperadas
- `mostrar_menu()`
- `registrar_movimento(estoque, operacao)`
- `mostrar_estoque()`

### Extra
- Registrar log das operações.
- Simular leitura RFID com código gerado automaticas

---

## 📚 Finalidade
Este estudo tem como objetivo desenvolver habilidades práticas de:
- Estruturas de dados (listas e dicionários)
- Modularização de código
- Validações e regras de negócio
- Simulação de processos reais de controle de estoque

---

## 📄 Autor
Estudo baseado no conteúdo fornecido no arquivo *Estudo Dirigido_001_modulo2.pdf*.
