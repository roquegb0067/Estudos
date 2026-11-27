#tarefa 1
comandos_brutos = [
    "  /start  ",
    "",
    "   /AJUDA\n",
    "   ",
    "  /resumo_codigo  ",
]
tratar_texto(comandos_brutos)
def tratar_texto(limpar_lista): 
    lista_limpa = []

# 2. Seu conhecido 'for' passando por cada item da lista
for item in limpar_lista:
    # .strip() tira espaços e quebras de linha nas pontas
    # .lower() deixa tudo minúsculo
    lista_limpa = item.strip().lower()

    # Evita adicionar strings vazias
    if lista_limpas:
        lista_limpa.append(lista_limpas)

    print("Lista limpa:", lista_limpas)
    return lista_limpas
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
