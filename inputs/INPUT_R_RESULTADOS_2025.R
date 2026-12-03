#--------------------------------------------------------
#  INEP/Daeb-Diretoria de Avaliação da Educação Básica
#  Coordenação-Geral de Medidas da Educação Básica (CGMEB)
#--------------------------------------------------------

#--------------------------------------------------------
#  PROGRAMA:
#           INPUT_R_RESULTADOS_2025
#--------------------------------------------------------
#  DESCRIÇÃO:
#           PROGRAMA PARA LEITURA DA BASE DE DADOS
#           RESULTADOS_2025
#--------------------------------------------------------

#------------------------------------------------------------------------
# Obs:
#     Para abrir os microdados é necessário salvar este programa e o arquivo
#     RESULTADOS_2025.csv no mesmo diretório.
#------------------------------------------------------------------------

#------------------------------------------------------------------------
#                   ATENÇÃO
#------------------------------------------------------------------------
# Este programa abre a base de dados com os rótulos das variáveis de
# acordo com o dicionário de dados que compõem os microdados.
#------------------------------------------------------------------------

#--------------------
# Instalação do pacote Data.Table
# Se não estiver instalado
#--------------------
if(!require(data.table)){install.packages('data.table')}

#--------------------
# Caso deseje trocar o local do arquivo, 
# Edite a função setwd() a seguir informando o local do arquivo.
# Ex. Windows setwd("C:/temp")
#     Linux   setwd("/home")
#--------------------
setwd("C:/")

#------------------
# Carga dos microdados

RESULTADOS_2025 <- data.table::fread(input='RESULTADOS_2025.csv',
                               integer64='character',
                               skip=0,  #Ler do inicio
                               nrow=-1, #Ler todos os registros
                               na.strings = "", 
                               showProgress = TRUE,
                               encoding = "Latin-1")

#---------------------------
# A script a seguir formata os rótulos das respostas
# Para formatar um item retire o caracter de comentário (#) no início na linha desejada 
#---------------------------

#RESULTADOS_2025$TP_DEPENDENCIA_ADM_ESC <- factor(RESULTADOS_2025$TP_DEPENDENCIA_ADM_ESC, levels = c(1,2,3,4),
#                                           labels=c('Federal',
#                                                    'Estadual',
#                                                    'Municipal',
#                                                    'Privada'))

#RESULTADOS_2025$TP_LOCALIZACAO_ESC <- factor(RESULTADOS_2025$TP_LOCALIZACAO_ESC, levels = c(1,2), labels=c('Urbana','Rural'))

#RESULTADOS_2025$TP_SIT_FUNC_ESC <- factor(RESULTADOS_2025$TP_SIT_FUNC_ESC, levels = c(1,2,3,4),
#                                    labels=c('Em atividade',
#                                             'Paralisada',
#                                             'Extinta',
#                                             'Escola extinta em anos anteriores'))

#RESULTADOS_2025$TP_PRESENCA_CN <- factor(RESULTADOS_2025$TP_PRESENCA_CN, levels = c(0,1,2),
#                                    labels=c('Faltou à prova',
#                                            'Presente na prova',
#                                            'Eliminado na prova'))

#RESULTADOS_2025$TP_PRESENCA_CH <- factor(RESULTADOS_2025$TP_PRESENCA_CH, levels = c(0,1,2),
#                                   labels=c('Faltou à prova',
#                                            'Presente na prova',
#                                            'Eliminado na prova'))

#RESULTADOS_2025$TP_PRESENCA_LC <- factor(RESULTADOS_2025$TP_PRESENCA_LC, levels = c(0,1,2),
#                                   labels=c('Faltou à prova',
#                                            'Presente na prova',
#                                            'Eliminado na prova'))

#RESULTADOS_2025$TP_PRESENCA_MT <- factor(RESULTADOS_2025$TP_PRESENCA_MT, levels = c(0,1,2),
#                                   labels=c('Faltou à prova',
#                                            'Presente na prova',
#                                            'Eliminado na prova'))

#RESULTADOS_2025$CO_PROVA_CN <- factor(RESULTADOS_2025$CO_PROVA_CN, 
#levels = c(1483, 1484, 1485, 1486, 1487, 1488, 1490, 1491, 1498, 1569, 1570, 1571, 1572, 1619, 1620, 1621, 1622, 1623, 1634),
#labels = c('Azul', 'Amarela', 'Verde', 'Cinza', 'Laranja - Ampliada', 'Laranja - Superampliada', 'Laranja - Adaptada Ledor', 
#           'Roxo - Videoprova - Libras', 'Laranja - Atendimento Especializado', 'Azul (Reaplicação)', 'Amarela (Reaplicação)', 
#           'Cinza (Reaplicação)', 'Verde (Reaplicação)', 'Azul - BAM', 'Amarela - BAM', 'Verde - BAM', 'Cinza - BAM', 
#           'Laranja - Ampliada - BAM', 'Laranja - Atendimento Especializado - BAM'))

#RESULTADOS_2025$CO_PROVA_CH <- factor(RESULTADOS_2025$CO_PROVA_CH, 
#levels = c(1447, 1448, 1449, 1450, 1451, 1452, 1454, 1455, 1495, 1539, 1541, 1542, 1583, 1584, 1585, 1586, 1587, 1631),
#labels = c('Azul', 'Amarela', 'Branca', 'Verde', 'Laranja - Ampliada', 'Laranja - Superampliada', 'Laranja - Adaptada Ledor',
#           'Roxo - Videoprova - Libras', 'Laranja - Atendimento Especializado', 'Azul (Reaplicação)', 'Branca (Reaplicação)', 
#           'Verde (Reaplicação)', 'Azul - BAM', 'Amarela - BAM', 'Branca - BAM', 'Verde - BAM', 'Laranja - Ampliada - BAM',
#           'Laranja - Atendimento Especializado - BAM'))

#RESULTADOS_2025$CO_PROVA_LC <- factor(RESULTADOS_2025$CO_PROVA_LC, 
#levels = c(1459, 1460, 1461, 1462, 1463, 1464, 1466, 1467, 1496, 1549, 1551, 1552, 1595, 1596, 1597, 1598, 1599, 1632),
#labels = c('Azul', 'Amarela', 'Verde', 'Branca', 'Laranja - Ampliada', 'Laranja - Superampliada', 'Laranja - Adaptada Ledor', 
#           'Roxo - Videoprova - Libras', 'Laranja - Atendimento Especializado', 'Azul (Reaplicação)', 'Verde (Reaplicação)', 
#           'Branca (Reaplicação)', 'Azul - BAM', 'Amarela - BAM', 'Verde - BAM', 'Branca - BAM', 'Laranja - Ampliada - BAM', 
#           'Laranja - Atendimento Especializado - BAM'))

#RESULTADOS_2025$CO_PROVA_MT <- factor(RESULTADOS_2025$CO_PROVA_MT, 
#levels = c(1471, 1472, 1473, 1474, 1475, 1476, 1478, 1479, 1497, 1559, 1560, 1561, 1562, 1607, 1608, 1609, 1610, 1611, 1633),
#labels = c('Azul', 'Amarela', 'Verde', 'Cinza', 'Laranja - Ampliada', 'Laranja - Superampliada', 'Laranja - Adaptada Ledor', 
#           'Roxo - Videoprova - Libras', 'Laranja - Atendimento Especializado', 'Azul (Reaplicação)', 'Amarela (Reaplicação)', 
#           'Verde (Reaplicação)', 'Cinza (Reaplicação)', 'Azul - BAM', 'Amarela - BAM', 'Verde - BAM', 'Cinza - BAM', 
#           'Laranja - Ampliada - BAM', 'Laranja - Atendimento Especializado - BAM'))           

#RESULTADOS_2025$TP_LINGUA <- factor(RESULTADOS_2025$TP_LINGUA, levels = c(0,1),
#                                labels=c('Inglês','Espanhol'))

#RESULTADOS_2025$TP_STATUS_REDACAO <- factor(RESULTADOS_2025$TP_STATUS_REDACAO, levels = c(1,2,3,4,6,7,8),
#                                      labels=c('Sem problemas',
#                                               'Anulada','Cópia Texto Motivador',
#                                               'Em Branco','Fuga ao tema',
#                                               'Não atendimento ao tipo textual',
#                                               'Texto insuficiente',
#                                               'Parte desconectada'))

