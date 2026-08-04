#1 - Uma empresa decidiu dar um bônus de 15% sobre faturamento total para a equipe de vendas. Crie um programa para calcular o valor do bônus e o faturamento final da emporesa após suntrair esse bônus.
#faturamento inicial: 50.000
#percentual de bonus; 0.15
#Ao mostrar o resultado, mostre apenas duas casas decimais.


faturainc = float(input("qual sua fatura inicial?"))
bonus = faturainc * 0.15
faturarin= faturainc - bonus
print(f"Com o seu bônus de 15%, a fatura final será {faturarin:.2f}")

