# CALCULADORA TALLER - Felipe Fonseca TI
print("=== CALCULADORA MECÁNICO PRO ===")
print("Torques, kilometrajes, costos reparaciones")

while True:  # Bucle infinito hasta "salir"
    print("\n--- MENÚ ---")
    print("1. Sumar")
    print("2. Restar") 
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Torque bujías (22Nm x4)")
    print("6. Salir")
    
    opcion = input("Elige (1-6): ")
    
    if opcion == "6":
        print("¡Chao taller! 💪")
        break
    
    elif opcion in ["1", "2", "3", "4"]:
        num1 = float(input("Número 1: "))
        num2 = float(input("Número 2: "))
        
        if opcion == "1":
            resultado = num1 + num2
            print(f"✅ {num1} + {num2} = {resultado}")
            
        elif opcion == "2":
            resultado = num1 - num2
            print(f"✅ {num1} - {num2} = {resultado}")
            
        elif opcion == "3":
            resultado = num1 * num2
            print(f"✅ {num1} x {num2} = {resultado}")
            
        elif opcion == "4":
            if num2 != 0:
                resultado = num1 / num2
                print(f"✅ {num1} ÷ {num2} = {resultado}")
            else:
                print("❌ No dividas por cero, compadre!")
    
    elif opcion == "5":
        # TORQUE BUJÍAS REAL
        bujias = 4
        torque = 22  # Nm
        total = bujias * torque
        print(f"🔧 Bujías x4: {total}Nm total (22Nm c/u)")
    
    else:
        print("❌ Opción inválida, elige 1-6")
    
    input("\nPresiona Enter para continuar...")

print("Calculadora cerrada.")
