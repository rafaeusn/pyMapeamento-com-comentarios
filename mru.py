# --- Algoritmo MRU (Most Recently Used) ---
# O mais recentemente usado é o primeiro a sair.
# Remove a página que foi usada por último.
def mru(paginas, limite_quadros):
    quadros = [] # lista pra guardar as paginas na memoria
    ultima_pagina = paginas[-1] # checar no final onde ela parou
    
    for pagina in paginas:
        if pagina in quadros:
            # opa, ja ta na memoria.
            # como ela foi usada agora, ela vira a "mais recente"
            quadros.remove(pagina) 
            quadros.append(pagina) # joga ela pro fim da fila (mais recente)
        else:
            # pagina nao ta na memoria
            if len(quadros) < limite_quadros:
                # tem espaco, so adicionar
                quadros.append(pagina)
            else:
                # sem espaco, aqui o MRU é meio estranho:
                # ele tira a MAIS recente (a ultima da lista)
                quadros.pop(-1)
                quadros.append(pagina)

    # imprimir onde a ultima pagina foi parar            
    indice_ultima_pagina = quadros.index(ultima_pagina) if ultima_pagina in quadros else None

    # somamos 1 pq indice de lista começa em 0, mas quadro a gente conta do 1
    indice_legivel = indice_ultima_pagina + 1 if indice_ultima_pagina is not None else "N/A"
    
    print("Quadros finais:", quadros)
    print(f"MRU A última página ({ultima_pagina}) está no quadro:", indice_legivel, "\n")

#Sequências
sequencias = [
    [4, 3, 25, 8, 19, 6, 25, 8, 16, 35, 45, 22, 8, 3, 16, 25, 7],
    [4, 5, 7, 9, 46, 45, 14, 4, 64, 7, 65, 2, 1, 6, 8, 45, 14, 11],
    [4, 6, 7, 8, 1, 6, 10, 15, 16, 4, 2, 1, 4, 6, 12, 15, 16, 11]
]

limite_quadros = 8 # nosso limite de memoria

#MRU em cada sequência
for i, paginas in enumerate(sequencias, 1):
    print(f"===== Sequência {i} =====")
    mru(paginas, limite_quadros)