#tarefa 1
comandos_brutos = [
    "  /start  ",
    "",
    "   /AJUDA\n",
    "   ",
    "  /resumo_codigo  ",
]

def tratar_texto(lista_bruta):
    comandos_limpos = []

    # Tudo que está indentado aqui dentro faz parte da função
    for item in lista_bruta:
        comando_tratado = item.strip().lower()

        # Agora testamos a string tratada e damos .append() na LISTA
        if comando_tratado:
            comandos_limpos.append(comando_tratado)

    return comandos_limpos

resultado_1 = tratar_texto(comandos_brutos)
print("Lista limpa:", resultado_1)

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
