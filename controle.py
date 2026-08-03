nome = input("Digite seu nome: ")
sobrenome = input("Digite seu sobrenome: ")
print("Olá, " + nome + " " + sobrenome + "! Bem-vindo ao GestãoAtiva!")

# ============================
# VALIDAÇÃO DA ESTEIRA
# ============================
while True:
    esteira = input("Digite qual esteira você está atuando (extrato / Salesforce / critica): ").lower()

    if esteira in ["extrato", "salesforce", "critica"]:
        break
    else:
        print("Entrada inválida! Digite apenas: extrato, Salesforce ou critica.")

# Mensagem da esteira
if esteira == "extrato":
    print("Você está atuando na esteira de extrato.")
elif esteira == "salesforce":
    print("Você está atuando na esteira de Salesforce.")
elif esteira == "critica":
    print("Você está atuando na esteira de crítica.")

# ============================
# METAS
# ============================
metaextrato = 40
metaSalesforce = 30
metacritica = 20

if esteira == "extrato":
    print("Sua meta diária é de " + str(metaextrato) + " atendimentos.")
elif esteira == "salesforce":
    print("Sua meta diária é de " + str(metaSalesforce) + " atendimentos.")
elif esteira == "critica":
    print("Sua meta diária é de " + str(metacritica) + " atendimentos.")

# ============================
# VALIDAÇÃO NUMÉRICA
# ============================
while True:
    try:
        metaRealizada = int(input("Digite quantos atendimentos você realizou hoje: "))
        break
    except ValueError:
        print("Entrada inválida! Digite apenas números.")

# ============================
# VERIFICAÇÃO DA META
# ============================
if esteira == "extrato":
    if metaRealizada >= metaextrato:
        print("Parabéns! Você atingiu sua meta diária de extrato.")
    else:
        print("Você não atingiu sua meta diária de extrato. Continue se esforçando!")

elif esteira == "salesforce":
    if metaRealizada >= metaSalesforce:
        print("Parabéns! Você atingiu sua meta diária de Salesforce.")
    else:
        print("Você não atingiu sua meta diária de Salesforce. Continue se esforçando!")

elif esteira == "critica":
    if metaRealizada >= metacritica:
        print("Parabéns! Você atingiu sua meta diária de crítica.")
    else:
        print("Você não atingiu sua meta diária de crítica. Continue se esforçando!")

# ============================
# META FALTANTE
# ============================
if esteira == "extrato":
    metaFaltante = metaextrato - metaRealizada
elif esteira == "salesforce":
    metaFaltante = metaSalesforce - metaRealizada
elif esteira == "critica":
    metaFaltante = metacritica - metaRealizada

print("Você ainda precisa realizar " + str(metaFaltante) + " atendimentos para atingir sua meta diária.")

# ============================
# SALVAR HISTÓRICO
# ============================
with open("historico.txt", "a") as arquivo:
    arquivo.write(f"Nome: {nome}\n")
    arquivo.write(f"Esteira: {esteira}\n")
    arquivo.write(f"Realizado: {metaRealizada}\n")
    arquivo.write("-" * 20 + "\n")

print("Histórico salvo com sucesso!")
