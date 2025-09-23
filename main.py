import sys
from dibujar import Nodo, dibujar_arbol

def cargar_gramatica(nombre_archivo):
    reglas = {}
    with open(nombre_archivo, "r") as f:
        for linea in f:
            if "->" in linea:
                izquierda, derecha = linea.split("->")
                izquierda = izquierda.strip()
                producciones = [p.strip().split() for p in derecha.split("|")]
                reglas[izquierda] = producciones
    return reglas

def cargar_cadena(nombre_archivo):
    with open(nombre_archivo, "r") as f:
        return f.read().strip().split()

def construir_arbol(reglas):
    """Construye un árbol simple a partir de las reglas de la gramática (no analiza)."""
    arboles = []
    for no_terminal, producciones in reglas.items():
        hijos = []
        for produccion in producciones[0]:  # tomo solo la primera alternativa
            hijos.append(Nodo(produccion))
        arboles.append(Nodo(no_terminal, hijos))
    return arboles

def main():
    if len(sys.argv) != 3:
        print("Uso: python main.py <gramatica.txt> <cadena.txt>")
        return

    archivo_gramatica = sys.argv[1]
    archivo_cadena = sys.argv[2]

    reglas = cargar_gramatica(archivo_gramatica)
    cadena = cargar_cadena(archivo_cadena)

    print("📖 Gramática cargada:")
    for nt, prods in reglas.items():
        print(f"{nt} -> {' | '.join([' '.join(p) for p in prods])}")

    print("\n💬 Cadena de prueba:")
    print(" ".join(cadena))

    print("\n🌳 Árboles de reglas:")
    arboles = construir_arbol(reglas)
    for arbol in arboles:
        dibujar_arbol(arbol)
        print()

if __name__ == "__main__":
    main()
