from load_image import ft_load
import numpy as np
import matplotlib.pyplot as plt


def ft_transpose(matrix) -> np.ndarray:
    n = []
    for j in range(len(matrix[0])):  # len(matrix[0]) compte le nb de colonnes
        line = []
        for i in range(len(matrix)):  # len(matrix) compte le nb de ligne
            line.append(matrix[i][j])  # ajoute la valeur de la case (i, j)
        n.append(line)  # Lorsque on a parcouru toute la ligne, l'ajouter a n
    return np.array(n)


def main():
    # Charge animal.jpeg, découpe un carré, le transpose et l'affiche
    try:
        arr = ft_load("animal.jpeg")
        if arr is None:
            return

        if arr.shape[0] < 500 or arr.shape[1] < 800:
            raise AssertionError(
                f"image too small for the zoom area: {arr.shape}")

        square = arr[100:500, 400:800, 0:1]
        print(f"The shape of image is: {square.shape}")
        print(square)

        transposed = ft_transpose(square)[:, :, 0]
        print(f"New shape after Transpose: {transposed.shape}")
        print(transposed)

        plt.imshow(transposed, cmap="gray")
        plt.show()
    except AssertionError as e:
        print(f"AssertionError: {e}")
    except KeyboardInterrupt:
        print("\nInterrupted by user")
    except Exception as e:
        print(f"Error: {type(e).__name__}: {e}")


if __name__ == '__main__':
    main()
