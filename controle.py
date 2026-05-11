
nome = input("Digite seu nome: ")
sobrenome = input("Digite seu sobrenome: ")
print("Olá, " + nome + " " + sobrenome + "! Bem-vindo ao GestãoAtiva!")

esteira = input("Digite qual esteria você atuando: ")
if esteira == "extrato":
    print("Você está atuando na esteira de extrato.")
elif esteira == "Salesforce":
    print("Você está atuando na esteira de Salesforce.")
elif esteira == "critica":
    print("Você está atuando na esteira de crítica.")

metaextrato = 40
metaSalesforce = 30
metacritica = 20

if esteira == "extrato":
    print("Sua meta diária é de " + str(metaextrato) + " atendimentos.")
elif esteira == "Salesforce":
    print("Sua meta diária é de " + str(metaSalesforce) + " atendimentos.")
elif esteira == "critica":
    print("Sua meta diária é de " + str(metacritica) + " atendimentos.")

metaRealizada = int(input("Digite quantos atendimentos você realizou hoje: "))
if esteira == "extrato":
    if metaRealizada >= metaextrato:
        print("Parabéns! Você atingiu sua meta diária de extrato.")
    else:
        print("Você não atingiu sua meta diária de extrato. Continue se esforçando!")
        
elif esteira == "Salesforce":
    if metaRealizada >= metaSalesforce:
        print("Parabéns! Você atingiu sua meta diária de Salesforce.")
    else:
        print("Você não atingiu sua meta diária de Salesforce. Continue se esforçando!")
elif esteira == "critica":
    if metaRealizada >= metacritica:
        print("Parabéns! Você atingiu sua meta diária de crítica.")
    else:
        print("Você não atingiu sua meta diária de crítica. Continue se esforçando!")

metaFaltante = 0
if esteira == "extrato":
    metaFaltante = metaextrato - metaRealizada
elif esteira == "Salesforce":
    metaFaltante = metaSalesforce - metaRealizada
elif esteira == "critica":
    metaFaltante = metacritica - metaRealizada

print("Você ainda precisa realizar " + str(metaFaltante) + " atendimentos para atingir sua meta diária.")
