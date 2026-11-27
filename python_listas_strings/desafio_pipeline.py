raw_line = "  sistemas de ia ;  ; APRENDIZADO DE MAQUINA\n ; redes neurais  ;   "
def preparar_topicos(texto_bruto): 
  lista_limpa = []
  lista = texto_bruto.split(";")
  for item in lista:
    lista_tratada = item.strip().lower()
    if lista_tratada.strip():
      lista_limpa.append(lista_tratada)
  return lista_limpa
lista_final = preparar_topicos(raw_line)
print(lista_final)
texto_formatado = " | ".join(lista_final)
print(f"Tópicos ({len(lista_final)}): {texto_formatado}")
