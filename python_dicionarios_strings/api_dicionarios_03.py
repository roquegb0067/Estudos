frases_brutas = [
    "  usar_ia_no_backend  ",
    "  tratar_strings_em_python\n",
    "  listas_e_dicionarios  ",
    "  ignorar_essa_quarta  ",
]
def preparar_top_3(listas_frases): 
  limpas = []
  for item in listas_frases:
    limpas.append(item.strip().replace("_", " "))
  return limpas[:3]
top_3 = preparar_top_3(frases_brutas)
print(top_3)
for i, topico in enumerate(top_3, start=1):
  print(f"#{index}: {topico}")