def formato_valido(cpf:str) -> bool:
    return cpf.isdigit() and len(cpf) == 11

def validador_cpf (cpf: str) -> bool:
    if cpf == cpf[0]*11:
        return False
    
    soma_1 = sum(int(cpf[i]) * (10 - i) for i in range(9))
    digito_1 = (soma_1 * 10 % 11) % 10

    soma_2 = sum(int(cpf[i]) * (11 - i) for i in range(10))
    digito_2 = (soma_2 * 10 % 11) % 10

    return cpf[-2:] == f'{digito_1}{digito_2}'