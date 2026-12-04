import json
def _tratar_string(texto, opcoes):
    if not isinstance(texto, str):
        return texto

    resultado = texto

    if opcoes.get("limpar_pontas", False):
        resultado = resultado.strip()

    if "substituir" in opcoes and isinstance(opcoes["substituir"], dict):
        for antigo, novo in opcoes["substituir"].items():
            resultado = resultado.replace(antigo, novo)

    if opcoes.get("minusculas", False):
        resultado = resultado.lower()
    elif opcoes.get("maiusculas", False):
        resultado = resultado.upper()
        
    return resultado
    
def _tratar_lista(itens, opcoes):
    if not isinstance(itens, list):
        return itens

    resultado = list(itens)  # copia para não estragar a lista original sem querer

    # Se houver opções de limpeza para cada item (ex: strings dentro da lista)
    opcoes_item = opcoes.get("opcoes_item")
    if isinstance(opcoes_item, dict):
        resultado = [_tratar_string(item, opcoes_item) for item in resultado]

    if opcoes.get("remover_vazios", False):
        resultado = [
            item for item in resultado
            if item is not None and not (isinstance(item, str) and item.strip() == "")
        ]

    if opcoes.get("remover_duplicados", False):
        unicos = []
        for item in resultado:
            if item not in unicos:
                unicos.append(item)
        resultado = unicos

    if "fatiar" in opcoes and isinstance(opcoes["fatiar"], dict):
        inicio = opcoes["fatiar"].get("inicio")
        fim = opcoes["fatiar"].get("fim")
        resultado = resultado[inicio:fim]

    return resultado


def _tratar_dict(dados, opcoes):
    if not isinstance(dados, dict):
        return dados

    resultado = dict(dados)

    # Normaliza nomes das chaves (ex: "  Meu_Campo " -> "meu campo")
    if opcoes.get("normalizar_chaves", False):
        novas_chaves = {}
        for chave, valor in resultado.items():
            chave_limpa = str(chave).strip().replace("_", " ").lower()
            novas_chaves[chave_limpa] = valor
        resultado = novas_chaves

    # Garante valores padrão se faltarem chaves
    padroes = opcoes.get("padroes")
    if isinstance(padroes, dict):
        for chave, valor_padrao in padroes.items():
            if chave not in resultado or resultado[chave] is None:
                resultado[chave] = valor_padrao

    # Aplica sub-instruções em campos específicos do dicionário
    campos = opcoes.get("campos")
    if isinstance(campos, dict):
        for chave, instrucao_campo in campos.items():
            if chave in resultado:
                resultado[chave] = aplicar_tratamento(instrucao_campo, resultado[chave])

    return resultado


def aplicar_tratamento(instrucoes, dado=None):
    """
    Função principal.
    Aceita `instrucoes` como `dict` ou `str` (JSON).
    Pode receber `dado` separado ou dentro de instrucoes["dado"].
    """
    if isinstance(instrucoes, str):
        instrucoes = json.loads(instrucoes)

    if not isinstance(instrucoes, dict):
        raise ValueError("instrucoes deve ser um dict ou uma string JSON válida.")

    valor = dado if dado is not None else instrucoes.get("dado")
    opcoes = instrucoes.get("opcoes", instrucoes)
    tipo = instrucoes.get("tipo")

    if tipo == "string" or (tipo is None and isinstance(valor, str)):
        return _tratar_string(valor, opcoes)

    if tipo == "lista" or (tipo is None and isinstance(valor, list)):
        return _tratar_lista(valor, opcoes)

    if tipo == "dict" or (tipo is None and isinstance(valor, dict)):
        return _tratar_dict(valor, opcoes)

    return valor

# 1. Usando dict direto em Python para STRING
ordem_str = {
    "dado": "  ola_mundo_ia  ",
    "limpar_pontas": True,
    "substituir": {"_": " "},
    "maiusculas": True,
}
print(aplicar_tratamento(ordem_str))  # "OLA MUNDO IA"

# 2. Usando JSON string para LISTA
ordem_lista_json = """
{
  "tipo": "lista",
  "dado": ["  gemini ", "", "gemini", "  whisper  ", null, "groq"],
  "remover_vazios": true,
  "remover_duplicados": true,
  "fatiar": {"inicio": 0, "fim": 2},
  "opcoes_item": {
    "limpar_pontas": true,
    "maiusculas": true
  }
}
"""
print(aplicar_tratamento(ordem_lista_json))  # ["GEMINI", "WHISPER"]

# 3. Usando dict para DICT (com padrões e tratamento de campo aninhado)
ordem_dict = {
    "tipo": "dict",
    "dado": {
        "modelo": "  Gemini_Flash ",
        "tokens_entrada": 120,
    },
    "padroes": {
        "tokens_saida": 0,
        "ok": True,
    },
    "campos": {
        "modelo": {
            "limpar_pontas": True,
            "substituir": {"_": " "},
            "minusculas": True,
        }
    },
}
print(json.dumps(aplicar_tratamento(ordem_dict), indent=2, ensure_ascii=False))
