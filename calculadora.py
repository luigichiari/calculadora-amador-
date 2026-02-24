#criar variaveis
numero_1 = float(input("digite o primeiro numero"))
numero_2 = float(input("digite o segundo numero"))
operador = input("escolha a operação(+, -, *, /)")
resultado = 0 

if operador == "+":
    resultado = numero_1 + numero_2
elif operador == "-":
    resultado = numero_1 - numero_2
elif operador == "*":
    resultado = numero_1 * numero_2
elif operador == "/":
    if numero_2 != 0:
     resultado = numero_1 / numero_2
    else:
      print("digite um numero diferente")
      exit ()
else:
  print ("operador invalido!")
  exit ()
print ( "o seu resultado é :", resultado)
    