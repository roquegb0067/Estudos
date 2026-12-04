import json

payload_bruto = """
{
  "eventos": [
    {"modelo": "  Gemini_Flash  ", "tags": "api ; audio ;  ", "tokens": 150},
    {"modelo": "gemini_flash", "tags": "  API;texto  ", "tokens": 250},
    {"modelo": "  GEMINI_PRO ", "tags": "raciocinio ; ; codigo ", "tokens": 600},
    {"modelo": "   ", "tags": "ignorar", "tokens": 999},
    {"modelo": "gemini_pro", "tokens": 400}
  ]
}
"""


def normalizar_eventos(texto_json):
    dados = json.loads(texto_json)
    eventos = dados.get("eventos", [])
    resumo = {}

    for evento in eventos:
        modelo_bruto = evento.get("modelo") or ""
        modelo = modelo_bruto.strip().replace("_", " ").lower()

        # Ignora eventos sem nome de modelo válido
        if not modelo:
            continue

        # Trata tags: separa por ';', limpa cada uma e ignora vazias
        tags_brutas = evento.get("tags") or ""
        partes_tags = tags_brutas.split(";")
        tags_limpas = []
        for parte in partes_tags:
            parte_limpa = parte.strip().lower()
            if parte_limpa:
                tags_limpas.append(parte_limpa)

        tags_texto = ", ".join(tags_limpas)
        tokens = evento.get("tokens", 0)

        # Cria a estrutura do modelo na primeira vez que aparecer
        if modelo not in resumo:
            resumo[modelo] = {
                "tokens_totais": 0,
                "chamadas": 0,
                "tags": [],
            }

        resumo[modelo]["tokens_totais"] += tokens
        resumo[modelo]["chamadas"] += 1
        if tags_texto:
            resumo[modelo]["tags"].append(tags_texto)

    return resumo


resumo = normalizar_eventos(payload_bruto)
print(json.dumps(resumo, indent=2))

for i, (modelo, info) in enumerate(resumo.items(), start=1):
    print(f"{i}. {modelo} -> {info['tokens_totais']} tokens em {info['chamadas']} chamadas")
