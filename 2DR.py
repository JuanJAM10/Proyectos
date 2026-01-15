import numpy as np


def rotar_vector(v, theta):
    # Matriz de rotación
    R = np.array([[np.cos(theta), -np.sin(theta)],
                  [np.sin(theta), np.cos(theta)]])

    return R @ v

v = np.array([1, 0])  # eje x
theta = np.radians(90)  # rotar 90 grados

v_rotado = rotar_vector(v, theta)

print("Vector original:", v)
print("Vector rotado:", v_rotado)
