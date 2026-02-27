usuarios = {}

while True:
    print("1- cadastrar:")
    print("2- login")
    print("3- sair")
    opçao = input("escolha:")

    if opçao == "1":
        login = input("login: ").strip()
        if login in usuarios or login == "":
            print("login inválido ou ja existente.")
            continue
        senha = input("senha: ").strip()
        usuarios[login] = senha
        print("Usuario cadastrado")

    elif opçao == "2":
        login = input("Login ").strip()
        senha = input("senha: ").strip()
        if login in usuarios and usuarios[login] == senha:
            print("login realizado")
        else:
            print("login incorreto")

    elif opçao == "3":
        break