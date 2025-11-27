import time
import random

print("adivinhao")
print("Pense em um número entre 1 e 100...\n")
time.sleep(2)

baixo = 1
alto = 100
tentativas = 0

while True:
    tentativas += 1
    chute = (baixo + alto) // 2
    print(f"🤖 Estou pensando... Talvez seja {chute}?")
    time.sleep(1)

    resposta = input("Digite (M)aior, (N)enor ou (A)certou: ").lower()

    if resposta == "a":
        print(f"\n🎉 Acertei! Levou {tentativas} tentativas!")
        break
    elif resposta == "m":
        baixo = chute + 1
    elif resposta == "n":
        alto = chute - 1
    else:
        print("Comando inválido, use apenas M / N / A")

print("\nObrigado por jogar! Até a próxima!")
