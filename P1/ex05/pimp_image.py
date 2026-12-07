from load_image import ft_load
import numpy as np
import matplotlib.pyplot as plt


def ft_invert(array) -> np.ndarray:
    inverted = 255 - array
    plt.imshow(inverted)
    plt.show()
    return inverted


def ft_red(array) -> np.ndarray:
    copie = array.copy()
    copie[:, :, 1] = 0
    copie[:, :, 2] = 0
    plt.imshow(copie)
    plt.show()
    return copie


def ft_green(array) -> np.ndarray:
    copie = array.copy()
    copie[:, :, 0] = 0
    copie[:, :, 2] = 0
    plt.imshow(copie)
    plt.show()
    return copie


def ft_blue(array) -> np.ndarray:
    copie = array.copy()
    copie[:, :, 0] = 0  # pixel rouge = 0
    copie[:, :, 1] = 0  # pixel vert = 0
    # il reste que la nuance de bleu
    plt.imshow(copie)
    plt.show()
    return copie


def ft_grey(array) -> np.ndarray:
    gris = np.sum(array, axis=2) / 3
    copie = array.copy()
    copie[:, :, 0] = gris
    copie[:, :, 1] = gris
    copie[:, :, 2] = gris
    plt.imshow(copie)
    plt.show()
    return copie


def main():
    try:
        arr = ft_load("landscape.jpg")
        if arr is None:
            return
        plt.imshow(arr)
        plt.show()
        ft_invert(arr)
        ft_red(arr)
        ft_green(arr)
        ft_blue(arr)
        ft_grey(arr)

    except KeyboardInterrupt:
        print("\nInterrupted by user")
    except Exception as e:
        print(f"Error: {type(e).__name__}:{e}")


if __name__ == '__main__':
    main()
