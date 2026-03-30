import pandas as pd

#ler a planilha
df = pd.read_excel("vendas.xlsx")

#padronizar colunas
df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace("ç", "c")
df.columns = df.columns.str.replace("ã", "a")

# mostrar dados
print("Dados originais:")
print(df)

#remover duplicatas
df = df.drop_duplicates()

#padronizar nomes
df["cliente"] = df["cliente"].str.capitalize()

#remover vaslores nulos
df = df.dropna()

#criar coluna total
df["total"] = df["preco"] * df["quantidade"]

#soma total
total = round(df["total"].sum(), 2)

print("\nDados tratados:")
print(df)

print("\nTotal de vendas: R$", total)

#salvar nova planilha
df.to_excel("vendas_tratadas.xlsx", index=False)