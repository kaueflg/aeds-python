#inico do programa

print(f"Vamos descobrir se você foi aprovado ou reprovado.")

Nota_1 = int(input("Digite a primeira nota:"))

Nota_2 = int(input("Digite a segunda nota:"))

Nota_3 = int(input("Digite a terceira nota:"))

Nota_4 = int(input("Digite a quarta nota:"))

#observe que utilizamos a função int(), pois, sem ela, o Python entenderia que as notas seriam String

 

#condição para a aprovação do aluno.

media = (Nota_1 + Nota_2 + Nota_3 + Nota_4)/4

if media >= 7:

    situacao = "Aprovado"

else:

    situacao = "Reprovado"

 

#dadas as notas, mostramos a média final e a situação do aluno.

print(f"A média das notas é {media}:")

print(f"Você foi {situacao}!")