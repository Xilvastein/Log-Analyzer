import os
import pandas as pd

arquivo = os.path.join(
    os.path.dirname(__file__),
    "logs.csv"
)

logs = pd.read_csv(arquivo)

print("=" * 30)
print("ANÁLISE DE LOGS")
print("=" * 30)

print(f"\nTotal de eventos: {len(logs)}")

print(f"\nIPs únicos: {logs['ip'].nunique()}")

print("\nEventos encontrados:")
print(logs["evento"].value_counts())

print("\nUsuários:")
print(logs["usuario"].value_counts())