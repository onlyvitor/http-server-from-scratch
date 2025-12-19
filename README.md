# HTTP Server From Scratch (Python)

Servidor HTTP implementado **do zero**, utilizando **sockets TCP** da biblioteca padrão do Python, com foco em **compreensão real de protocolos de rede**, não em abstrações prontas.

Este projeto **não utiliza frameworks web** (`Flask`, `FastAPI`, `Django`) nem bibliotecas HTTP de alto nível.  
O objetivo é entender **como o HTTP realmente funciona por baixo**.

---

## Objetivo do Projeto

Construir um servidor HTTP funcional para:

- Compreender a **arquitetura cliente-servidor**
- Aplicar conceitos de **redes e protocolos**
- Entender como o **HTTP é transportado sobre TCP**
- Trabalhar diretamente com **sockets**
- Demonstrar domínio conceitual, não dependência de frameworks

Este projeto é **educacional**, mas escrito com mentalidade de engenharia.

---

## Conceitos Aplicados

### Sockets
- Uso direto da API `socket` do Python
- Criação de socket TCP (`AF_INET`, `SOCK_STREAM`)
- Binding de IP e porta
- Aceitação de múltiplas conexões
- Leitura e escrita de bytes na rede

---

### Protocolo TCP
- Comunicação confiável, orientada à conexão
- Garantia de ordem e integridade dos dados
- Base para o funcionamento do HTTP

> ⚠️ Observação: HTTP **não funciona sobre UDP**.  
> UDP é não confiável e não garante ordem — inviável para HTTP clássico.
> Protocolos modernos como **QUIC** usam UDP, mas isso é outra camada de complexidade.

---

### Protocolo HTTP (HTTP/1.1)

Implementação manual de conceitos como:

- Linha de requisição 

GET / HTTP/1.1

- Headers HTTP
- Separação entre headers e body (`\r\n\r\n`)
- Métodos HTTP (`GET`)
- Status codes (`200 OK`, `404 Not Found`)
- Corpo da resposta (HTML simples)

Nada disso é “mágica”. Tudo é **texto estruturado** trafegando por TCP.

---

# Como executar:

### 1-Criar ambiente virtual

```bash
python -m venv .venv
source .venv/bin/activate
```

### 2-Rodar servidor

```bash
python server.py
```

### 3-Executar o cliente
```bash
python client.py
```
