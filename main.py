import pandas as pd
import matplotlib.pyplot as plt

# Ler o arquivo CSV
dados = pd.read_csv("dados/transacoes.csv")

print("=" * 50)
print("TRANSAÇÕES")
print("=" * 50)
print(dados)

# Detectar anomalias
limite = 5000
anomalias = dados[dados["Valor"] > limite]

print("\nANOMALIAS ENCONTRADAS")
print(anomalias)

# Criar coluna Status
dados["Status"] = dados["Valor"].apply(
    lambda x: "Anomalia" if x > limite else "Normal"
)

# Salvar resultado
dados.to_csv("resultado.csv", index=False)

print("\nArquivo resultado.csv criado!")

# Criar gráfico
plt.figure(figsize=(8,5))
cores = ["red" if v > limite else "blue" for v in dados["Valor"]]

plt.bar(dados["Cliente"], dados["Valor"], color=cores)
plt.axhline(limite, color="green", linestyle="--", label="Limite")
plt.title("Detecção de Anomalias")
plt.xlabel("Cliente")
plt.ylabel("Valor")
plt.legend()

plt.savefig("imagem/grafico_anomalias.png")
plt.show()
