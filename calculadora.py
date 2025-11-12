# calculadora.py - VERSIÓN MEJORADA
# Script básico para operaciones matemáticas

def mostrar_menu():
    print("\n=== CALCULADORA BÁSICA ===")
    print("Operaciones disponibles: +, -, *, /")

def calcular():
    try:
        numero_1 = float(input("Primer número: "))
        numero_2 = float(input("Segundo número: "))
        operacion = input("Operación (+, -, *, /): ")
        
        if operacion == '+':
            resultado = numero_1 + numero_2
        elif operacion == '-':
            resultado = numero_1 - numero_2
        elif operacion == '*':
            resultado = numero_1 * numero_2
        elif operacion == '/':
            if numero_2 != 0:
                resultado = numero_1 / numero_2
            else:
                print("Error: no se puede dividir por cero.")
                return
        else:
            print("Operación no válida.")
            return
            
        print(f"Resultado: {resultado}")
        
    except ValueError:
        print("Error: Ingresa números válidos")

# Ejecutar calculadora
if __name__ == "__main__":
    mostrar_menu()
    calcular()