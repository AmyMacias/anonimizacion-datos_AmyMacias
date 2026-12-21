# Anonimización de datos: demo con k-anonimato

Proyecto de la Actividad Autónoma 5 (Cultura Digital y Sociedad, UNACH).
Autora: Amy Fiorella Macias Ponce.

Script en Python que aplica técnicas de anonimización sobre datos **sintéticos**
de pacientes (no son personas reales) y verifica el k-anonimato.

## Técnicas aplicadas
1. **Supresión** de identificadores directos (nombre y cédula).
2. **Seudonimización** con hash SHA-256 y sal.
3. **Generalización** de cuasi-identificadores (edad en rangos, código postal truncado).
4. **k-anonimato** (k = 3): se calcula k y se eliminan los grupos con menos de k registros.

## Requisitos
- Python 3.10 o superior
- pandas, numpy

## Instalación
    pip install -r requirements.txt

## Uso
    python anonimizacion.py

## Resultado esperado
    k ANTES (edad exacta + código postal + género): 1
    k DESPUÉS de generalizar: 1
    Registros: 60 -> 49 | k final = 3

## Limitaciones
- La seudonimización no es anonimización: con la sal se puede revincular.
- k-anonimato no evita ataques de homogeneidad; se complementa con
  privacidad diferencial (Dwork, 2006).
- La sal está en el código solo por ser una demo; en producción debe guardarse fuera.

## Referencias
- Sweeney, L. (2002). k-Anonymity: A model for protecting privacy.
- Dwork, C. (2006). Differential privacy.
