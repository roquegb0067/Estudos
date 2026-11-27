# 1. Lista (equivale ao Array do JS)
nomes = ["  ana silva ", "BRUNO SOUZA", "carla lima  "]

# Em JS você faria: nomes.map(n => n.trim().toLowerCase())
# Em Python, o jeito mais idiomático é "list comprehension":
nomes_limpos = [nome.strip().lower() for nome in nomes]
print(nomes_limpos)  # ['ana silva', 'bruno souza', 'carla lima']

# 2. Tratamento de texto + f-string (equivale a template literal `${...}`)
texto = "token1,token2,token3"
partes = texto.split(",")
print(" | ".join(partes))  # token1 | token2 | token3

mensagem = f"Total de itens processados: {len(partes)}"
print(mensagem)
