



print("=== Favela's Game ===")

xp = int(input("Informe seu XP: "))

if xp < 100: 
    print("===Nivel Iniciante===")
elif xp <= 500:
    print("==Intermediario===")
elif xp > 500:
    print("===Veterano===")
else:
    ("NUNCA CHEGAREMOS AQUI NÉ???")

print ("VIXXXIII MOIO, OS CARA TA INVADINDO A QUEBRA, AGORA É HORA DE AGIR OU SAIR FORA ANTES DA CASA CAIR!!!")

print("=== OPÇÕES ===")

print("A - BATER DE FRENTE")

print("D - FICAR DE TOCAIA")

print("F - SAIR FORA, F NO CHAT FML")

act = input("Digite uma ação... ")

match act:
    case "a"| "A":
        print ("Pega as Armas e vamo q vamo")
    case "d" | "D":
        print("Contensão Geral Ai")
    case "f" | "F":
        print("Vamo sair fora, perdemos a batalha e não a guerra")
    case _:
        print("Opção Invalida, ta vacilando")




