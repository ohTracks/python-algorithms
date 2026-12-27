def binary_search(lista, item, chave):
    lower = 0
    higher = len(lista) - 1

    while lower <= higher:
        mid = (lower + higher) // 2
        guess = lista[mid][chave]

        if guess == item:
            return mid

        if guess > item:
            higher = mid - 1
        else:
            lower = mid + 1

    return None

# my_list = [2, 5, 8, 12, 16, 21, 27, 34, 42, 50]

# print(binary_search(my_list, 42))
# print(binary_search(my_list, 8))

contatos = [
    {"nome": "João Silva", "telefone": "(11) 90000-0001"},
    {"nome": "Maria Oliveira", "telefone": "(11) 90000-0002"},
    {"nome": "Pedro Santos", "telefone": "(21) 90000-0003"},
    {"nome": "Ana Costa", "telefone": "(21) 90000-0004"},
    {"nome": "Lucas Ferreira", "telefone": "(31) 90000-0005"},
    {"nome": "Julia Martins", "telefone": "(31) 90000-0006"},
    {"nome": "Carlos Souza", "telefone": "(41) 90000-0007"},
    {"nome": "Beatriz Lima", "telefone": "(41) 90000-0008"},
    {"nome": "Rafael Alves", "telefone": "(51) 90000-0009"},
    {"nome": "Camila Rocha", "telefone": "(51) 90000-0010"}
]


goal = input("O que quer buscar? [nome / telefone] ")

if goal == 'telefone':
    contatos.sort(key=lambda contato: contato["nome"])

    objectiveName = input("Digite o Nome: ")

    index = binary_search(contatos, objectiveName, "nome")

    if index is not None:
        print(contatos[index]["telefone"])
    else:
        print("Contato não encontrado.")
elif goal == 'nome':
    contatos.sort(key=lambda contato: contato["telefone"])

    objectivePhone = input("Digite o telefone: ")

    index = binary_search(contatos, objectivePhone, "telefone")

    if index is not None:
        print(contatos[index]["nome"])
    else:
        print("Contato não encontrado.")
else:
    print("Invalido")
