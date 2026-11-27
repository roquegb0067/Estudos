requisicoes = [
    {"modelo": "gemini-flash", "uso": {"tokens_entrada": 120, "tokens_saida": 80}},
    {"modelo": "gemini-pro", "uso": {"tokens_entrada": 500}},  # sem tokens_saida
    {"modelo": "gemini-flash", "uso": {"tokens_entrada": 50, "tokens_saida": 150}},
]
def calcular_total_tokens(listas_req): 
  total = 0
  for item in listas_req:
    uso = item.get("uso", {})
    total += uso.get("tokens_entrada", 0)+uso.get("tokens_saida", 0)
  return total
total_tokens = calcular_total_tokens(requisicoes)
print(f"Total de tokens consumidos:  {total_tokens}")