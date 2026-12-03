/*****************************************************************************************************/
/*  INEP/Daeb-Diretoria de Avaliação da Educação Básica                                          */ 
/*                                   			                                    */
/*  Coordenação-Geral de Medidas da Educação Básica (CGMEB)		*/
/*----------------------------------------------------------------------------------------------------------------------------*/
/*  PROGRAMA:                                                                                                      */
/*           INPUT_SPSS_RESULTADOS_2025                                                 	*/
/*----------------------------------------------------------------------------------------------------------------------------*/
/*DESCRICAO: PROGRAMA PARA LEITURA DA BASE DE DADOS		*/
/* RESULTADOS_2025     					*/
/*****************************************************************************************************/
/*****************************************************************************************************/
/* Obs:                                                                                                                    */
/* 		                                                                                          */
/* Para abrir a base de dados é necessário salvar este programa e o arquivo                 */
/* RESULTADOS_2025.csv no diretório C:\ do computador.	                   	*/
/*							 */ 
/*							 */
/* Para a leitura dos microdados é necessário a seleção do programa abaixo,               */
/* depois execute-o.						 */
/*							 */ 
/******************************************************************************************************/
/*                                                   ATENÇÃO                                                          */ 
/******************************************************************************************************/
/* Este programa abre a base de dados com os rótulos das variáveis de	                    */
/* acordo com o dicionário de dados que compõem os microdados. Para abrir                */
/* os dados sem os rótulos basta importar diretamente no SPSS.		  */
/* 							   */
/*******************************************************************************************************/

GET DATA
  /TYPE=TXT
  /FILE="C:\RESULTADOS_2025.csv" /*local do arquivo*/
  /DELCASE=LINE
  /DELIMITERS=";"
  /ARRANGEMENT=DELIMITED
  /FIRSTCASE=2
  /IMPORTCASE= ALL
  /VARIABLES=
  NU_SEQUENCIAL F21.0
  NU_ANO F4.0
  CO_ESCOLA F8.0
  CO_MUNICIPIO_ESC F7.0
  NO_MUNICIPIO_ESC A32
  CO_UF_ESC F2.0
  SG_UF_ESC A2
  TP_DEPENDENCIA_ADM_ESC F1.0
  TP_LOCALIZACAO_ESC F1.0
  TP_SIT_FUNC_ESC F1.0
  CO_MUNICIPIO_PROVA F7.0
  NO_MUNICIPIO_PROVA A27
  CO_UF_PROVA F2.0
  SG_UF_PROVA A10
  TP_PRESENCA_CN F1.0
  TP_PRESENCA_CH F1.0
  TP_PRESENCA_LC F1.0
  TP_PRESENCA_MT F1.0
  CO_PROVA_CN F4.0
  CO_PROVA_CH F4.0
  CO_PROVA_LC F4.0
  CO_PROVA_MT F4.0
  NU_NOTA_CN COMMA8.2
  NU_NOTA_CH COMMA8.2
  NU_NOTA_LC COMMA8.2
  NU_NOTA_MT COMMA8.2
  TX_RESPOSTAS_CN A45
  TX_RESPOSTAS_CH A45
  TX_RESPOSTAS_LC A50
  TX_RESPOSTAS_MT A45
  TP_LINGUA F1.0
  TX_GABARITO_CN A45
  TX_GABARITO_CH A45
  TX_GABARITO_LC A50
  TX_GABARITO_MT A45
  TP_STATUS_REDACAO F2.0
  NU_NOTA_COMP1 F3.0
  NU_NOTA_COMP2 F3.0
  NU_NOTA_COMP3 F3.0
  NU_NOTA_COMP4 F3.0
  NU_NOTA_COMP5 F3.0
  NU_NOTA_REDACAO F4.0
  TP_STATUS_REDACAO_AV1 F2.0
  NU_NOTA_COMP1_AV1 F3.0
  NU_NOTA_COMP2_AV1 F3.0
  NU_NOTA_COMP3_AV1 F3.0
  NU_NOTA_COMP4_AV1 F3.0
  NU_NOTA_COMP5_AV1 F3.0
  NU_NOTA_AV1 F3.0
  TP_STATUS_REDACAO_AV2 F2.0
  NU_NOTA_COMP1_AV2 F3.0
  NU_NOTA_COMP2_AV2 F3.0
  NU_NOTA_COMP3_AV2 F3.0
  NU_NOTA_COMP4_AV2 F3.0
  NU_NOTA_COMP5_AV2 F3.0
  NU_NOTA_AV2 F3.0
  TP_STATUS_REDACAO_AV3 F2.0
  NU_NOTA_COMP1_AV3 F3.0
  NU_NOTA_COMP2_AV3 F3.0
  NU_NOTA_COMP3_AV3 F3.0
  NU_NOTA_COMP4_AV3 F3.0
  NU_NOTA_COMP5_AV3 F3.0
  NU_NOTA_AV3 F3.0
  TP_STATUS_REDACAO_AV4 F2.0
  NU_NOTA_COMP1_AV4 F3.0
  NU_NOTA_COMP2_AV4 F3.0
  NU_NOTA_COMP3_AV4 F3.0
  NU_NOTA_COMP4_AV4 F3.0
  NU_NOTA_COMP5_AV4 F3.0
  NU_NOTA_AV4 F3.0.

CACHE.
EXECUTE.
DATASET NAME RESULTADOS_2025 WINDOW=FRONT.

VARIABLE LABELS
NU_SEQUENCIAL			"Número sequencial da linha de resultados"
NU_ANO	                  		"Ano do Enem"
CO_ESCOLA 			"Código da Escola de conclusão do ensino médio"
CO_MUNICIPIO_ESC 			"Código do município da escola"
NO_MUNICIPIO_ESC			"Nome do município da escola"
CO_UF_ESC			"Código da Unidade da Federação da escola"
SG_UF_ESC			"Sigla da Unidade da Federação da escola"
TP_DEPENDENCIA_ADM_ESC		"Dependência administrativa (Escola)"
TP_LOCALIZACAO_ESC		"Localização (Escola)"
TP_SIT_FUNC_ESC			"Situação de funcionamento (Escola)"
CO_MUNICIPIO_PROVA		"Código do município da aplicação da prova"
NO_MUNICIPIO_PROVA		"Nome do município da aplicação da prova"
CO_UF_PROVA			"Código da Unidade da Federação da aplicação da prova"
SG_UF_PROVA  			"Sigla da Unidade da Federação da aplicação da prova"
TP_PRESENCA_CN			"Presença na prova objetiva de Ciências da Natureza"
TP_PRESENCA_CH			"Presença na prova objetiva de Ciências Humanas"
TP_PRESENCA_LC			"Presença na prova objetiva de Linguagens e Códigos"
TP_PRESENCA_MT			"Presença na prova objetiva de Matemática"
CO_PROVA_CN			"Código do tipo de prova de Ciências da Natureza"
CO_PROVA_CH			"Código do tipo de prova de Ciências Humanas"
CO_PROVA_LC			"Código do tipo de prova de Linguagens e Códigos"
CO_PROVA_MT			"Código do tipo de prova de Matemática"
NU_NOTA_CN			"Nota da prova de Ciências da Natureza"
NU_NOTA_CH			"Nota da prova de Ciências Humanas"
NU_NOTA_LC			"Nota da prova de Linguagens e Códigos"
NU_NOTA_MT			"Nota da prova de Matemática"
TX_RESPOSTAS_CN			"Vetor com as respostas da parte objetiva da prova de Ciências da Natureza"
TX_RESPOSTAS_CH			"Vetor com as respostas da parte objetiva da prova de Ciências Humanas"
TX_RESPOSTAS_LC			"Vetor com as respostas da parte objetiva da prova de Linguagens e Códigos"
TX_RESPOSTAS_MT			"Vetor com as respostas da parte objetiva da prova de Matemática"
TP_LINGUA				"Tipo de Língua Estrangeira"
TX_GABARITO_CN			"Vetor com o gabarito da parte objetiva da prova de Ciências da Natureza"
TX_GABARITO_CH			"Vetor com o gabarito da parte objetiva da prova de Ciências Humanas"
TX_GABARITO_LC			"Vetor com o gabarito da parte objetiva da prova de Linguagens e Códigos"
TX_GABARITO_MT			"Vetor com o gabarito da parte objetiva da prova de Matemática"
TP_STATUS_REDACAO		"Situação da redação do participante"
NU_NOTA_COMP1			"Nota média da competência 1 obtida a partir dos avaliadores considerados válidos para o cálculo (conforme regras do edital)"
NU_NOTA_COMP2			"Nota média da competência 2 obtida a partir dos avaliadores considerados válidos para o cálculo (conforme regras do edital)"
NU_NOTA_COMP3			"Nota média da competência 3 obtida a partir dos avaliadores considerados válidos para o cálculo (conforme regras do edital)"
NU_NOTA_COMP4			"Nota média da competência 4 obtida a partir dos avaliadores considerados válidos para o cálculo (conforme regras do edital)"
NU_NOTA_COMP5			"Nota média da competência 5 obtida a partir dos avaliadores considerados válidos para o cálculo (conforme regras do edital)"
NU_NOTA_REDACAO			"Nota final da prova de redação"
TP_STATUS_REDACAO_AV1		"Situação da redação do participante atribuída pelo avaliador 1"
NU_NOTA_COMP1_AV1		"Nota da competência 1 atribuída pelo avaliador 1"
NU_NOTA_COMP2_AV1		"Nota da competência 2 atribuída pelo avaliador 1"
NU_NOTA_COMP3_AV1		"Nota da competência 3 atribuída pelo avaliador 1"
NU_NOTA_COMP4_AV1		"Nota da competência 4 atribuída pelo avaliador 1"
NU_NOTA_COMP5_AV1		"Nota da competência 5 atribuída pelo avaliador 1"
NU_NOTA_AV1			"Nota da prova de redação atribuída pelo avaliador 1"
TP_STATUS_REDACAO_AV2		"Situação da redação do participante atribuída pelo avaliador 2"
NU_NOTA_COMP1_AV2		"Nota da competência 1 atribuída pelo avaliador 2"
NU_NOTA_COMP2_AV2		"Nota da competência 2 atribuída pelo avaliador 2"
NU_NOTA_COMP3_AV2		"Nota da competência 3 atribuída pelo avaliador 2"
NU_NOTA_COMP4_AV2		"Nota da competência 4 atribuída pelo avaliador 2"
NU_NOTA_COMP5_AV2		"Nota da competência 5 atribuída pelo avaliador 2"
TP_STATUS_REDACAO_AV3		"Situação da redação do participante atribuída pelo avaliador 3 (se convocado)"
NU_NOTA_COMP1_AV3		"Nota da competência 1 atribuída pelo avaliador 3 (se convocado)"
NU_NOTA_COMP2_AV3		"Nota da competência 2 atribuída pelo avaliador 3 (se convocado)"
NU_NOTA_COMP3_AV3		"Nota da competência 3 atribuída pelo avaliador 3 (se convocado)"
NU_NOTA_COMP4_AV3		"Nota da competência 4 atribuída pelo avaliador 3 (se convocado)"
NU_NOTA_COMP5_AV3		"Nota da competência 5 atribuída pelo avaliador 3 (se convocado)"
NU_NOTA_AV3			"Nota da prova de redação atribuída pelo avaliador 3 (se convocado)"
TP_STATUS_REDACAO_AV4		"Situação da redação do participante atribuída por banca composta por 3 avaliadores (se convocada)"
NU_NOTA_COMP1_AV4		"Nota da competência 1 atribuída por banca composta por 3 avaliadores (se convocada)"
NU_NOTA_COMP2_AV4		"Nota da competência 2 por banca composta por 3 avaliadores (se convocada)"
NU_NOTA_COMP3_AV4		"Nota da competência 3 por banca composta por 3 avaliadores (se convocada)"
NU_NOTA_COMP4_AV4		"Nota da competência 4 por banca composta por 3 avaliadores (se convocada)"
NU_NOTA_COMP5_AV4		"Nota da competência 5 por banca composta por 3 avaliadores (se convocada)"
NU_NOTA_AV4			"Nota da prova de redação atribuída por banca composta por 3 avaliadores (se convocada)".

VALUE LABELS
/TP_DEPENDENCIA_ADM_ESC
	1	"Federal"
	2	"Estadual"
	3	"Municipal"
	4	"Privada"
/TP_LOCALIZACAO_ESC
	1	"Urbana"
	2	"Rural"
/TP_SIT_FUNC_ESC
	1	"Em atividade"
	2	"Paralisada"
	3	"Extinta"
	4	"Escola extinta em anos anteriores"
/TP_PRESENCA_CN
	0	"Faltou à prova"
	1	"Presente na prova"
	2	"Eliminado na prova"
/TP_PRESENCA_CH
	0	"Faltou à prova"
	1	"Presente na prova"
	2	"Eliminado na prova"
/TP_PRESENCA_LC
	0	"Faltou à prova"
	1	"Presente na prova"
	2	"Eliminado na prova"
/TP_PRESENCA_MT
	0	"Faltou à prova"
	1	"Presente na prova"
	2	"Eliminado na prova"
/CO_PROVA_CN
	1483	"Azul"
	1484	"Amarela"
	1485	"Verde"
	1486	"Cinza"
	1487	"Laranja - Ampliada"
	1488	"Laranja - Superampliada"
	1490	"Laranja - Adaptada Ledor"
	1491	"Roxo - Videoprova - Libras"
	1498	"Laranja - Atendimento Especializado"
	1569	"Azul (Reaplicação)"
	1570	"Amarela (Reaplicação)"
	1571	"Cinza (Reaplicação)"
	1572	"Verde (Reaplicação)"
	1619	"Azul - BAM"
	1620	"Amarela - BAM"
	1621	"Verde - BAM"
	1622	"Cinza - BAM"
	1623	"Laranja - Ampliada - BAM"
	1634	"Laranja - Atendimento Especializado - BAM"
/CO_PROVA_CH
	1447	"Azul"
	1448	"Amarela"
	1449	"Branca"
	1450	"Verde"
	1451	"Laranja - Ampliada"
	1452	"Laranja - Superampliada"
	1454	"Laranja - Adaptada Ledor"
	1455	"Roxo - Videoprova - Libras"
	1495	"Laranja - Atendimento Especializado"
	1539	"Azul (Reaplicação)"
	1541	"Branca (Reaplicação)"
	1542	"Verde (Reaplicação)"
	1583	"Azul - BAM"
	1584	"Amarela - BAM"
	1585	"Branca - BAM"
	1586	"Verde - BAM"
	1587	"Laranja - Ampliada - BAM"
	1631	"Laranja - Atendimento Especializado - BAM"
/CO_PROVA_LP
	1459	"Azul"
	1460	"Amarela"
	1461	"Verde"
	1462	"Branca"
	1463	"Laranja - Ampliada"
	1464	"Laranja - Superampliada"
	1466	"Laranja - Adaptada Ledor"
	1467	"Roxo - Videoprova - Libras"
	1496	"Laranja - Atendimento Especializado"
	1549	"Azul (Reaplicação)"
	1551	"Verde (Reaplicação)"
	1552	"Branca (Reaplicação)"
	1595	"Azul - BAM"
	1596	"Amarela - BAM"
	1597	"Verde - BAM"
	1598	"Branca - BAM"
	1599	"Laranja - Ampliada - BAM"
	1632	"Laranja - Atendimento Especializado - BAM"
/CO_PROVA_MT
	1471	"Azul"
	1472	"Amarela"
	1473	"Verde"
	1474	"Cinza"
	1475	"Laranja - Ampliada"
	1476	"Laranja - Superampliada"
	1478	"Laranja - Adaptada Ledor"
	1479	"Roxo - Videoprova - Libras"
	1497	"Laranja - Atendimento Especializado"
	1559	"Azul (Reaplicação)"
	1560	"Amarela (Reaplicação)"
	1561	"Verde (Reaplicação)"
	1562	"Cinza (Reaplicação)"
	1607	"Azul - BAM"
	1608	"Amarela - BAM"
	1609	"Verde - BAM"
	1610	"Cinza - BAM"
	1611	"Laranja - Ampliada - BAM"
	1633	"Laranja - Atendimento Especializado - BAM"
/TP_LINGUA
	0	"Inglês"
	1	"Espanhol"
/TP_STATUS_REDACAO
	1	"Sem problemas"
	2	"Anulada"
	3	"Cópia Texto Motivador"
	4	"Em Branco"
	6	"Fuga ao tema"
	7	"Não atendimento ao tipo textual"
	8	"Texto insuficiente"
	9	"Parte desconectada".
SAVE OUTFILE='C:\RESULTADOS_2025.sav'
  /COMPRESSED.
