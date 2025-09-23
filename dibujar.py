class Nodo:
    def __init__(self, valor, hijos=None):
        self.valor = valor
        self.hijos = hijos if hijos is not None else []

def dibujar_arbol(nodo, prefijo=""):
    """Imprime un árbol de forma textual con ramas simples."""
    print(prefijo + str(nodo.valor))
    if nodo.hijos:
        for i, hijo in enumerate(nodo.hijos):
            if i == len(nodo.hijos) - 1:
                dibujar_arbol(hijo, prefijo + "   └─ ")
            else:
                dibujar_arbol(hijo, prefijo + "   ├─ ")
