valores_possiveis = [True, False]

total_casos = 0
casos_de_teste = [] #pra contar qiantos casos foram gerados e uma vazia p guardar os casos

for maior_de_idade in valores_possiveis: #cada for passa pelo true/false e vai gerar os casos
    for conta_ativa in valores_possiveis:
        for limite_credito in valores_possiveis:
            for cliente_premium in valores_possiveis:
                caso = [maior_de_idade, conta_ativa, limite_credito, cliente_premium] #vai juntar cada caso e contabilizar
                casos_de_teste.append(caso)
                total_casos = total_casos + 1 #aumenta o contador a cada caso criado

print("Total de casos de teste gerados:", total_casos)
print()
print("Alguns exemplos de casos gerados:")
print("(ordem: maior_de_idade, conta_ativa, limite_credito, cliente_premium)")
print()

for i in range(5):
    print("Caso", i + 1, ":", casos_de_teste[i])

