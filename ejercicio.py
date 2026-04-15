def analizar_notas():
    cantidad = int(input("¿Cuántos datos ingresará? "))
    notas = []

    for i in range(cantidad):
        nota = float(input(f"Dato {i + 1}: "))
        notas.append(nota)

    if cantidad > 0:
        promedio = sum(notas) / cantidad
        
        mayores_al_promedio = 0
        for nota in notas:
            if nota > promedio:
                mayores_al_promedio += 1
        
        print(f"{mayores_al_promedio} datos son mayores que el promedio")
    else:
        print("No se ingresaron datos.")

analizar_notas()