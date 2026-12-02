
compras = []

resposta = "s"
while resposta.lower() == 's':
    nome = input("Digite o nome do produto: ").strip()
    while not nome:
        nome = input("Nome inválido! Digite o nome do produto: ").strip()

    while True:
        try:
            preco = float(input("Digite o preço do produto: "))
            if preco <= 0:
                print("O preço deve ser maior que zero. Tente novamente.")
                continue
            break
        except ValueError:
            print("Preço inválido! Digite um número válido.")

    while True:
        try:
            parcelas = int(input("Digite o número de parcelas: "))
            if parcelas <= 0:
                print("O número de parcelas deve ser maior que zero. Tente novamente.")
                continue
            break
        except ValueError:
            print("Número de parcelas inválido! Digite um número válido.")

    prioridade = input("Digite a prioridade do produto (alta, média, baixa): ")

    while prioridade.lower() not in ['alta', 'média', 'baixa']:
        prioridade = input("Prioridade inválida! Digite a prioridade do produto (alta, média, baixa): ")

    prioridade = prioridade.lower()
    
    compras.append({
        'nome': nome,
        'preco': preco,
        'parcelas': parcelas,
        'prioridade': prioridade
    })
    
    resposta = input("Deseja adicionar outro produto? (s/n): "
)



for compra in compras:
    print(f"Produto: {compra['nome']}, Preço: {compra['preco']}, Parcelas: {compra['parcelas']}x, Prioridade: {compra['prioridade']}")