# API Usuários Flask

## Objetivo

Esta API permite cadastrar, listar, buscar, atualizar e remover usuários. O projeto foi criado para praticar os métodos HTTP, os códigos de status, a validação de dados e a organização de uma API REST com Flask.

Os usuários são armazenados em uma lista na memória. Por isso, os dados voltam ao estado inicial quando o servidor é reiniciado.

## Tecnologias utilizadas

- Python
- Flask 3.1.3
- python-dotenv 1.2.3
- JSON
- Git
- Postman para os testes HTTP

## Execução local

1. Crie o ambiente virtual:

```powershell
python -m venv .venv
```

2. Ative o ambiente virtual no PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

3. Instale as dependencias:

```powershell
python -m pip install -r requirements.txt
```

4. Inicie o servidor:

```powershell
python app.py
```

A API ficará disponível em:

```text
http://127.0.0.1:5000
```

## Padrão das respostas

Todas as respostas utilizam as mesmas chaves:

```json
{
  "success": true,
  "message": "Descrição do resultado.",
  "data": {}
}
```

Nos erros, `success` recebe `false` e `data` recebe `null`.

## Endpoints

| Método | Endpoint | Função | Sucesso | Erros previstos |
|---|---|---|---|---|
| GET | `/` | Verificar o servidor | 200 | — |
| GET | `/users` | Listar usuários | 200 | — |
| GET | `/users/<id>` | Buscar usuário por ID | 200 | 404 |
| POST | `/users` | Cadastrar usuário | 201 | 400 |
| PUT | `/users/<id>` | Atualizar usuário | 200 | 400 e 404 |
| DELETE | `/users/<id>` | Remover usuário | 200 | 404 |

## Exemplos de uso

### Cadastrar um usuário

```http
POST /users
Content-Type: application/json
```

```json
{
  "name": "Larissa Melo",
  "email": "larissa.melo@example.com"
}
```

Resposta de sucesso — `201 Created`:

```json
{
  "success": true,
  "message": "Usuário cadastrado com sucesso.",
  "data": {
    "id": 3,
    "name": "Larissa Melo",
    "email": "larissa.melo@example.com"
  }
}
```

Resposta sem nome ou e-mail — `400 Bad Request`:

```json
{
  "success": false,
  "message": "Nome e e-mail são obrigatórios.",
  "data": null
}
```

### Listar os usuários

```http
GET /users
```

Retorno esperado: `200 OK` com a lista dentro de `data`.

### Buscar um usuário

```http
GET /users/1
```

Retorno esperado: `200 OK`. Um ID inexistente retorna `404 Not Found`.

### Atualizar um usuário

```http
PUT /users/1
Content-Type: application/json
```

```json
{
  "name": "Marina Costa",
  "email": "marina.costa@example.com"
}
```

Retorno esperado: `200 OK`. Nome ou e-mail ausente retorna `400 Bad Request`.

### Remover um usuário

```http
DELETE /users/1
```

Retorno esperado: `200 OK`. Um ID inexistente retorna `404 Not Found`.
