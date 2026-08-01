# MBA Engenharia de Software - USP/Esalq

Repositorio pessoal para armazenar codigos, exercicios e materiais praticos das aulas do MBA em Engenharia de Software da USP/Esalq.

## Estrutura

```text
.
+-- aula-clean-arch/
|   +-- aula/
|   +-- referencial/
+-- aula-ddd/
|   +-- aula/
|   +-- referencial/
+-- aula-paradigmas/
|   +-- aula/
|   +-- referencial/
+-- .gitignore
+-- README.md
```

## Aulas

- `aula-clean-arch`: exemplos e exercicios de Arquitetura Limpa (Clean Architecture), com Python e Docker Compose.
- `aula-ddd`: exemplos de Domain-Driven Design, incluindo Value Objects, modelo de dominio e camada anticorrupcao.
- `aula-paradigmas`: exemplos de paradigmas de programacao imperativo, procedural, estruturado, orientado a objetos, funcional, logico, concorrente, declarativo e reativo.

## Como usar

Cada pasta de aula possui instrucoes proprias em seu respectivo `README.md` ou `readme.md`.

Para projetos com Docker Compose, entre na pasta correspondente e execute:

```bash
docker compose up -d
```

Para encerrar os containers:

```bash
docker compose down
```

## Git

Este repositorio deve ter apenas um controle Git: o `.git` da raiz. As pastas das aulas sao diretorios comuns dentro deste repositorio unico.

## Observacoes

Este repositorio e destinado a estudo e acompanhamento das aulas. Codigos de referencia, experimentos e anotacoes podem evoluir conforme o andamento do curso.
