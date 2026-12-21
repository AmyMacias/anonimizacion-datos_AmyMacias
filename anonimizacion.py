"""Demo de anonimización: seudonimización, generalización y k-anonimato."""
import hashlib
import numpy as np
import pandas as pd

SAL = "clave_secreta_demo"      # En producción se guarda fuera del código
CUASI_IDENTIFICADORES = ["rango_edad", "zona", "genero"]
K_OBJETIVO = 3

def generar_datos(n: int = 60, semilla: int = 42) -> pd.DataFrame:
    """Crea un conjunto sintético de pacientes (no son personas reales)."""
    rng = np.random.default_rng(semilla)
    return pd.DataFrame({
        "nombre": [f"Persona {i}" for i in range(n)],
        "cedula": rng.integers(900000000, 999999999, n).astype(str),
        "edad": rng.integers(18, 70, n),
        "codigo_postal": rng.choice(["090101", "090102", "090150", "090201", "060150"], n),
        "genero": rng.choice(["F", "M"], n),
        "diagnostico": rng.choice(["Diabetes", "Hipertensión", "Asma", "Ninguno"], n),
    })

def seudonimizar(valor: str) -> str:
    """Reemplaza un identificador por un hash SHA-256 con sal."""
    return hashlib.sha256((SAL + valor).encode()).hexdigest()[:12]

def anonimizar(df: pd.DataFrame) -> pd.DataFrame:
    """Elimina identificadores directos y generaliza los cuasi-identificadores."""
    out = df.copy()
    out["id_seudonimo"] = out["cedula"].map(seudonimizar)   # seudonimización
    out = out.drop(columns=["nombre", "cedula"])            # supresión
    out["rango_edad"] = pd.cut(out["edad"], [17, 30, 45, 70],
                               labels=["18-30", "31-45", "46-70"])  # generalización
    out["zona"] = out["codigo_postal"].str[:4]              # truncar código postal
    return out.drop(columns=["edad", "codigo_postal"])

def calcular_k(df: pd.DataFrame, columnas: list) -> int:
    """k = tamaño del grupo más pequeño que comparte los mismos cuasi-identificadores."""
    return int(df.groupby(columnas, observed=True).size().min())

def suprimir_grupos_pequenos(df, columnas, k):
    """Elimina los grupos con menos de k registros."""
    tam = df.groupby(columnas, observed=True)["id_seudonimo"].transform("size")
    return df[tam >= k]

if __name__ == "__main__":
    original = generar_datos()
    original["rango_edad"] = original["edad"]
    original["zona"] = original["codigo_postal"]
    print("k ANTES (edad exacta + código postal + género):",
          calcular_k(original, CUASI_IDENTIFICADORES))
    anon = anonimizar(original.drop(columns=["rango_edad", "zona"]))
    print("k DESPUÉS de generalizar:", calcular_k(anon, CUASI_IDENTIFICADORES))
    final = suprimir_grupos_pequenos(anon, CUASI_IDENTIFICADORES, K_OBJETIVO)
    print(f"Registros: {len(anon)} -> {len(final)} | k final = "
          f"{calcular_k(final, CUASI_IDENTIFICADORES)}")
    print("\nDatos originales (primeras filas):")
    print(original.drop(columns=["rango_edad", "zona"]).head(4).to_string(index=False))
    print("\nDatos anonimizados (primeras filas):")
    print(final.head(4).to_string(index=False))
