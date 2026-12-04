# IF_API
Este repositório contém os códigos desenvolvidos no projeto: Sistema de Irrigação do HortIf: Análise, Implantação e Monitoramento de uma Solução Automatizada para a Sustentabilidade Hídrica e Produtiva. Além disso, o README será utilizado como "Diário de Programação"

### Resumo do Projeto
Este projeto visa desenvolver um sistema automatizado de irrigação para a Horta Agroflorestal (HortIf) do IFSP-Campus Registro, visando a vulnerabilidade do manejo hídrico manual durante recessos e fins de semana, que compromete a produtividade das culturas devido ao estresse hídrico. A solução proposta integra tecnologias IoT com o método de Penman-Monteith (FAO) para o cálculo preciso da Evapotranspiração da Cultura (ET0), garantindo uma reposição hídrica eficiente através de uma API desenvolvida em Python que gerencia a comunicação entre sensores meteorológicos, o sistema de controle e um dashboard web responsivo para monitoramento em tempo real. Além de otimizar o uso de recursos, o projeto possui uma forte dimensão socioeducativa ao servir como laboratório pedagógico multidisciplinar, com previsão de conclusão para outubro de 2026, quando serão validados os dados quantitativos de consumo e a eficiência do sistema em garantir a saúde vegetal e a estabilidade produtiva do espaço agroflorestal.

# Estrutura do Repositório

Guia rápido para quem for continuar o projeto. Os comandos devem ser executados a partir da **raiz** do repositório.

### Fluxo dos dados

```mermaid
flowchart TD
    A[Open-Meteo<br/>dados meteorológicos por hora] --> B[app/data.py<br/>busca e tratamento]
    B --> C[app/calculo.py<br/>Penman-Monteith: ET0 e ETc]
    C --> D[app/pipeline.py<br/>junta tudo + cache de 10 min]
    D --> E[app/main.py<br/>API FastAPI no Render]
    D --> F[scripts/gerar_dados.py<br/>gera dados.json]
    F --> G[GitHub Actions<br/>atualiza a cada hora]
    E --> H[Dashboard<br/>index.html + script.js + style.css]
    G --> H
    E --> I[scripts/medir_latencia.py<br/>saidas/resultados_latencia.csv]
```

### Pastas e arquivos

```text
IF_API/
├── app/                      # API e cálculo (núcleo do sistema)
│   ├── __init__.py
│   ├── main.py               # rotas: /saude, /clima/diario, /clima/horario, /irrigacao/etc, /diagnostico
│   ├── pipeline.py           # processar_clima(): orquestra busca, tratamento, ET0/ETc e cache
│   ├── data.py               # busca na Open-Meteo, tratamento e agregação diária
│   └── calculo.py            # Penman-Monteith (ET0), ETc = ET0 x Kc, Kc por cultura
├── scripts/                  # ferramentas executadas manualmente ou pelo Actions
│   ├── gerar_dados.py        # gera o dados.json da dashboard
│   └── medir_latencia.py     # mede tempo de resposta da API
├── docs/                  # localização dos arquivos da dashboard 
│   ├── index.html                # dashboard (GitHub Pages)
│   ├── script.js                 # lógica da dashboard
│   ├── style.css                 # estilo da dashboard
│   └── dados.json                # dados lidos pela dashboard
├── saidas/                   # resultados gerados (CSV, XLSX)
├── .github/workflows/
│   └── atualizar-dados.yml   # rotina horária que atualiza o dados.json
├── requirements.txt          # dependências Python
└── README.md                 # este diário
```


### Comandos principais

| Ação | Comando |
|---|---|
| Instalar dependências | `python -m pip install -r requirements.txt` |
| Rodar a API localmente | `python -m uvicorn app.main:app --reload` (documentação em `/docs`) |
| Gerar o `dados.json` | `python -m scripts.gerar_dados` |
| Medir latência | `python -m scripts.medir_latencia URL 5` |
| Start Command no Render | `python -m uvicorn app.main:app --host 0.0.0.0 --port $PORT` |

> Os imports dentro de `app/` usam o prefixo `app.` (ex.: `from app.pipeline import processar_clima`). Por isso os comandos usam `python -m` na raiz.

# Diário do Projeto

<details>
    <summary> 05/08/2026 </summary>

- Abertura do Repositório     
- Ainda sem programação: Foco total na leitura de artigos e na produção do artigo para a Fecivale.
</details>


<details>
    <summary> 13/09/2026 </summary>

- inserção de ambiente virtual para biblioteca
- instalação do uv
- instalação do FAST API 

- Justificativa:
    -  A aplicação do FAST API justifica-se pelo fato de que ele poderá permitir uma integração mais fácil ao microcontrolador da horte, sem haver necessidade de grandes alterações na programação do sistema ja pronto
    - Será realizado uma integração com o Google Sheets da estação meteorologica através do Google AppScripts

</details>

<details>
    <summary> 15 e 16/09/2026 </summary>

- criação de pasta 'calculo.py' para calcular a evapotranspiração
- criação de pasta 'teste.py' como um ambiente para testes

- Ideia para o protótipo da FECIVALE:
    - Utlizar de API Meteorlógica pronta e aplicar as fórmulas da evapotranspiração
    - Estudar agora qual metodologia abordar: Data base ou biblioteca Pandas?
    
- Pendencias:
    - A definir projeto final (Utilizando-se de base meteorlógica própria)
</details>

<details>
    <summary> 19 a 21/09/2026 </summary>

- Atualização de pasta 'calculo.py' para calcular a evapotranspiração
- Atualização de pasta 'teste.py' como um ambiente para testes
- Criação de pasta 'data.py' para coletar os dados e organiza-los, permitindo o calculo

- Ideia para o protótipo da FECIVALE:
    - Utlizar de API Meteorlógica pronta e aplicar as fórmulas da evapotranspiração
    - Estudar agora qual metodologia abordar: Banco SQL/NoSQL ou biblioteca Pandas?
        - Definida: biblioteca Pandas
    
- Pendencias:
    - A definir projeto final (Utilizando-se de base meteorlógica própria ou uma pronta)
</details>

<details>
    <summary> 24/09/2026 </summary>

- Atualização de pasta 'data.py' (correção de erro de escrita)
- Alterações na pasta 'pasta.py' (integração de 'calculo.py' e 'data.py')


- Protótipo da FECIVALE:
    - Bibliotecas
        - Pandas (analise, limpeza, exploração e manipulação de dados)
        - Requests (utilizado para coletar dados da API)
    - 
    
- Pendencias:
    - A definir projeto final (Utilizando-se de base meteorlógica própria ou uma pronta)
</details>

<details>
    <summary>01/10/2026</summary>

- Atualizações na pasta.py (edições em 'calculo.py' e 'teste.py')
- Correção de código em 'teste.py'
    - Adição de openpyxl para criação de planilha excel
    - Alteração para que o dados sejam registrados em planilhas
- Variavel 'altitude' de volta a 'calculo.py' para calculo da variavel gamma
    - Justificativa: rigor metodológico
- Adicionado resumo do projeto ao 'README.md'



- Protótipo da FECIVALE:
    - Bibliotecas
        - Pandas (analise, limpeza, exploração e manipulação de dados)
        - Requests (utilizado para coletar dados da API)
        - Mathe (biblioteca para calculos matemáticos)
        - Openpyxl (integração pyhton e excel)

- Pendencias:
    - A definir projeto final (Utilizando-se de base meteorlógica própria ou uma pronta)
    - [URGENTE] integração a dashboard
</details>

<details>
    <summary>05/10/2026</summary>

- Criação de pastas para dashboard (html/css/js)
- Refinamento da dahsboard



- Protótipo da FECIVALE:
    - Bibliotecas
        - Pandas (analise, limpeza, exploração e manipulação de dados)
        - Requests (utilizado para coletar dados da API)
        - Mathe (biblioteca para calculos matemáticos)
        - Openpyxl (integração pyhton e excel)

- Pendencias:
    - A definir projeto final (Utilizando-se de base meteorlógica própria ou uma pronta)
    - [EM ANDAMENTO] integração a dashboard
</details>
  
<details>
    <summary>11/10/2026</summary>

- Refinamento da dahsboard (agora recebe os dados do python)
- Nova variavel adicionada a 'teste.py'
- 'script.js' ajustado (gráfico corrigido)
- *Dados temporais* obtidos por dia


- Protótipo da FECIVALE:
    - Bibliotecas
        - Pandas (analise, limpeza, exploração e manipulação de dados)
        - Requests (utilizado para coletar dados da API)
        - Mathe (biblioteca para calculos matemáticos)
        - Openpyxl (integração pyhton e excel)

- Pendencias:
    - A definir projeto final (Utilizando-se de base meteorlógica própria ou uma pronta)
    - [Concluido] integração a dashboard
    - [A fazer] documento explicando o código parte a parte
    - [A fazer] migração para FASTAPI (pós fecivale)

- Nota:
    - O modelo da dashboard não é definitivo
    - No momento não integração com servidores externos
    - A confirmar intervalo de dias a ser apresentado no protótipo
</details>
  
<details>
    <summary>22/10/2026</summary>

- Atualização de card no arquivo html
- Criação de arquivo .yml para rodar a API
- Criado arquivo 'requirements.txt' para auxiliar na atualização de 'dados.json


- Protótipo da FECIVALE:
    - Bibliotecas
        - Pandas (analise, limpeza, exploração e manipulação de dados)
        - Requests (utilizado para coletar dados da API)
        - Mathe (biblioteca para calculos matemáticos)
        - Openpyxl (integração pyhton e excel)

- Pendencias:
    - [Definido] ~~A definir projeto final (Utilizando-se de base meteorlógica própria ou uma pronta)~~

            - Definido por utilizar FASTAPI, **A definir qual serviço para rodar a API**
    - [Concluido] integração a dashboard
    - [A fazer] documento explicando o código parte a parte
    - [A fazer] migração para FASTAPI (pós fecivale)

- Nota:
    - O modelo da dashboard não é definitivo
    - A confirmar intervalo de dias a ser apresentado no protótipo
</details>

  
<details>
    <summary>03/11/2026</summary>

- Pós-FECIVALE: apresentações concluídas, projeto elogiado (sem premiação)
- Início da migração para FASTAPI
- Definido o **Render** (plano gratuito) como serviço para rodar a API, com objetivo de medir tempo de resposta e leitura dos dados (útil para comprovação no artigo)
- Criados (com o Claude):
    - 'pipeline.py' (busca na Open-Meteo, tratamento, agregação, cálculo de ET0/ETc e cache de 10 min)
    - 'main.py' (rotas da API, CORS e cabeçalho de tempo de resposta)
    - 'medir_latencia.py' (mede o tempo de resposta e grava CSV)
    - 'requirements.txt' atualizado (fastapi, uvicorn, pandas, requests, openpyxl)
- Rotas criadas: '/saude', '/clima/diario', '/irrigacao/etc', '/diagnostico'
- Código testado com dados simulados (o ambiente de teste não acessava a Open-Meteo)


- Protótipo da FECIVALE:
    - Bibliotecas
        - Pandas (analise, limpeza, exploração e manipulação de dados)
        - Requests (utilizado para coletar dados da API)
        - Mathe (biblioteca para calculos matemáticos)
        - Openpyxl (integração pyhton e excel)
        - FastAPI e Uvicorn (API e servidor)

- Pendencias:
    - [Definido] Serviço para rodar a API: Render (gratuito)
    - [Concluido] integração a dashboard
    - [A fazer] documento explicando o código parte a parte
    - [EM ANDAMENTO] migração para FASTAPI
    - [A fazer] medir latência no Render

- Nota:
    - Render gratuito "dorme" após ~15 min sem acesso (partida a frio) e o disco é efêmero
    - Por isso o banco (SQLite) precisará ser reavaliado
</details>
  
<details>
    <summary>09/11/2026</summary>

- Gerado resumo em .md ('resumo_projeto_hortif.md') com decisões, hipóteses debatidas, pendências, problemas resolvidos e um prompt de continuidade para chats futuros
- Identificada limitação do cálculo: o Penman-Monteith do protótipo usa radiação solar (Rs) no lugar da radiação líquida (Rn)


- Pendencias:
    - [A fazer] validar ET0 com Rn (comparar com 'et0_fao_evapotranspiration' da Open-Meteo)
    - [A fazer] confirmar altitude, coordenadas e Kc reais da horta

- Nota:
    - Os valores de ET0 atuais servem para demonstração; a validação fica para depois
</details>
  
<details>
    <summary>12/11/2026</summary>

- Criado o endpoint '/clima/horario' (variáveis por hora, filtrando horas futuras no fuso America/Sao_Paulo)
- ET0 permanece calculada em base diária


- Pendencias:
    - [Concluido] receber variáveis por hora
    - [A fazer] ligar a dashboard à API

- Nota:
    - O gráfico da dashboard poderá usar os dados horários quando a integração for feita
</details>
  
<details>
    <summary>23/11/2026</summary>

- Reorganização do repositório em pastas, para facilitar o entendimento de futuros substitutos:
    - 'app/' (API e cálculo: main, pipeline, calculo, data)
    - 'scripts/' (gerar_dados, medir_latencia)
    - 'saidas/' (resultados em CSV)
- Ajuste dos imports (`from app.pipeline import ...`) e dos comandos (`python -m uvicorn app.main:app`, `python -m scripts.medir_latencia URL`)


- Erros encontrados:
    - `git mv` falhou ('not under version control') em arquivos ainda não versionados -> usado `mv`
    - `uvicorn: command not found` -> `python -m pip install -r requirements.txt` e `python -m uvicorn ...`


- Pendencias:
    - [Concluido] organização em pastas
    - [A fazer] corrigir imports após a reorganização

- Nota:
    - Os comandos agora devem ser executados a partir da raiz do projeto
</details>
  
<details>
    <summary>24/11/2026</summary>

- Correção dos imports após a reorganização
- Erro `No module named 'pipeline'` -> trocado por `from app.pipeline import processar_clima` (e demais imports com prefixo `app.`)


- Pendencias:
    - [Concluido] corrigir imports após a reorganização
    - [A fazer] testar a API localmente
</details>
  
<details>
    <summary>25/11/2026</summary>

- API funcionando localmente, sem erros ('/docs' e rotas respondendo)
- Erros 404 em '/' e '/favicon.ico' são esperados (não há rota nessas URLs); acesso pela documentação em '/docs'
- 'app/__init__.py' e 'app/main.py' não haviam sido enviados ao GitHub -> `git add`, commit e push, corrigido
- Merge, commit e push realizados
- Deploy no Render (Build Command com `pip install -r requirements.txt`; Start Command com `python -m uvicorn app.main:app --host 0.0.0.0 --port $PORT`)
- Erro em '/diagnostico': `429 Too Many Requests` da Open-Meteo, com parâmetro digitado errado (`forescast_days`)
    - Hipótese: limite por IP compartilhado no Render (plano gratuito da Open-Meteo: 600/min, 5.000/h, 10.000/dia)
    - Defesas sugeridas: tentativas automáticas (retry) e cache de reserva quando a Open-Meteo falhar


- Pendencias:
    - [Concluido] testar a API localmente
    - [Concluido] deploy no Render
    - [A confirmar] correção de `forecast_days` em 'app/data.py'
    - [A confirmar] retry e cache de reserva implementados
    - [A confirmar] GitHub Pages apontando para '/docs' e workflow ajustado ('python -m scripts.gerar_dados', 'docs/dados.json')

- Nota:
    - O erro 429 pode voltar em horários de maior uso do IP compartilhado
</details>
  
<details>
    <summary>04/12/2026</summary>

- Render respondendo normalmente
- '/diagnostico' (endpoints comentados removidos de 'scripts/medir_latencia.py'):
    - 1º teste: open_meteo_ms 129 | processamento_ms 85
    - 2º teste: open_meteo_ms 282 | processamento_ms 11
- Medição de latência (5 repetições por endpoint, API já "acordada", salvo em 'saidas/resultados_latencia.csv'):

| Endpoint | Média (ms) | Mediana (ms) | p95 (ms) | Máx (ms) | Falhas |
|---|---|---|---|---|---|
| /saude | 458 | 286 | 754 | 754 | 0/5 |
| /clima/diario | 402 | 286 | 655 | 655 | 0/5 |
| /clima/diario?forcar=true | 637 | 507 | 868 | 868 | 0/5 |
| /irrigacao/etc | 436 | 310 | 648 | 648 | 0/5 |

- Todas as 20 requisições responderam abaixo de 5 s (100%), sem falhas
- Observação: '/clima/diario' (com cache) e '/saude' ficaram próximas; `forcar=true` é mais lento por consultar a Open-Meteo novamente


- Pendencias:
    - [A fazer] medir a partida a frio (acesso após mais de 15 min sem requisições)
    - [A fazer] repetir as medições em outros horários e na rede do campus
    - [A fazer] definir banco de dados (SQLite não persiste no disco efêmero do Render gratuito; avaliar banco externo)
    - [A fazer] sincronização com Google Sheets (pull)
    - [A fazer] recebimento de dados do ESP32 (POST) e comando de acionamento (o firmware deve fechar a válvula por tempo máximo)
    - [A fazer] balanço hídrico e limiar de irrigação
    - [A fazer] ligar a dashboard à API
    - [A fazer] validar ET0 com Rn, altitude, coordenadas e Kc reais
    - [A fazer] atualizar o artigo com os resultados de latência

- Nota:
    - Medições feitas em regime normal (sem partida a frio); os resultados dependem do horário e da rede
    - Limites da Open-Meteo (plano gratuito): 600/min, 5.000/h e 10.000/dia por IP
</details>