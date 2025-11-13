import time

letters_modern = {
    "rage" : "Quando uma pessoa deu um ataque de raiva",
    "raidar" : "Quando alguém vai atacar algo",
    "flw" : "significa tchau ",
    "regresso" : "palavra que indica perda na vida",
    
    }
while True:
    word = input("Digite uma palavra moderna que você não entende(Escreva com letras minusculas)")
    
    if word in letters_modern.keys():
        print(word + ": " + letters_modern[word])
        time.sleep(3)
    else:
        print("Esta palavra não está no dicionário, tente novamente em 3s")
        time.sleep(3)
