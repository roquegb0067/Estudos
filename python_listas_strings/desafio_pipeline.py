raw_line = "  sistemas de ia ;  ; APRENDIZADO DE MAQUINA\n ; redes neurais  ;   "
def preparar_topicos(texto_bruto): 
  lista = texto_bruto.split(";")
  for item in lista:
    item.strip().lower()
    if item not null or "" or " ":
      lista_tratada.append(item)
preparar_topicos(raw_line)
print(lista_tratada)