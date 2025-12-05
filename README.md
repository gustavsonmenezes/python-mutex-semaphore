# Implementação de Mutex e Semáforos em Python

Este projeto demonstra a implementação e a diferença entre os mecanismos de sincronização **Mutex (Mutual Exclusion)** e **Semáforos** na linguagem Python, com foco na resolução de problemas de concorrência de recursos em ambientes multi-threaded.

O objetivo é ilustrar como esses algoritmos garantem a integridade dos dados em uma **Seção Crítica**, prevenindo as indesejadas **Condições de Corrida** (Race Conditions).

## 📂 Estrutura do Projeto

O repositório contém os seguintes arquivos:

| Arquivo | Descrição |
| :--- | :--- |
| `mutex_example.py` | Implementação do Mutex (usando `threading.Lock`) para garantir que apenas uma thread acesse um contador compartilhado por vez. Inclui um teste que demonstra a Condição de Corrida quando o Mutex é omitido. |
| `semaphore_example.py` | Implementação do Semáforo de Contagem (usando `threading.Semaphore`) para limitar o acesso simultâneo a um recurso a um número predefinido de threads. |
| `relatorio_mutex_semaforo.md` | **Documentação Completa.** Contém a explicação detalhada da função de cada algoritmo, como eles resolvem a concorrência e uma análise comparativa, destacando as vantagens do Semáforo. |
| `README.md` | Este arquivo. |

## 🚀 Como Executar

Para rodar os exemplos, você precisa ter o **Python 3** instalado.

### Pré-requisitos

```bash
python3 --version
```

### 1. Executar o Exemplo de Mutex

O script `mutex_example.py` executa dois testes: um sem Mutex (que falha devido à Condição de Corrida) e um com Mutex (que garante o resultado correto).

```bash
python3 mutex_example.py
```

**Saída Esperada (Exemplo):**

```
--- Executando Teste: Incremento SEM Mutex ---
Valor final do contador: 13. (Esperado: 100)
!!! Condição de Corrida detectada. O valor está incorreto.

--- Executando Teste: Incremento COM Mutex ---
Valor final do contador: 100. (Esperado: 100)
Sucesso. O valor está correto.
```

### 2. Executar o Exemplo de Semáforo

O script `semaphore_example.py` demonstra o controle de acesso a um recurso limitado (capacidade de 3).

```bash
python3 semaphore_example.py
```

**Saída Esperada (Exemplo):**

A saída mostrará no máximo 3 threads acessando o recurso simultaneamente, enquanto as outras esperam:

```
--- Executando Teste de Semáforo de Contagem (Capacidade: 3) ---
Thread 1: Tentando acessar o recurso...
Thread 1: *** ACESSOU o recurso. Permissões restantes: 2 ***
Thread 2: Tentando acessar o recurso...
Thread 2: *** ACESSOU o recurso. Permissões restantes: 1 ***
Thread 3: Tentando acessar o recurso...
Thread 3: *** ACESSOU o recurso. Permissões restantes: 0 ***
Thread 4: Tentando acessar o recurso...
...
```

## 📝 Documentação e Análise

Para uma compreensão aprofundada dos conceitos, da diferença entre Mutex e Semáforo, e da análise de qual é o "melhor" algoritmo para diferentes cenários, consulte o relatório completo:

➡️ **[RELATÓRIO COMPLETO: Mutex e Semáforos](relatorio_mutex_semaforo.md)**

## 🤝 Contribuição

Sinta-se à vontade para abrir *issues* ou enviar *pull requests* para melhorar os exemplos ou a documentação.

---
*Desenvolvido por Gustavson Barros para fins educacionais.*
