# Dados e metadados

Fonte declarada no estudo: SONDA S.A., Resumen Financiero 9M26, aba Est.Resultado Trim. IFRS, disponível no [Kit do Investidor](https://www.sonda.com/inversionistas).
Recorte fixo: 2019T1 a 2025T4; 28 linhas. Valores financeiros em milhões de CLP nominais. A planilha original não acompanha este pacote; a extração do XLSX não foi reexecutada nesta revisão. O CSV existente foi validado e a análise foi reproduzida.

| Campo | Tipo | Definição |
| --- | --- | --- |
| ano | inteiro | Ano civil, 2019 a 2025 |
| trimestre | inteiro | Trimestre, 1 a 4 |
| receita_grupo_clp_mi | decimal | Receita do consolidado, milhões de CLP |
| lucro_bruto_grupo_clp_mi | decimal | Lucro bruto consolidado, milhões de CLP |
| receita_brasil_clp_mi | decimal | Receita do Brasil, milhões de CLP |
| lucro_bruto_brasil_clp_mi | decimal | Lucro bruto do Brasil, milhões de CLP |

A chave é (ano, trimestre). O Brasil já está incluído no grupo: não somar as duas séries. Ausências, infinitos, receitas não positivas e chaves duplicadas interrompem a análise. Pontos atípicos pelo IQR são sinalizados e preservados.
