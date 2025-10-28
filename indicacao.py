notas=[]
with open("filmes_avaliacao.txt","r") as filmes_avaliacao:
    linhas=filmes_avaliacao.readlines()
    for linha in linhas:
        partes=linha.strip().split(",")
        if len(partes)==3:
            ano,nome,nota=partes
            notas.append((nome.strip(),float(nota.strip())))
maiores_notas=sorted(notas,key=lambda x:(-x[1],x[0]))[:5]
with open("filmes_indicacao","a") as filmes_indicacao:
    for nome, nota in maiores_notas:
        filmes_indicacao.write(f"{nome},{nota}\n")
