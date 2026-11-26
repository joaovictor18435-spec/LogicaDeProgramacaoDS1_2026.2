# TODO: Implemente o carrinho de compras
carrinho_compras = []

# Adicione 3 produtos e ordene a lista
for i in range (3):
    adicao = str(input("adicione produtos ao seu carrinho de compra:"))
    carrinho_compras.append(adicao)
carrinho_compras.sort()
print(carrinho_compras)