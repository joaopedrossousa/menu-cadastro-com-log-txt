# 📋 Projeto: Cadastro de Pessoas no Terminal (ex115)

Este projeto é um sistema simples de **cadastro de pessoas** feito em **Python**, executado via terminal. Ele foi desenvolvido com fins educacionais, com base nos exercícios de prática do Curso em Vídeo (Mundo 3 – Python), explorando modularização, manipulação de arquivos e boas práticas de programação.

---

## 🧠 Funcionalidades

- 📄 **Cadastrar Pessoas**: registra nomes em um arquivo de texto.
- 📜 **Listar Pessoas Cadastradas**: exibe no terminal os nomes registrados.
- 🧹 **Limpar Log**: apaga o conteúdo do arquivo de cadastros.
- ❌ **Sair**: encerra o programa com segurança.

---

## 📁 Estrutura de Pastas

```
ex115/
├── main.py                         # Arquivo principal que inicia o sistema
├── logConsultas/
│   └── nomes.txt                   # Arquivo onde os nomes são armazenados
└── sysConsulta/
    ├── __init__.py
    └── menuConsulta.py            # Módulo com todas as funções de menu e lógica
```

---

## 🚀 Como executar

1. Clone ou baixe este repositório:
   ```bash
   git clone https://github.com/seu-usuario/ex115.git
   cd ex115
   ```

2. Execute o script principal:
   ```bash
   python main.py
   ```

---

## 🛠️ Requisitos

- Python 3.10 ou superior
- Terminal com suporte a entrada/saída padrão

---

## ✨ Aprendizados aplicados

- Modularização com `import`
- Manipulação de arquivos (`open`, leitura, escrita)
- Criação de menus em terminal
- Estrutura de decisão e tratamento de erros com `try-except`

---

## 📌 Observação

> O caminho absoluto do arquivo `nomes.txt` está definido como:
```python
raizPasta = "C:\\Users\\João Pedro Sousa\\Desktop\\Python\\Mundo3\\Exercícios\\ex115\\logConsultas\\nomes.txt"
```
É recomendável alterar para um **caminho relativo** para maior portabilidade:
```python
raizPasta = "logConsultas/nomes.txt"
```

---

## 📄 Licença

Este projeto é de uso educacional e está disponível sob a licença MIT. Sinta-se à vontade para estudar, modificar e compartilhar.
