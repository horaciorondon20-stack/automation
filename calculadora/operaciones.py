def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        raise ValueError ("no se puede dividir por cero.")
    return a / b

# #Menu Interactivo 

# def calculadora ():
#     print("\n ---calculadora python")
#     a = float (input("primer numero:"))
#     b = float (input("segudo numero:"))
#     print ("1) suma 2)resta 3)multiplicacion 4)dividir")
#     opcion = input("elije (1-4): ")
#     try: 
#         if opcion == '1' : resultado = sumar (a, b)
#         elif opcion == '2' : resultado = restar (a, b)
#         elif opcion == '3': resultado = multiplicar(a, b)
#         elif opcion == '4': resultado = dividir (a, b)
#         else:
#             print ("opcion invalida.")
#             return
#         print (f"resultado: {resultado}" )
#     except ValueError as e:
#         print (f"error: {e}")
    
# if __name__ == '__main__':
#     calculadora()