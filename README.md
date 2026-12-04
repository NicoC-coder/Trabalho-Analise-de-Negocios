# Consistência da correção de redações do ENEM 2025

**Disciplina:** Análises de Negócios com Uso de Big Data (AV3)

**Integrantes:**
- Luana Lima
- Nicolas Santos
- [iuri Brito]
- [thais bitencourt]


**Relatório (PDF):** enviado pelo Canvas
**Vídeo de apresentação:**   https://youtu.be/ykNcBIqxi5Q

---

## 1. Objetivo

O INEP corrige milhões de redações com dupla correção independente. Quando há discrepância, entra um 3º corretor e, em último caso, uma banca de 3 avaliadores (AV4). Cada etapa extra custa tempo e dinheiro, e a inconsistência afeta a equidade de uma das cinco notas do exame.

**Pergunta de pesquisa:** o processo de correção da redação do ENEM 2025 é consistente? Qual a concordância entre os dois primeiros corretores, onde a discordância se concentra (competência, faixa de nota, UF) e quanta carga adicional de correção ela gera?

Não foi treinado nenhum modelo de Machine Learning. As análises são estatísticas (concordância, testes de hipótese e tamanhos de efeito).

## 2. Fonte dos dados

| Item | Informação |
|---|---|
| Origem | INEP, Microdados do ENEM |
| Página do INEP | https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/enem |
| Link direto do arquivo de 2025 | [colar aqui o endereço do botão de download de 2025] |
| Identificação | Microdados do ENEM 2025 (pasta `microdados_enem_2025`, arquivos em formato Parquet) |
| Data de acesso | 01/12/2026 |
| Arquivo usado nas análises | `RESULTADOS_2025.parquet` |
| Arquivos inspecionados e não usados | `PARTICIPANTES_2025.parquet`, `ITENS_PROVA_2025.parquet`. Segundo o dicionário, `NU_SEQUENCIAL` (resultados) é distinta de `NU_INSCRICAO` (participantes), então as duas bases não podem ser relacionadas. |
| Dicionário de variáveis | `Dicionário_Microdados_Enem_2025.ods` (abas `PARTICIPANTES_2025`, `RESULTADOS_2025` e `ITENS_PROVA_2025`) [indicar onde foi obtido: dentro do zip ou na página do INEP] |
| Condições de uso | Microdados abertos publicados pelo INEP na página de microdados do ENEM; não encontramos termo de licença específico no pacote. Dados anonimizados, usados apenas para fins acadêmicos, com citação da fonte. |

**Códigos usados (conforme o dicionário):**
- `TP_STATUS_REDACAO` e `TP_STATUS_REDACAO_AV1` a `AV4`: 1 = sem problemas; 2 = anulada; 3 = cópia do texto motivador; 4 = em branco; 6 = fuga ao tema; 7 = não atendimento ao tipo textual; 8 = texto insuficiente; 9 = parte desconectada.
- `TP_PRESENCA_*`: 0 = faltou; 1 = presente; 2 = eliminado.
- `AV1` e `AV2` são os dois primeiros avaliadores, `AV3` é o terceiro (se convocado) e `AV4` é uma banca de 3 avaliadores (se convocada).
- `NU_NOTA_REDACAO` e `NU_NOTA_COMP1` a `COMP5` (sem sufixo) são a nota final e a nota média por competência, calculadas a partir dos avaliadores considerados válidos conforme as regras do edital.

Os dados **não** estão neste repositório (ver seção 6).

## 3. Volume

| Arquivo | Registros | Variáveis | Tamanho |
|---|---|---|---|
| `RESULTADOS_2025.parquet` (usado) | 4.810.772 | 70 | 545,2 MB |
| `PARTICIPANTES_2025.parquet` (não usado) | 4.810.772 | 38 | 83,5 MB |
| `ITENS_PROVA_2025.parquet` (não usado) | [preencher] | 14 | 0,1 MB |

**Volume efetivamente processado:** todas as 4.810.772 linhas de `RESULTADOS_2025.parquet`, lendo apenas as colunas necessárias (sem `TX_RESPOSTAS_*` e `TX_GABARITO_*`, que são as mais pesadas e não entram no problema). A leitura é preguiçosa (Polars `scan_parquet`).

**Amostra:** uma amostra aleatória de 300.000 pares de notas (semente 42) é usada **apenas** para o gráfico de Bland-Altman e para o coeficiente de Spearman da H3. Todos os demais resultados usam a população completa de cada recorte.

## 4. Ambiente de execução

- Python [versão, ex.: 3.12.x]
- polars [versão], numpy [versão], scipy [versão], matplotlib [versão]
- Dependências em `requirements.txt` (gerado com `pip freeze`)
- Sistema operacional: Windows 10. Memória recomendada: 8 GB ou mais.

## 5. Organização do repositório

```
.
├── README.md
├── requirements.txt
├── Scripts/
│   ├── 01_preparacao.py
│   ├── 02_concordancia.py
│   ├── 03_regras_e_uf.py
│   └── 04_figuras_e_diagnosticos.py
├── dados/            (não versionado: colocar os parquets aqui)
└── saidas/           (tabelas, figuras e saídas de console)
```

## 6. Como reproduzir

1. Baixe os microdados de 2025 no link da seção 2 e extraia o arquivo.
2. Copie `RESULTADOS_2025.parquet` para a pasta `dados/` na raiz do repositório.
3. Crie o ambiente e instale as dependências (PowerShell, na raiz do repositório):

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
mkdir saidas
```

4. Execute os scripts **nesta ordem**, sempre a partir da raiz do repositório. Cada comando também salva a saída de console em `saidas/`:

```
cmd /c "python -X utf8 scripts\01_preparacao.py > saidas\saida_01.txt"
cmd /c "python -X utf8 scripts\02_concordancia.py > saidas\saida_02.txt"
cmd /c "python -X utf8 scripts\03_regras_e_uf.py > saidas\saida_03.txt"
cmd /c "python -X utf8 scripts\04_figuras_e_diagnosticos.py > saidas\saida_04.txt"
```

## 7. Resultados e relação com o código

| Script | O que faz | Saídas em `saidas/` |
|---|---|---|
| `01_preparacao.py` | Define a população (redações corrigidas), checa status divergentes, monta a base de pares válidos AV1/AV2 | `base_pares_validos.parquet` (intermediário, não versionado), `saida_01.txt` |
| `02_concordancia.py` | H1 (viés e Bland-Altman), H2 (kappa ponderado por competência), H3 (discordância por faixa de nota) | `h1_vies_total.csv`, `h1_bland_altman.png`, `h2_kappa_competencias.csv`, `h3_faixas.csv`, `saida_02.txt` |
| `03_regras_e_uf.py` | H4 (regra do 3º corretor e anomalias), H5 (AV3 × AV1/AV2), H7 (formação da nota final), gatilho do AV4, H6 (UF) | `h4_anomalias.csv`, `h6_uf.csv`, `saida_03.txt` |
| `04_figuras_e_diagnosticos.py` | Figuras do relatório e diagnósticos (casos anômalos, gatilho do AV4, nota final com AV4) | `fig1_funil.png` a `fig5_uf.png`, `saida_04.txt` |

## 8. Principais resultados

| Tema | Resultado |
|---|---|
| Funil | 4.810.772 registros, 3.457.555 com redação corrigida, 3.218.761 pares AV1/AV2 válidos |
| H1: viés entre AV1 e AV2 | diferença média de 0,45 ponto (d = 0,004); CCC de Lin = 0,78; limites de concordância ≈ −215 a +216 pontos |
| H2: competências | kappa ponderado de 0,49 (C1) a 0,77 (C5); o ranking depende da métrica |
| H3: nível da nota | a regra de discrepância é acionada em 55% dos pares com média < 200 e em 28% dos com média ≥ 800 (ρ = −0,053; V = 0,072) |
| H4: regra do 3º corretor | 100% de precisão e 99,986% de revocação; 1.144.614 casos de AV3 (1.083.004 por nota e 61.610 por divergência de status) |
| H5: AV3 × AV1/AV2 | sem preferência (47,4% mais próximo de AV1 e 46,5% de AV2; d = −0,009) |
| H6: UF | de 31,6% (PA) a 34,5% (BA) de acionamento da regra (V = 0,015) |
| H7: nota final | sem AV3, é a média de AV1 e AV2 (100%); com AV3, é a média do AV3 com a mais próxima entre AV1 e AV2 (99,68%); com AV4 (banca), vale apenas o AV4 (100%) |
| Carga de trabalho | 1.330.540 avaliações adicionais (AV3 + AV4), cerca de 19% acima do mínimo de duas por redação (limite inferior, pois cada AV4 é uma banca de 3 avaliadores) |

## 9. Limitações

- Não há identificador do corretor, então a análise é por posição (AV1, AV2), não por corretor.
- Mede-se consistência entre avaliadores, não acurácia (não há texto das redações).
- A concordância é medida só nos pares com status válido nas duas primeiras correções (3.218.761 de 3.457.555).
- O AV3 só existe para casos já discrepantes (amostra condicional).
- A UF é o local da prova do candidato, não de onde a redação foi corrigida.
- Ao estratificar pela média dos corretores, o teto de 1.000 pontos limita a diferença máxima nas faixas altas (artefato de escala na H3).
- Há 152 casos que atingem a regra de nota sem AV3, e o gatilho do AV4 não está totalmente identificado (ver `saida_04.txt`).
- Os dados são de um único ano.
- As bases de resultados e de participantes não podem ser relacionadas (`NU_SEQUENCIAL` ≠ `NU_INSCRICAO`), então não é possível cruzar a correção com o perfil socioeconômico.
- A AV4 é uma banca de 3 avaliadores, e não uma correção individual, então não é diretamente comparável a AV1, AV2 e AV3.



Que deus tenha piedade das nossas almas
eu nao aguento mais
A unijorge doi
#acabapeloamordedeus
Obrigado!.
