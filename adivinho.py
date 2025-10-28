def jogo_adivinhacao():
  numero_secreto = 7  # número escolhido
  print("Tente adivinhar o número secreto! Você tem 5 tentativas.")

  for tentativa in range(1, 6):
  palpite = int(input("Tentativa " + str(tentativa) + ": "))

  if palpite == numero_secreto:
  print("Parabéns! Você acertou o número secreto!")
  break
  elif palpite > numero_secreto:
  print("O número secreto é menor que", palpite)
  else:
  print("O número secreto é maior que", palpite)
  if tentativa == 5:
 print("Você perdeu! O número secreto era:", numero_secreto)

jogo_adivinhacao()
