def ler_nota(mensagem):
    while True:
        try:
            nota = float(input(mensagem))

            if nota >= 0 and nota <= 10:
                return nota
            else:
                print('Nota inválida!')

        except ValueError:
            print('Nota inválida!')

with open("filmes.txt","r") as filmes:
    linhas=filmes.readlines()
    for linha in linhas:
        nome=linha.strip()
        n1=ler_nota(f"Dê nota pro filme {linha}: ")
        with open("filmes_avaliacao.txt","a") as filmes_avaliacao:
            filmes_avaliacao.write(f"{nome},{n1}\n")


