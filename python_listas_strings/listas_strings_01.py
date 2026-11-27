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

# 1. Lista: guarda vários valores em uma única variável
prompts_brutos = [
    "  O que é machine learning?  ",
    "COMO TREINAR UM MODELO",
    "   diferenca entre ia e llm\n",
]

prompts_limpos = []

# 2. Seu conhecido 'for' passando por cada item da lista
for item in prompts_brutos:
    # .strip() tira espaços e quebras de linha nas pontas
    # .lower() deixa tudo minúsculo
    texto_tratado = item.strip().lower()

    # Evita adicionar strings vazias
    if texto_tratado:
        prompts_limpos.append(texto_tratado)

print("Lista limpa:", prompts_limpos)

# 3. Quebrando e juntando texto (muito comum em parsing e tokens)
frase = "python | listas | strings | ia"
palavras = frase.split(" | ")  # vira uma lista de strings
print("Lista de palavras:", palavras)

junto = ", ".join(palavras)  # junta a lista de volta em uma string
print("Junto:", junto)
