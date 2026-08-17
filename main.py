import gerador_cpf, validador_cpf

while True:
    print('Olá! Selecione a opção desejada:')
    print('(1) - Gerar CPF')
    print('(2) - Validar CPF')
    print('(3) - Encerrar')

    opcao = input('Opção: ')
    if opcao not in "123":
        print('Opção inválida!')
        continue

    if opcao == '1':
        cpf_gerado = gerador_cpf.gerador_de_cpf()
        print(cpf_gerado)

    elif opcao == '2':
        entrada_cpf = input('Informe um cpf: ')
        if not validador_cpf.formato_valido(entrada_cpf):
            print("Formato inválido!\nFavor informar um CPF de 11 digitos númericos.")
            continue
        else:
            if validador_cpf.validador_cpf(entrada_cpf):
                print(f'CPF: {entrada_cpf} é válido!')
            else:
                print(f'CPF: {entrada_cpf} é inválido!')

    else:
        break