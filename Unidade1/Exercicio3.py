filmes = ["A Origem", "O Poderoso Chefão", "Parasita", "Homem-Aranha: Sem Volta Para Casa" , "O Fabuloso Destino de Amélie Poulain"]

 

print("Bem vindo ao sistema de classificação de filmes!")

print("Você pode classificar os filmes que assistiu, as notas vão de 1 a 5 estrelas.")

print("Digite 0 para parar de classificar um filme.\n")

 

for filme in filmes:

    while True:

        classificacao = input(f"Qual a sua nota para'{filme}' de 1 a 5? (ou 0 para parar): ")

        if classificacao == '0':

            print(f"A sua avaliação para o filme {filme}' foi interrompida.")

            break  # Encerra o loop interno com "break"

        classificacao = int(classificacao)

        if classificacao < 1 or classificacao > 5:

            print("Sua avaliação deve ser entre 1 e 5 estrelas. Tente novamente.")

        else:

            print(f"Sua avaliação para o filme {filme}' ficou com {classificacao} estrelas.\n")

            break  # Sai do loop interno

 

print()