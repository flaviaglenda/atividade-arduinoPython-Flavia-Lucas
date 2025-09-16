# Flávia Glenda e Lucas Randal
estoque_atual = {
    "canetas": 150,
    "cadernos": 95,
    "borrachas": 60,
    "lápis": 120,
    "marcadores": 40,
    "grampeadores": 30,
    "réguas": 70,
    "blocos de notas": 20
}

movimentacoes_dia = [
    ("canetas", "saída", 25),
    ("cadernos", "entrada", 10),
    ("borrachas", "saída", 50),
    ("lápis", "entrada", 30),
    ("marcadores", "entrada", 15),
    ("grampeadores", "saída", 10),
    ("réguas", "saída", 25),
    ("blocos de notas", "entrada", 50),
    ("canetas", "saída", 50),
    ("papel sulfite", "entrada", 200),     
    ("clips", "entrada", 500),              
    ("marcadores", "saída", 30),
    ("grampeadores", "entrada", 20),
    ("lápis", "saída", 100),
    ("borrachas", "entrada", 20)
]

def atualizar_estoque(estoque, movimentacoes):
    for produto, tipo, quantidade in movimentacoes:
        if tipo == "entrada":
            if produto in estoque:
                estoque[produto] += quantidade
            else:
                estoque[produto] = quantidade
        elif tipo == "saída":
            if produto in estoque:
                estoque[produto] -= quantidade
            else:
                estoque[produto] = -quantidade  
    return estoque

def identificar_estoque_baixo(estoque, limite=50):
    return [produto for produto, quantidade in estoque.items() if quantidade <= limite]

estoque_atualizado = atualizar_estoque(estoque_atual, movimentacoes_dia)
produtos_para_reposicao = identificar_estoque_baixo(estoque_atualizado)

print(" RELATÓRIO DE ESTOQUE ATUALIZADO ")
for produto, quantidade in estoque_atualizado.items():
    print(f"{produto}: {quantidade} unidades")

print("\n PRODUTOS QUE PRECISAM DE REPOSIÇÃO (menos de 50 unidades)")
if produtos_para_reposicao:
    for produto in produtos_para_reposicao:
        print(f"- {produto}")
else:
    print("Todos os produtos estão com estoque adequado.")
