respostas_api = [
    {"servico": "gemini", "latencia_ms": 240, "ok": True},
    {"servico": "youtube", "latencia_ms": 980, "ok": False},
    {"servico": "gemini", "latencia_ms": 190, "ok": True},
    {"servico": "whisper", "ok": True},  # repare que faltou 'latencia_ms' aqui!
]
def resumir_sucessos(listas_respostas):
  detalhes = []
  for item in listas_respostas:
    if item.get("ok"):
      latencia = item.get("latencia, ms", 0)
      detalhes.append(f"{item['servico']} ({latencia}ms)")
  return detalhes
sucessos = resumir_sucessos(respostas_api)
texto_formatado = " | ".join(sucessos)
print(f"Sucessos ({len(sucessos)}): {texto_formatado}")

