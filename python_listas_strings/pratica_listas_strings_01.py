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
tags = tags_texto.split(" ; ")
print(" | ".join(tags))

mensagem = f"Total de itens processados: {len(tags)}"
print(mensagem)

# tarefa 3
mensagens_sujas = [
    "  Primeira linha  ",
    "   ",
    "SEGUNDA LINHA\n",
    "  Terceira linha",
]
mensagens_limpas = []

for item in mensagens_sujas:
    mensagem_tratada = item.strip().lower()

    if mensagem_tratada:
        mensagens_limpas.append(mensagem_tratada)

texto_junto = " / ".join(mensagens_limpas)
print(f"Mensagens válidas ({len(mensagens_limpas)}): {texto_junto}")
