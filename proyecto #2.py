#Inicio de Programa


#Título del Programa
print("COMPAÑIA DE TELECOMUNICACIONES OMEGA")
print("============================================================================")
print("Calculo de Cobertura de Sistemas de RAdio por Grua")
print("")
print("")
#Definición de Valores
Altura = 0
Distancia = 0
Cobertura = 0


#Captura de Valores
Altura=float(input("Introduzca la Altura de la Grúa: "))
print("")
Distancia=float(input("Introduzca la Distancia del Terreno: "))
print("")
#Cálculos y Procesos

tu=pow(Altura,2)
tu2=pow(Distancia,2)
suma= tu+tu2
raiz= pow(suma,1/2)

#Retorno de Resultados
print("COBERTURA DE SISTEMA DE RADIO")
print("............................................................")
print("La distancia a Cubrir por el Sistema de Radio es de ",raiz)
print("............................................................")
print("Este programa ha finalizado")



#Fin del Programa     