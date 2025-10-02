# Peça ao usuário para digitar 3 notas e armazene em uma lista. Depois, calcule a média dessas notas.
nota1= float(input("Digite a primeira nota:"))
nota2= float(input("Digite a segunda nota:"))
nota3= float(input("Digite a terceira nota:"))
lista= [nota1, nota2, nota3]
média= (nota1+nota2+nota3) /3
print("Exibir resultado:" , média,)