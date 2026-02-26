import random
import time

# Jogo de Adivinhação 1-100 com dicas e sistema de pontuação

def limpar_tela():
    print("\n" * 40)


def mostrar_boas_vindas():
    print("=" * 50)
    print("      BEM-VINDO AO DESAFIO DO 1 AO 100!      ")
    print("=" * 50)
    print("Tente adivinhar o número secreto entre 1 e 100")
    print("Você tem várias tentativas... boa sorte!\n")


def escolher_dificuldade():
    while True:
        print("\nEscolha a dificuldade:")
        print("1 - Fácil   (10 tentativas)")
        print("2 - Normal  ( 6 tentativas)")
        print("3 - Difícil ( 4 tentativas)")
        try:
            op = int(input("→ Digite 1, 2 ou 3: "))
            if op == 1:
                return 10
            elif op == 2:
                return 6
            elif op == 3:
                return 4
            else:
                print("Opção inválida. Escolha 1, 2 ou 3.")
        except:
            print("Digite apenas o número 1, 2 ou 3.")


def dar_dica_quente_frio(palpite, secreto):
    distancia = abs(palpite - secreto)
    
    if distancia == 0:
        return ""
    elif distancia <= 5:
        return "PEGANDO FOGO 🔥🔥🔥"
    elif distancia <= 10:
        return "Quente 😅"
    elif distancia <= 20:
        return "Morno 🙂"
    else:
        return "Frio 🥶"


def jogar():
    limpar_tela()
    mostrar_boas_vindas()
    
    max_tentativas = escolher_dificuldade()
    numero_secreto = random.randint(1, 100)
    tentativas = 0
    pontuacao = 100
    historico = []
    
    print(f"→ Você tem {max_tentativas} tentativas • Começa com 100 pontos\n")
    
    while tentativas < max_tentativas:
        tentativas += 1
        print(f"Tentativa {tentativas} de {max_tentativas} | Pontos: {pontuacao}")
        
        # Entrada validada
        while True:
            try:
                palpite = input("→ Seu palpite: ").strip()
                
                if not palpite:
                    print("Você não digitou nada. Tente novamente.")
                    continue
                    
                palpite = int(palpite)
                
                if palpite < 1 or palpite > 100:
                    print("O número deve estar entre 1 e 100!")
                    continue
                    
                break
                
            except ValueError:
                print("Digite apenas números inteiros!")
        
        historico.append(palpite)
        
        if palpite == numero_secreto:
            print("\n" + "═" * 50)
            print(f"  PARABÉNS! Você acertou em {tentativas} tentativa(s)!  ")
            print(f"  O número era {numero_secreto}")
            print(f"  Pontuação final: {pontuacao} pontos")
            print("═" * 50 + "\n")
            return True, pontuacao
        
        else:
            # Perde pontos por erro
            pontuacao = max(0, pontuacao - 15)
            
            if palpite < numero_secreto:
                print("→ Muito baixo!", end=" ")
            else:
                print("→ Muito alto!", end=" ")
            
            dica = dar_dica_quente_frio(palpite, numero_secreto)
            print(dica)
            
            print(f"  (faltam {max_tentativas - tentativas} tentativa(s))\n")
    
    # Derrota
    print("\n" + "═" * 50)
    print("               GAME OVER               ")
    print(f"Você usou todas as {max_tentativas} tentativas.")
    print(f"O número secreto era: {numero_secreto}")
    print(f"Pontuação final: {pontuacao} pontos")
    print("═" * 50 + "\n")
    
    return False, pontuacao


def main():
    print("Jogo de Adivinhação - 1 a 100\n")
    
    while True:
        venceu, pontos = jogar()
        
        print(f"Histórico de palpites: {historico if 'historico' in locals() else '—'}")
        print()
        
        while True:
            novamente = input("Deseja jogar novamente? (s/n): ").strip().lower()
            if novamente in ['s', 'sim', 'y', 'yes']:
                break
            elif novamente in ['n', 'nao', 'não', 'no']:
                print("\nObrigado por jogar! Até a próxima! 👋\n")
                return
            else:
                print("Digite 's' ou 'n' por favor.")


# Programa gerado com auxílio da IA Grok 3 (xAI)
# Feito em fevereiro/2026

if __name__ == "__main__":
    main()
