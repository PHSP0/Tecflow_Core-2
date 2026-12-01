# TechFlow Core

O **TechFlow Core** é um sistema de gerenciamento de demandas desenvolvido em Python para o Projeto Final SENAI. A aplicação utiliza uma interface de linha de comando (CLI) para cadastrar, consultar, atualizar, excluir e acompanhar demandas, mantendo os registros em arquivo local.

O projeto foi pensado para funcionar em computadores de laboratório com recursos limitados, sem exigir instalação de frameworks ou bibliotecas de terceiros. As integrações com serviços externos são opcionais: quando a conexão não está disponível, o sistema deve informar a indisponibilidade e permitir o uso das funcionalidades locais.

## Arquitetura e Estrutura de Arquivos

Estrutura esperada na raiz do projeto:

```text
main.py
gerenciador_demandas.py
integracoes_api.py
utils.py
testes_techflow.py
demandas.json
relatorio_demandas.csv
README.md
KANBAN.md
```
`main.py` Inicializa a aplicação e apresenta o menu principal da CLI. 
`gerenciador_demandas.py` Implementa o CRUD, a persistência em JSON, o relatório gerencial e a exportação CSV. 
`integracoes_api.py` Realiza consultas externas, como ViaCEP e cotação do dólar, usando recursos nativos do Python.
`utils.py` Reúne funções auxiliares, como validações, formatação de CEP e apresentação do terminal.
`testes_techflow.py` Contém testes automatizados com `unittest` para verificar funções críticas.
`demandas.json` Armazena localmente as demandas para que permaneçam disponíveis após o encerramento do programa. É criado durante o uso.
`relatorio_demandas.csv` Arquivo de exportação das demandas, gerado pela opção correspondente do menu.
`README.md` Documentação de instalação, execução e funcionalidades. 
`KANBAN.md` Acompanhamento do andamento das etapas do projeto. 

## Requisitos Técnicos e Segurança

Python instalado no computador.
Não há dependências externas nem necessidade de `pip install`.
O projeto utiliza módulos da biblioteca padrão do Python, como `json`, `csv`, `urllib`, `re`, `unittest` e, quando incluído nas rotinas de normalização/validação, `unicodedata`.
A aplicação foi estruturada para validar entradas, rejeitar campos obrigatórios vazios e impedir IDs duplicados.
As consultas externas devem possuir tratamento de falhas de conexão e respostas inválidas, permitindo que as funções locais continuem disponíveis (fallback offline).
Os dados são persistidos em `demandas.json`; recomenda-se manter cópias de segurança desse arquivo.
A exportação CSV usa separador `;` e codificação `utf-8-sig`, favorecendo a abertura em versões do Excel configuradas para português.

O projeto adota práticas básicas de validação de entrada, tratamento de exceções e uso de bibliotecas padrão. Isso não representa certificação OWASP nem auditoria formal de segurança. As recomendações OWASP devem ser avaliadas conforme os riscos e requisitos reais da aplicação.

## Como Executar

Abra o terminal na pasta `TECHFLOW_PHSP`.

### Iniciar o sistema

No Windows, utilize um dos comandos:

```bash
py main.py
```

ou

```bash
python main.py
```

### Executar os testes automatizados

```bash
py testes_techflow.py
```

ou

```bash
python testes_techflow.py
```

## Funcionalidades Implementadas

O menu principal disponibiliza as seguintes opções:

1. **Cadastrar Demanda** — registra uma demanda com título, solicitante, prioridade e dados de localização.
2. **Listar Demandas** — apresenta as demandas armazenadas.
3. **Buscar Demanda** — localiza uma demanda pelo ID ou título.
4. **Atualizar Status** — altera o status de uma demanda existente.
5. **Excluir Demanda** — remove uma demanda pelo ID.
6. **Consultar Dólar** — consulta a cotação por meio de uma API externa, quando há conexão.
7. **Relatório Gerencial** — exibe totais por status e prioridade e percentual de conclusão.
8. **Exportar para CSV** — gera `relatorio_demandas.csv`, compatível com configurações regionais do Excel em português.

A opção `0 - Sair` encerra a aplicação.