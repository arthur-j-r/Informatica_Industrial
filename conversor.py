
def converter_endereco(variavel):
    variavel = variavel.strip().upper()

    tipo = variavel[0:1]
    numero = variavel[1:]

    if not numero.isdigit():
        raise ValueError("Variável inválida.")

    # Endereços base do CLP WEG
    bases = {
        "X": 0x0000,
        "Y": 0x0100,
        "M": 0x0200,
        "S": 0x0800,
        "D": 0x4338
    }

    if tipo not in bases:
        raise ValueError("Utilize X, Y, M, S ou D.")

    # Entradas e saídas utilizam numeração octal
    if tipo in ("X", "Y"):
        n = int(numero, 8)

        if not 0 <= n <= 255:
            raise ValueError("Endereço fora da faixa.")

    # Demais variáveis utilizam numeração decimal
    else:
        n = int(numero, 10)

    endereco = bases[tipo] + n

    # Validação das memórias M
    if tipo == "M":
        if 8000 <= n <= 8511:
            endereco = 0x0F00 + (n - 8000)

        elif not 0 <= n <= 1535:
            raise ValueError("Memória M fora da faixa.")

    # Validação das memórias S
    if tipo == "S":
        if not 0 <= n <= 1023:
            raise ValueError("Memória S fora da faixa.")

    # Validação dos registradores D
    if tipo == "D":
        if not (0 <= n <= 2047 or 8000 <= n <= 8511):
            raise ValueError("Registrador D fora da faixa.")

    return endereco


def main():

    print("=" * 45)
    print("CONVERSOR MODBUS - WEG TPW04-224")
    print("=" * 45)

    while True:

        variavel = input(
            "\nDigite a variável ou SAIR: "
        ).strip().upper()

        if variavel == "SAIR":
            break

        try:
            endereco = converter_endereco(variavel)

            hexadecimal = f"0x{endereco:04X}"

            tipo = variavel[0]
            numero = variavel[1:]

            if tipo == "D":
                funcao = "read_hr"
            else:
                funcao = "read_memory"

            print("-" * 45)
            print(f"Variável: {variavel}")
            print(f"Hexadecimal: {hexadecimal}")
            print(f"Decimal: {endereco}")

            print("\nCódigo Python:")
            print(
                f"value{tipo}_{numero} = "
                f"await plc.{funcao}({hexadecimal})"
            )
            print("-" * 45)

        except ValueError as erro:
            print(f"Erro: {erro}")


if __name__ == "__main__":
    main()
