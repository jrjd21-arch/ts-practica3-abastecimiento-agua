# Práctica 3 – Teoría de Sistemas (CGIS)

Modelo de dinámica de sistemas del recorrido del agua: embalse de **El Atazar** → ETAP de **Colmenar Viejo** → depósito del **Pinar** → población.

- `practica3.mdl`: modelo de Vensim PLE 11 (2 niveles: ATAZAR y PINAR; flujos ETAP y ABASTECIMIENTO). Simula 48 h con paso de 0,25 h.
- `Memoria_Practica3.pdf`: memoria de la práctica.
- `simulacion_python.py`: implementación independiente (Euler) usada para contrastar los resultados de Vensim.
- `figuras/`: figuras de la memoria.

## Cómo reproducir
1. Abrir `practica3.mdl` en Vensim PLE y pulsar *Simular*.
2. Escenarios: S1 `Incremento de demanda = 15`; S2 `Incremento de demanda = 15` y `Caudal ETAP = 4,6`; S3 `Caudal ETAP = 3`; S4 `Llenado inicial Pinar = 100`.
3. Python: `pip install numpy` y `python simulacion_python.py`.
