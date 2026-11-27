logs = [
    "  [INFO] API Gemini respondeu em 210ms  ",
    " [ERROR] Timeout na API do YouTube\n",
    "   ",
    "[WARN] Quota quase no limite",
    "  [ERROR] Token invalido no webhook  ",
]
def filtrar_erros(lista_logs):
  erro = []
  for item in lista_logs:
    logs_tratados = item.strip()
    if logs_tratados.strip():
      if "[ERROR]" in logs_tratados: 
        erro.append(logs_tratados)
  return erro
erros = filtrar_erros(logs)
print(erros)
texto_junto = " / ".join(erros)
print(f"Mensagens válidas ({len(erros)}): {texto_junto}")
