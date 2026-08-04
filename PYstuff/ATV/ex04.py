#Em uma loja de produtos eletronicos tem os seguintex produtos em estoque: moniyor, teclado, mouse, headset
#O gerente te pediu para adicionar webcam no final da lista. Atualizar o teclado para teclado mecanico. verificar se tem impressora na lista. emover o mouse da lista

estoque = ["monitor", "teclado", "mouse", "headset"]
estoque.append ("webcam")
print(estoque)
posicao_teclado = estoque.idex("teclado")
print(estoque_teclado)
estoque[1] = "teclado mecânico"
print(estoque)
impressora_no_estoque = "impressora" in estoque
print("impressora no estoque?", impressora_no_estoque)
estoque.remove("mouse")
print(estoque)

