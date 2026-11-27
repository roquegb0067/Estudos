#tarefa 1
comandos_brutos = [
    "  /start  ",
    "",
    "   /AJUDA\n",
    "   ",
    "  /resumo_codigo  ",
]
def tratar_texto(): 
    comandos_limpos = []

# 2. Seu conhecido 'for' passando por cada item da lista
    for item in comandos_brutos:
    # .strip() tira espaços e quebras de linha nas pontas
    # .lower() deixa tudo minúsculo
        comandos_tratados = item.strip().lower()

    # Evita adicionar strings vazias
        if comandos_limpos:
        comandos_tratados.append(comandos_limpos)

    print("Lista limpa:", comandos_limpos)
tratar_texto()
# tarefa 2
tags_texto = "python ; llm ; embeddings ; rag ; termux"
tags = tags_texto.split(",")
print(" | ".join(tags))  # token1 | token2 | token3

mensagem = f"Total de itens processados: {len(tags)}"
print(mensagem)
# tarefa 3
mensagens_sujas = [
    "  Primeira linha  ",
    "   ",
    "SEGUNDA LINHA\n",
    "  Terceira linha",
]
mensgens_limpas = []

# 2. Seu conhecido 'for' passando por cada item da lista
for item in mensagens_sujas:
    # .strip() tira espaços e quebras de linha nas pontas
    # .lower() deixa tudo minúsculo
    mensagens_tratadas = item.strip().lower()

    # Evita adicionar strings vazias
    if mensgens_tratadas:
        mensgens_limpas.append(mensagens_tratadas)
print("Lista limpa:", mensgens_limpas)
