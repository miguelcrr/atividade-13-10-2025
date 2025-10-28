with open("filmes_indicacao","r") as filmes_indicacao:
    for filme in filmes_indicacao.readlines():
        print(filme)