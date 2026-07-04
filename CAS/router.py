def command (user_in):							#Função para separar o comando da equação
	text_clean = user_in.strip()				#Strip corta o espaço antes e dps, caso tenha
	
	if ":" not in text_clean:
		return "ERRO, falta ':'"
		
	command_bits = text_clean.split(":")	#Corta a string no ponto do argumento, retorna uma lista ["A", "B"]
	flag = command_bits[0].strip().lower()	#Pega a flag, retira espaços antes e depois e deixa em minusculas
	eq = command_bits[1].strip()			#Pega a segunda parte da lista e retira possivel espaço no inicio
	
	if flag == "int":
		out = "1 + C"
		
	elif flag == "der":
		out = "2"
		
	else:
		out = "ERRO: Flag " + flag + " não conhecida"

	return out;

print("Testando o Encaminhamento...")

print( command("int: 3x^2") )
print( command("der: 2x") )
print( command("som: 5+5") )
print( command("batata: x+2") ) # Testando um erro
