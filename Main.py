import sys
import Impresora
reglas = {}
def main():
    """
    if len(sys.argv) != 2:
        print("Hace falta uno o mas archivos ")
        return
    """

    nombre_archivo = sys.argv[1]

    
    

    try:
        with open(nombre_archivo, "r") as f:
            
            lineas = f.readlines()
            for linea in lineas:
                parte_izquierda, parte_derecha = linea.split("->")
               
                parte_derecha=parte_derecha.strip()
              
                reglas[parte_izquierda.strip()] = [p.strip() for p in parte_derecha.split(" ")]
                
            
           # for clave, valor in reglas.items():
           #     print(f"{clave}: {valor}")


    except FileNotFoundError:
        print("Archivo no encontrado.")
    except Exception as e:
        print(f"Ocurrio un error: {e}")
        
if __name__ == "__main__":
    main()
    
    for clave, valor in reglas.items():
        raiz=Impresora.Nodo(clave, [Impresora.Nodo(v) for v in valor])
        Impresora.imprimir_arbol(raiz)
