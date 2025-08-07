from sysConsulta import menuConsulta

menuConsulta.linhaDiv()

nome_arq = "nomes.txt"

if menuConsulta.validarArquivo(nome_arq):
    print("Arquivo Encontrado...")
else:
    print("ERRO! Arquivo não encontrado!")

menuConsulta.menu()
