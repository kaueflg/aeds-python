import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Conectar ao banco de dados
conexao = sqlite3.connect('dados_vendas.db')
cursor = conexao.cursor()

# Criar a tabela se não existir
cursor.execute('''
CREATE TABLE IF NOT EXISTS vendas1 (
id_venda INTEGER PRIMARY KEY AUTOINCREMENT,
data_venda DATE,
produto TEXT,
categoria TEXT,
valor_venda REAL
)
''')

# Limpar a tabela
cursor.execute('DELETE FROM vendas1')

# Inserir dados
cursor.execute('''
INSERT INTO vendas1 (data_venda, produto, categoria, valor_venda) VALUES
('2023-01-01', 'Produto A', 'Eletrônicos', 1500.00),
('2023-01-05', 'Produto B', 'Roupas', 350.00),
('2023-02-10', 'Produto C', 'Eletrônicos', 1200.00),
('2023-03-15', 'Produto D', 'Livros', 200.00),
('2023-03-20', 'Produto E', 'Eletrônicos', 800.00),
('2023-04-02', 'Produto F', 'Roupas', 400.00),
('2023-05-05', 'Produto G', 'Livros', 150.00),
('2023-06-10', 'Produto H', 'Eletrônicos', 1000.00),
('2023-07-20', 'Produto I', 'Roupas', 600.00),
('2023-08-25', 'Produto J', 'Eletrônicos', 700.00),
('2023-09-30', 'Produto K', 'Livros', 300.00),
('2023-10-05', 'Produto L', 'Roupas', 450.00),
('2023-11-15', 'Produto M', 'Eletrônicos', 900.00),
('2023-12-20', 'Produto N', 'Livros', 250.00);
''')

# Confirmar alterações
conexao.commit()

# Ler os dados para um DataFrame chamado df_vendas
df_vendas = pd.read_sql_query('SELECT data_venda, valor_venda FROM vendas1', conexao)

# Fechar conexão
conexao.close()

# Converter a coluna de data para datetime
df_vendas['data_venda'] = pd.to_datetime(df_vendas['data_venda'])

# Criar coluna com mês no formato 'YYYY-MM'
df_vendas['mes'] = df_vendas['data_venda'].dt.to_period('M').astype(str)

# Agrupar por mês somando os valores
df_grouped = df_vendas.groupby('mes')['valor_venda'].sum().reset_index()

# Plotar gráfico
sns.set(style="whitegrid")
plt.figure(figsize=(10, 6))
ax = sns.barplot(x='mes', y='valor_venda', data=df_grouped, palette="pastel")

# Adicionar rótulos nas barras
for i, row in df_grouped.iterrows():
    ax.text(i, row['valor_venda'] + 20, f'R${row["valor_venda"]:.2f}', ha='center', va='bottom')

plt.xlabel('Mês')
plt.ylabel('Valor Total de Vendas')
plt.title('Vendas por Mês')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
