
import json
def verificar_credenciais():
    while True:
        verificar = False
        usuario = input('► Insira seu usuário:').strip()

        if usuario == '0':
            return False
        else:
            for cadastros in lista:
                confirmacao = cadastros['usuario']

                if confirmacao == usuario:
                    verificar = True
                    break

            if not verificar:
                print()
                print('─' * 40)
                print('Usuário incorreto.'.center(40))
                print('Digite 0 para voltar ao menu principal.'.center(40))
                print('─' * 40)
                continue

            if verificar:
                while True:
                    verificar = False
                    senha = input('► Insira sua senha:').strip()

                    if senha == '0':
                        return False


                    else:
                        login = usuario, senha
                        for cadastros in lista:
                            confirmacao1 = cadastros['usuario'], cadastros['senha']
                            if confirmacao1 == login:
                                verificar = True
                                usuario_logado = cadastros
                                break

                        if not verificar:
                            print()
                            print('─' * 40)
                            print('Senha incorreta.'.center(40))
                            print('Digite 0 para voltar ao menu principal.'.center(40))
                            print('─' * 40)

                        if verificar:
                            break
                break


    return usuario_logado

def validar_email(email):
    if email.endswith('@gmail.com') or email.endswith('@hotmail.com'):
        return True
    else:
        return False

def validar_senha(senha):
    if len(senha) >= 10:
        return True
    else:
        return False

def validar_usuario(usuario):
    return len(usuario) > 0

def verificar_usuario_disponivel(usuario):
    for cadastros in lista:
        if cadastros['usuario'] == usuario:
            return False
    else:
        return True

def verificar_email_disponivel(email):
    for cadastros in lista:
        if cadastros['email'] == email:
            return False
    else:
        return True

def alterar_cargo():
    print('═' * 40)
    print('ALTERAR CARGO'.center(40))
    print('═' * 40)
    while True:
        usuario_escolha = input('► Insira o usuário do funcionário:').strip()
        if usuario_escolha == '0':
            return
        for cadastros in lista:
            confirmacao = cadastros['usuario']
            if confirmacao == usuario_escolha:
                usuario_encontrado = cadastros
                if usuario_encontrado['cargo'] == 'admin':
                    print()
                    print('─' * 40)
                    print('Você não pode mudar o cargo de um admin.'.center(40))
                    print('Digite 0 para voltar.'.center(40))
                    print('─' * 40)
                    break
                else:
                    print('─' * 40)
                    print('[1] Funcionário [2] Admin [0] Voltar'.center(40))
                    print('─' * 40)
                    while True:
                        novo_cargo = input('► Escolha um cargo:')

                        if novo_cargo == '1':
                            novo_cargo = 'funcionario'
                            usuario_encontrado['cargo'] = novo_cargo
                            salvar_cadastros(lista)
                            print('═' * 40)
                            print('CARGO ALTERADO COM SUCESSO!'.center(40))
                            print('═' * 40)
                            return
                        elif novo_cargo == '2':
                            novo_cargo = 'admin'
                            usuario_encontrado['cargo'] = novo_cargo
                            salvar_cadastros(lista)
                            print('═' * 40)
                            print('CARGO ALTERADO COM SUCESSO!'.center(40))
                            print('═' * 40)
                            return

                        elif novo_cargo == '0':
                            return

                        else:
                            print()
                            print('─' * 40)
                            print('Cargo inválido.'.center(40))
                            print('Digite 0 para voltar.'.center(40))
                            print('─' * 40)

        else:
            print()
            print('─' * 40)
            print('Usuário não encontrado.'.center(40))
            print('Digite 0 para voltar.'.center(40))
            print('─' * 40)

def alterar_credenciais(usuario_logado):
    while True:
        print('═' * 40)
        print('ALTERAR CREDENCIAIS'.center(40))
        print('═' * 40)
        print('[1]Alterar senha')
        print('[2]Alterar usuário')
        print('[3]Alterar e-mail')
        print('[4]Alterar nome')
        print('[5]Voltar')
        print('═' * 40)
        comando = input('► Escolha uma opção:')

        if comando == '1':
            print('═' * 40)
            print('ALTERAR SENHA'.center(40))
            print('═' * 40)
            while True:
                senha_confirmar = input('► Confirme sua senha:')
                if senha_confirmar == '0':
                    break
                elif senha_confirmar == usuario_logado['senha']:
                    while True:
                        senha = input('► Insira sua nova senha:').strip()
                        if senha == '0':
                            break
                        elif senha == usuario_logado['senha']:
                            print()
                            print('─' * 40)
                            print('A nova senha não pode ser igual a anterior.'.center(40))
                            print('Digite 0 para voltar.'.center(40))
                            print('─' * 40)
                        else:
                            if validar_senha(senha):
                                usuario_logado['senha'] = senha
                                salvar_cadastros(lista)
                                print('═' * 40)
                                print('SENHA ALTERADA COM SUCESSO!'.center(40))
                                print('═' * 40)
                                break
                            print()
                            print('─' * 40)
                            print('No mínimo 10 caracteres.'.center(40))
                            print('─' * 40)
                    break
                else:
                    print()
                    print('─' * 40)
                    print('Senha incorreta.'.center(40))
                    print('Digite 0 para voltar.'.center(40))
                    print('─' * 40)
            break
        elif comando == '2':
            print('═' * 40)
            print('ALTERAR USUÁRIO'.center(40))
            print('═' * 40)
            while True:
                senha = input('► Confirme sua senha:')
                if senha == '0':
                    break
                elif senha == usuario_logado['senha']:
                    while True:
                        usuario = input('► Insira seu novo usuário:').strip()
                        if usuario == '0':
                            break
                        if validar_usuario(usuario):
                            if verificar_usuario_disponivel(usuario):
                                usuario_logado['usuario'] = usuario
                                salvar_cadastros(lista)
                                print('═' * 40)
                                print('USUÁRIO ALTERADO COM SUCESSO!'.center(40))
                                print('═' * 40)
                                break
                            else:
                                print()
                                print('─' * 40)
                                print('Usuário já existe.'.center(40))
                                print('Digite 0 para voltar.'.center(40))
                                print('─' * 40)
                        else:
                            print()
                            print('─' * 40)
                            print('Esse campo não pode ser vazio.'.center(40))
                            print('Digite 0 para voltar.'.center(40))
                            print('─' * 40)
                    break
                else:
                    print()
                    print('─' * 40)
                    print('Senha incorreta.'.center(40))
                    print('Digite 0 para voltar.'.center(40))
                    print('─' * 40)
            break

        elif comando == '3':
            print('═' * 40)
            print('ALTERAR E-MAIL'.center(40))
            print('═' * 40)
            while True:
                senha_confirmar = input('► Confirme sua senha:')
                if senha_confirmar == '0':
                    break
                elif senha_confirmar == usuario_logado['senha']:
                    while True:
                        email_novo = input('► Insira seu novo e-mail:').strip()
                        if email_novo == '0':
                            break
                        email = email_novo
                        if verificar_email_disponivel(email):
                            if validar_email(email):
                                usuario_logado['email'] = email_novo
                                print('═' * 40)
                                print('E-MAIL ALTERADO COM SUCESSO!'.center(40))
                                print('═' * 40)
                                salvar_cadastros(lista)
                                break
                            if not validar_email(email):
                                print()
                                print('─' * 40)
                                print('E-mail inválido.'.center(40))
                                print('Digite 0 para voltar.'.center(40))
                                print('─' * 40)
                        else:
                            print()
                            print('─' * 40)
                            print('Esse e-mail já está em uso.'.center(40))
                            print('Digite 0 para voltar.'.center(40))
                            print('─' * 40)
                    break
                else:
                    print()
                    print('─' * 40)
                    print('Senha incorreta.'.center(40))
                    print('Digite 0 para voltar.'.center(40))
                    print('─' * 40)
            break
        elif comando == '4':
            print('═' * 40)
            print('ALTERAR NOME'.center(40))
            print('═' * 40)
            while True:
                senha_confirmar = input('► Confirme sua senha:')
                if senha_confirmar == '0':
                    break
                elif senha_confirmar == usuario_logado['senha']:
                    while True:
                        nome_novo = input('► Insira seu nome:').strip()
                        if len(nome_novo) <= 0:
                            print('─' * 40)
                            print('Esse campo não pode ficar vazio.'.center(40))
                            print('─' * 40)
                        else:
                            break
                    usuario_logado['nome'] = nome_novo
                    salvar_cadastros(lista)
                    print('═' * 40)
                    print('NOME ALTERADO COM SUCESSO!'.center(40))
                    print('═' * 40)
                    break
                else:
                    print()
                    print('─' * 40)
                    print('Senha incorreta.'.center(40))
                    print('Digite 0 para voltar.'.center(40))
                    print('─' * 40)

        elif comando == '5':
            print()
            print('─' * 40)
            print('Voltando...'.center(40))
            print('─' * 40)
            break

        else:
            print()
            print('─' * 40)
            print('Comando inválido.'.center(40))
            print('─' * 40)

def mostrar_informacoes_funcionario():
    print('═' * 40)
    print('INFORMAÇÕES DO FUNCIONARIO'.center(40))
    print('═' * 40)
    while True:
        usuario_escolha = input('► Insira o usuário do funcionário:').strip()
        if usuario_escolha == '0':
            break
        for cadastros in lista:
            confirmacao = cadastros['usuario']
            if confirmacao == usuario_escolha:
                print('═' * 40)
                print('INFORMAÇÕES DO FUNCIONÁRIO'.center(40))
                print('═' * 40)
                print(f"Nome: {cadastros['nome']}")
                print(f"Usuário: {cadastros['usuario']}")
                print(f"Idade: {cadastros['idade']}")
                print(f"E-mail: {cadastros['email']}")
                print(f"Cargo: {cadastros['cargo']}")
                print('═' * 40)
                print('Digite 0 para voltar.'.center(40))
                print('─' * 40)
                break
        else:
            print()
            print('─' * 40)
            print('Usuário não existe.'.center(40))
            print('Digite 0 para voltar.'.center(40))
            print('─' * 40)

def excluir_usuario():
    print('═' * 40)
    print('EXCLUIR USUÁRIO'.center(40))
    print('═' * 40)
    while True:
        usuario_escolha = input('► Insira o usuário do funcionário:').strip()
        if usuario_escolha == '0':
            break
        for cadastros in lista:
            confirmacao = cadastros['usuario']
            if confirmacao == usuario_escolha:
                usuario_encontrado = cadastros
                if usuario_encontrado['cargo'] == 'admin':
                    print()
                    print('─' * 40)
                    print('Você não pode remover um admin.'.center(40))
                    print('─' * 40)
                    break
                else:
                    usuario_encontrado = cadastros
                    lista.remove(usuario_encontrado)
                    print('═' * 40)
                    print('USUÁRIO REMOVIDO COM SUCESSO!'.center(40))
                    print('═' * 40)
                    salvar_cadastros(lista)
                    return
        else:
            print()
            print('─' * 40)
            print('Usuário não encontrado.'.center(40))
            print('Digite 0 para voltar.'.center(40))
            print('─' * 40)

def sair():
    print()
    print('─' * 40)
    print('Saindo.'.center(40))
    print('─' * 40)

def comando_invalido():
    print()
    print('─' * 40)
    print('Comando inválido.'.center(40))
    print('─' * 40)

def menu_usuario(usuario_logado):


    if usuario_logado['cargo'] == 'funcionario':
        while True:
            print('═' * 40)
            print('MENU DO FUNCIONÁRIO'.center(40))
            print('═' * 40)
            print(' [1] Mostrar informações do usuário')
            print(' [2] Alterar credenciais')
            print(' [3] Sair')
            print('═' * 40)
            comando = input('► Escolha uma opção:')

            if comando == '1':
                print('═' * 40)
                print('INFORMAÇÕES DO FUNCIONÁRIO'.center(40))
                print('═' * 40)
                print(f"Nome: {usuario_logado['nome']}")
                print(f"Usuário: {usuario_logado['usuario']}")
                print(f"Idade: {usuario_logado['idade']}")
                print(f"E-mail: {usuario_logado['email']}")
                print(f"Cargo: {usuario_logado['cargo']}")

            elif comando == '2':
                alterar_credenciais(usuario_logado)

            elif comando == '3':
                sair()
                break
            else:
                comando_invalido()

    if usuario_logado['cargo'] == 'admin':

        while True:
            print('═' * 40)
            print('MENU ADMINISTRATIVO'.center(40))
            print('═' * 40)
            print(' [1] Mostrar informações de funcionário')
            print(' [2] Alterar credenciais')
            print(' [3] Alterar cargo de funcionário')
            print(' [4] Excluir usuário')
            print(' [5] Sair')
            print('═' * 40)

            comando = input('► Escolha uma opção:')

            if comando == '1':
                mostrar_informacoes_funcionario()

            elif comando == '2':
                alterar_credenciais(usuario_logado)


            elif comando == '3':
                alterar_cargo()


            elif comando == '4':
                excluir_usuario()

            elif comando == '5':
                sair()
                break
            else:
                comando_invalido()

def validar_idade(idade):
    if idade < 14:
        return False
    if idade > 100:
        return False
    else:
        return True

def cadastro():
        print()
        print('═' * 40)
        print('CADASTRO DE USUÁRIO'.center(40))
        print('═' * 40)
        while True:
            while True:
                usuario = input('► Insira seu usuário:').strip()
                if verificar_usuario_disponivel(usuario):
                    break
                else:
                    print()
                    print('─' * 40)
                    print('Esse usuário já existe.'.center(40))
                    print('─' * 40)
            if validar_usuario(usuario):
                print()
                break
            else:
                print()
                print('─'*40)
                print('Esse campo não pode ficar vazio.'.center(40))
                print('─' * 40)
        while True:
            senha = input('► Insira sua senha:').strip()
            if validar_senha(senha):
                break

            print()
            print('─'*40)
            print('No mínimo 10 caracteres.'.center(40))
            print('─' * 40)
        print()
        while True:
            nome = input('► Insira seu nome:').strip()
            if len(nome) <= 0:
                print()
                print('─' * 40)
                print('Esse campo não pode ficar vazio.'.center(40))
                print('─' * 40)
            else:
                break
        print()
        while True:
            try:
                idade = int(input('► Insira sua idade:').strip())
                if validar_idade(idade):
                    print()
                    break
                else:
                    print()
                    print('─' * 40)
                    print('Idade inválida.'.center(40))
                    print('─' * 40)
            except ValueError:
                print()
                print('─' * 40)
                print('Esse campo deve ser um número.'.center(40))
                print('─' * 40)
        while True:
            while True:
                email = input('► Insira seu e-mail:').strip()
                if verificar_email_disponivel(email):
                    break
                else:
                    print()
                    print('─' * 40)
                    print('Esse e-mail já está em uso.'.center(40))
                    print('─' * 40)
            if validar_email(email):
                print()
                break
            else:
                print()
                print('─' * 40)
                print('E-mail inválido.'.center(40))
                print('─' * 40)

        cadastros = {'usuario': usuario,
                     'senha': senha,
                     'nome': nome,
                     'idade': idade,
                     'email': email,
                     'cargo': 'funcionario'
                     }
        print('═' * 40)
        print('CADASTRO REALIZADO!'.center(40))
        print('═' * 40)
        lista.append(cadastros)
        salvar_cadastros(lista)

def salvar_cadastros(lista):
    with open('cadastros.json', 'w') as cadastros:
        json.dump(lista,cadastros,  indent=4)

def carregar_cadastros():
    try:
        with open('cadastros.json', 'r') as cadastros:
            cadastros_salvos = json.load(cadastros)
            return cadastros_salvos
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print('Arquivo JSON vazio ou corrompido.'.center(40))
        return []

lista = carregar_cadastros()


while True:
    print('═'* 40)
    print('SISTEMA DE GERENCIAMENTO'.center(40))
    print('DE USUÁRIOS'.center(40))
    print('═' * 40)
    print(' [1] Cadastrar usuário')
    print(' [2] Fazer login')
    print(' [3] Encerrar')
    print('═' * 40)
    comando = input('► Escolha uma opção:')
    if comando == '1':
        cadastro()

    elif comando == '2':
        while True:
            print('═' * 40)
            print('LOGIN'.center(40))
            print('═' * 40)
            resultado = verificar_credenciais()
            if resultado:
                menu_usuario(resultado)
                break
            if not resultado:
                break


    elif comando == '3':
        print()
        print('─' * 40)
        print('Encerrando.'.center(40))
        print('─' * 40)
        salvar_cadastros(lista)
        break

    else:
        print()
        print('─' * 40)
        print('Comando inválido.'.center(40))
        print('─' * 40)