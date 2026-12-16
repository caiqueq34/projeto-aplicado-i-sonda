# Proposta de pipeline

1. Adquirir manualmente a planilha pública da SONDA e registrar edição e data de acesso. Preservar a fonte original sem alterações.
2. Extrair o recorte 2019T1–2025T4 com `extrair_dados.py`. A atualização para anos posteriores exige rever explicitamente o recorte fixo e os testes de cobertura.
3. Validar esquema, ausência de nulos e infinitos, chave ano/trimestre, cobertura completa e receitas positivas. Falha interrompe o processamento; corrigir na origem e executar novamente.
4. Ordenar os períodos e calcular margens, somas anuais, variações anuais, estatística descritiva, correlações e pontos atípicos. Preservar outliers para investigação.
5. Gerar `indicadores_trimestrais.csv` com margens, receita versus o mesmo trimestre do ano anterior, diferença de margem em pontos percentuais e alertas. Comparações indisponíveis permanecem vazias.
6. Publicar as tabelas e figuras em `resultados/`; conferir o retorno do processo antes de atualizar o repositório.
7. Consumir futuramente os indicadores no Power BI: filtros por ano, trimestre e abrangência; cartões de receita, lucro e margem; tendências e tabela de alertas.

## Execução e governança

`python pipeline.py` reproduz a análise a partir do CSV incluído. `python pipeline.py --planilha arquivo.xlsx` acrescenta a extração. O pipeline local foi executado com o CSV; a extração original não foi revalidada sem o XLSX. Aquisição, atualização de fonte, agendamento e painel são propostas, não integrações já implantadas. Atualização prevista: após cada divulgação trimestral, com revisão manual pelo autor. Guardar a edição anterior para comparar revisões; publicar apenas dados agregados públicos.

## Entregáveis e sequência de encerramento

Análise e proposta de pipeline: concluídas no pacote. Documento e scripts: revisados. Apresentação: roteiro preparado, gravação pendente. Próximas ações do autor: atualizar os arquivos no GitHub, gravar, publicar o vídeo no YouTube, inserir o link no README e entregar a URL do repositório também no campo da atividade.
