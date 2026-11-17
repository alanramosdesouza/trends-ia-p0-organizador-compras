
compras = []

resposta = "s"
while resposta.lower() == 's':
    nome = input("Digite o nome do produto: ")
    preco = float(input("Digite o preço do produto: "))
    parcelas = int(input("Digite o número de parcelas: "))
    prioridade = input("Digite a prioridade do produto (alta, média, baixa): ")
    
    compras.append({
        'nome': nome,
        'preco': preco,
        'parcelas': parcelas,
        'prioridade': prioridade
    })
    
    resposta = input("Deseja adicionar outro produto? (s/n): ")



for compra in compras:
    print(f"Produto: {compra['nome']}, Preço: {compra['preco']}, Parcelas: {compra['parcelas']} x, Prioridade: {compra['prioridade']}")