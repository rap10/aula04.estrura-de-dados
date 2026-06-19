Python 3.14.6 (tags/v3.14.6:c63aec6, Jun 10 2026, 10:26:10) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #NOME:Lara Lorrany Guedes Dias 
... #Data: 11/06/2026
... #Professor: Rodrigo vilela
... #Python
... 
... #Estrutura de dados
... 
... lista_total = ["GABRIEL CARNEIRO BARROS","LUIZ AUGUSTO XAVIER DE OLIVEIRA",
... "SEVERINO ITAMAR DA SILVA","AMANDA CARDOSO RIBEIRO"
... ,"GABRIEL ALVES SABIA","JULIANA BARBOSA FERREIRA","ALEXANDRO HEITOR DOS SANTOS FERREIRA",
... "PEDRO CALDAS DE FARIAS","GABRIELLA CUNHA MACIEL","JULIO CESAR SOUZA RODRIGUES DOS SANTOS",
... "MIGUEL GUILHERME ALVES RODRIGUES","LARA LORRANY GUEDES DIAS","ALONSO DOS SANTOS SILVA",
... "PAULO VICTOR HAHN SIQUEIRA","JESSICA CRISTINA GOMES PIMENTA DE OLIVEIRA","DANIELLE MONTEIRO BRITO",
... "CARLOS HENRIQUE FELIX DA SILVA","GABRIEL ANDRÉ DA SILVEIRA SILVA","MIGUEL VÍTOR MENDES DA SILVA",
... "GUILHERME FEITOSA RODRIGUES DA SILVA","MARIA LUIZA OLIVEIRA DE SÁ","FRANCIELE MARIA FERREIRA","ÁLEF CALEB AZEVEDO BRITO",
... "JOÃO FELLYPE ROCHA SANTANA","PEDRO HENRIQUE ALVES BARBOSA RIBEIRO LEANDRO",
... "GILVANIR DOS SANTOS E SOUSA","GABRIEL EVANGELISTA SILVA"]
... 
... #Mostrar quantas pessoas se matriculou no curso
... print(f"Quantidade incial de pessoas: {len(lista_total)}")
... 
... #Remover da lista quem não continuo no curso
lista_total.remove("SEVERINO ITAMAR DA SILVA")
lista_total.remove("AMANDA CARDOSO RIBEIRO")
lista_total.remove("PEDRO CALDAS DE FARIAS")
lista_total.remove("PAULO VICTOR HAHN SIQUEIRA")
lista_total.remove("JESSICA CRISTINA GOMES PIMENTA DE OLIVEIRA")
lista_total.remove("DANIELLE MONTEIRO BRITO")
lista_total.remove("CARLOS HENRIQUE FELIX DA SILVA")
lista_total.remove("MIGUEL VÍTOR MENDES DA SILVA")
lista_total.remove("MARIA LUIZA OLIVEIRA DE SÁ")
lista_total.remove("ÁLEF CALEB AZEVEDO BRITO")
lista_total.remove("GABRIEL EVANGELISTA SILVA")
lista_total.remove("GABRIEL ALVES SABIA")

#Converte todos os nome da lista no formato correto
lista_total = [nome.title() for nome in lista_total]

#Colocar em ordem alfabetica
lista_total.sort()

#Mostrar quantos restaram
print(f"Restaram {len(lista_total)} no curso.")

#Mostrar lista de quem restou 
