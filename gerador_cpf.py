from random import randint

def gerador_de_cpf() -> str:
    cpf = "".join(str(randint(0, 9)) for _ in range(9))

    soma_1 = sum(int(cpf[i]) * (10 - i) for i in range(9))
    digito_1 = (soma_1 * 10 % 11) % 10
    cpf += str(digito_1)
    
    soma_2 = sum(int(cpf[i]) * (11 - i) for i in range(10))
    digito_2 = (soma_2 * 10 % 11) % 10
    cpf += str(digito_2)
    return cpf