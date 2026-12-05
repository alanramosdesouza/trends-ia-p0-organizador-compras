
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

    prioridades = {
    "alta": 3,
    "média": 2,
    "baixa": 1
}

compras_ordenadas = sorted(
    compras,
    key=lambda x: (
        prioridades[x['prioridade']],
        x['preco'],
        x['parcelas']
    ),
    reverse=True
)

print()
print("=== Lista de Compras ===")
for i, compra in enumerate(compras_ordenadas, start=1):
    print(f"{i}. Produto: {compra['nome']}, Preço: R$ {compra['preco']:.2f}, Parcelas: {compra['parcelas']}x, Prioridade: {compra['prioridade'].capitalize()}")