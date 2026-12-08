import matplotlib.pyplot as plt
from load_csv import load


def main():
    """Affiche l'évolution de l'espérance de vie en France."""
    country = "France"
    try:
        df = load("life_expectancy_years.csv")
        if df is None:
            return

        row = df[df["country"] == country]
        if row.empty:
            raise AssertionError(f"country not found: {country}")

        years = df.columns[1:].astype(int)
        values = row.iloc[0, 1:]
        plt.plot(years, values)
        plt.title(f"{country} Life expectancy Projections")
        plt.xlabel("Year")
        plt.ylabel("Life expectancy")
        plt.show()
    except AssertionError as e:
        print(f"AssertionError: {e}")
    except KeyboardInterrupt:
        print("\nInterrupted by user")
    except Exception as e:
        print(f"Error: {type(e).__name__}: {e}")
    

if __name__ == '__main__':
    print(main.__doc__)
    main()
