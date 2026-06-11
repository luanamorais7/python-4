vendedores = int(input("Quantos vendedores: "))
dias = int(input("Quantos dias: "))

melhor_vendedor = ""
melhor_total = 0
maior_venda = 0

for i in range(vendedores):
    nome = input(f"Nome do vendedor {i+1}: ")
    total = 0
    
    for j in range(dias):
        venda = float(input(f"Venda do {nome} no dia {j+1}: R$ "))
        total += venda
        
        if venda > maior_venda:
            maior_venda = venda
    
    if total > melhor_total:
        melhor_total = total
        melhor_vendedor = nome


print(f"\nMelhor vendedor: {melhor_vendedor} (R$ {melhor_total:})")
print(f"Maior venda: R$ {maior_venda:}")

print("RELATÓRIO FINAL")
print("Total vendido pela equipe:", melhor_total)
print("Vendedor que mais vendeu:", melhor_vendedor)