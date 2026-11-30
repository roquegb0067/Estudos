import json
payload_json = """
{
  "requisicoes": [
    {"modelo": "gemini-flash", "uso": {"tokens_entrada": 120, "tokens_saida": 80}},
    {"modelo": "gemini-pro", "uso": {"tokens_entrada": 500}, "erro": null},
    {"modelo": "gemini-flash", "uso": {"tokens_entrada": 50, "tokens_saida": 150}},
    {"modelo": "whisper-1", "uso": {"tokens_entrada": 300, "tokens_saida": 0}}
  ]
}
"""
def processar_payload(texto_json): 
  dados = json.loads(texto_json)
  lista_req = dados.get("requisicoes", [])
  return json_tratado
def agrupar_tokens_por_modelo(lista_req):
  resumo = {}
  for item in lista_req:
    modelo = item.get("modelo", "desconhecido")
    uso = item.get("uso", {})
    tokens = uso.get("tokens_entrada", 0)
    uso.get("tokens_saida", 0)
    if modelo not in resumo:
      resumo[modelo] = 0
    resumo[modelo] += tokens
    return resumo
dicionario = processar_payload(payload_json)
resumo = agrupar_tokens_por_modelo(dicionario)
for modelo, total in resumo.items():
  print(f"{modelo}: {total} tokens")