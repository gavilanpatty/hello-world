import numpy as np
from scipy import integrate


def main():
    print("Hello, World!")
    print("\n--- Integral Simple con NumPy ---\n")
    
    # Función a integrar: f(x) = x^2
    def f(x):
        return x**2
    
    # Integrar f(x) = x^2 desde 0 hasta 3
    # La integral teórica es: [x^3/3] de 0 a 3 = 27/3 = 9
    resultado, error = integrate.quad(f, 0, 3)
    
    print(f"Función: f(x) = x²")
    print(f"Integral de 0 a 3: {resultado}")
    print(f"Error estimado: {error}")
    print(f"Valor teórico esperado: 9.0")
    
    # Otra forma usando scipy para integración numérica
    print("\n--- Integración numérica con trapz ---\n")
    
    # Crear puntos x y calcular f(x)
    x = np.linspace(0, 3, 100)
    y = x**2
    
    # Usar la regla del trapecio
    integral_trapz = integrate.trapezoid(y, x)
    print(f"Integral usando trapezoid: {integral_trapz}")


if __name__ == "__main__":
    main()
