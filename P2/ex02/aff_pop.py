import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MultipleLocator
from load_csv import load


CONVERT = {
    "k": 1_000,
    "M": 1_000_000,
    "B": 1_000_000_000
}


def convert(value):
    if isinstance(value, (int, float)):
        return float(value)
    if value[-1] in CONVERT:
        return float(value[:-1]) * CONVERT[value[-1]]
    return float(value)


def main():
    country1 = "France"
    country2 = "Belgium"

    try:
        df = load("population_total.csv")
        if df is None:
            return

        row1 = df[df["country"] == country1]
        row2 = df[df["country"] == country2]
        if row1.empty or row2.empty:
            raise AssertionError(f"country not found: {country1}")
        if row2.empty:
            raise AssertionError(f"country not found: {country2}")

        # On decoupe la tranche d'annees [lignes, colonnes]
        values1 = [convert(v) for v in row1.loc[:, "1800":"2050"].iloc[0]]
        values2 = [convert(v) for v in row2.loc[:, "1800":"2050"].iloc[0]]
        years = df.loc[:, "1800":"2050"].columns.astype(int)
        plt.plot(years, values1, label=country1)
        plt.plot(years, values2, label=country2)
        plt.legend()
        plt.title("Population Projections")
        plt.xlabel("Year")
        plt.ylabel("Population")
        # Place la graduations toute les 40 annees
        plt.gca().xaxis.set_major_locator(MultipleLocator(40))
        # Place la graduations tout les 20M
        plt.gca().yaxis.set_major_locator(MultipleLocator(20_000_000))
        # Pour mettre la graduations en nombre '20M' au lieu de 2e7
        plt.gca().yaxis.set_major_formatter(
            FuncFormatter(lambda x, pos: f"{x / 1_000_000:.0f}M")
        )
        plt.show()

    except AssertionError as e:
        print(f"AssertionError: {e}")
    except KeyboardInterrupt:
        print("\nInterrupted by user")
    except Exception as e:
        print(f"Error: {type(e).__name__}: {e}")


if __name__ == '__main__':
    main()
