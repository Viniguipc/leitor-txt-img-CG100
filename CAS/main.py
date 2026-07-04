def command (user_in):							#Função para separar o comando da equação
	text_clean = user_in.strip()				#Strip corta o espaço antes e dps, caso tenha
	
	if ":" in text_clean:
		command_bits = text_clean.split(":")	#Corta a string no ponto do argumento, retorna uma lista ["A", "B"]
		flag = command_bits[0].strip().lower()	#Pega a flag, retira espaços antes e depois e deixa em minusculas
		eq = command_bits[1].strip()			#Pega a segunda parte da lista e retira possivel espaço no inicio
		
		return flag, eq
	
	else:
		return "erro", "Falta ':'"
		

# --- ÁREA DE TESTES ---
# O código acima apenas "ensinou" o computador a fazer. Agora vamos usar:

print("Testando o Roteador...")

# Teste 1: Um utilizador certinho
f1, eq1 = command("int: x^2 + 5")
print("Teste 1 -> Flag:", f1, "| Equacao:", eq1)

# Teste 2: Um utilizador que mete espaços a mais e letras maiúsculas
f2, eq2 = command("   DER :   3x - 2  ")
print("Teste 2 -> Flag:", f2, "| Equacao:", eq2)

# Teste 3: Um utilizador que se esqueceu dos dois pontos
f3, eq3 = command("somar 2+2")
print("Teste 3 -> Flag:", f3, "| Mensagem:", eq3)
	
