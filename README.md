📊 Análise Exploratória de Dados com Python
=
Sobre o projeto
=
Este projeto foi desenvolvido com o intuito de aprofundar, consolidar e comprovar meus conhecimentos na área de dados principalmente em Python, utilizando o pandas e o Mathplotlib

Foi realizada uma análise completa em um conjunto de dados no formato CSV, passando pelas etapas de limpeza, tratamento, exploração e visualização das informações. Todo o fluxo da 
aplicação é executado através do arquivo main.py.

Objetivos

Este projeto teve como principais objetivos:
  * Praticar manipulação de dados utilizando Pandas;
  * Realizar limpeza e tratamento de dados;
  * Desenvolver análises exploratórias (EDA);
  * Criar gráficos para facilitar a interpretação dos dados;
  * Organizar um projeto Python seguindo uma estrutura simples e reutilizável.

Tecnologias utilizadas
=
*  Python
*  Pandas
*  Matplotlib

Etapas desenvolvidas
=
1.Elaboração
=
Antes do início da análise, foi realizada a preparação do ambiente de desenvolvimento para garantir uma estrutura organizada e facilitar a execução do projeto.

As etapas iniciais incluíram:

*  criação do repositório no GitHub;
*  configuração do ambiente virtual (venv) para isolar as dependências do projeto;
* criação do arquivo .gitignore para evitar o versionamento de arquivos desnecessários, como a própria venv e arquivos temporários;
*  instalação das bibliotecas necessárias;
*  organização dos arquivos do projeto;
*  importação do conjunto de dados em formato CSV;
*  configuração do arquivo main.py, responsável por executar o fluxo completo da aplicação.

Essa etapa teve como objetivo organizar o projeto seguindo boas práticas de desenvolvimento em Python antes do início da limpeza, análise e visualização dos dados.

2.Limpeza dos dados
=
Durante esta etapa foram executados procedimentos como:

*  remoção de valores ausentes;
*  tratamento de dados inconsistentes;
*  ajuste de tipos de dados;
*  remoção de registros duplicados;
*  identificação de valores ausentes, sinalização e substituição pelo valor da mediana;
*  remoção de espaços extras e espaços no começo e final.

3.Análise exploratória
=
Foram realizadas análises utilizando a biblioteca Pandas para compreender melhor os dados.

Algumas análises desenvolvidas:
- Faturamento total
- Ticket médio
- Quantidade de vendas
- Clientes únicos
- Produtos mais vendidos
- Faturamento por categoria
- Faturamento por estado
- Segmentação de clientes
- Vendas por mês

4.Visualização
=

Foram gerados gráficos dos tópicos anteriores utilizando o mathplotlib, para facilitar a visualização

# Como executar

Clone o repositório

```bash
git clone https://github.com/pedroponcioborges/python-data-analysis.git
```

Instale as dependências

```bash
pip install -r requirements.txt
```

Execute

```bash
python main.py
```

---
# O que aprendi

> Usando os códigos e escrevendo eles na prática facilita o entendimento, além de ser uma boa forma de provar o conhecimento na área, principalmente para fixar os comandos do console do GIT que facilita muito o upload de arquivos no github.

Por exemplo:

- Organização de projetos em Python
- Manipulação de DataFrames com Pandas
- Utilização de funções para separar responsabilidades
- Criação de gráficos com Matplotlib
- Tratamento de dados antes da análise
