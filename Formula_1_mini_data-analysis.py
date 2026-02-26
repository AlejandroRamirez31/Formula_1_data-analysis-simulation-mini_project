import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


carreras = np.array(["Bahrein", "Arabia", "Australia", "Japón", "China", "Miami"])

verstappen = np.array([25, 18, 25, 15, 25, 18])
hamilton = np.array([18, 25, 15, 25, 18, 25])
leclerc = np.array([15, 12, 18, 18, 15, 12])


df = pd.DataFrame({
    "Carrera": carreras,
    "Verstappen": verstappen,
    "Hamilton": hamilton,
    "Leclerc": leclerc
})

print(df)


plt.figure()
plt.plot(df["Carrera"], df["Verstappen"])
plt.plot(df["Carrera"], df["Hamilton"])
plt.plot(df["Carrera"], df["Leclerc"])

plt.title("Puntos por Carrera - Temporada F1 by Brysta Drift")
plt.xlabel("Carrera")
plt.ylabel("Puntos")
plt.legend(["Verstappen", "Hamilton", "Leclerc"])
plt.grid()

plt.show()
