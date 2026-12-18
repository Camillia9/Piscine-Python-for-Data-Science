import matplotlib.pyplot as plt
import pandas as pd
from load_csv import load


def main():
    """Affiche l'espérance de vie en fonction du PIB pour une année."""
    year = "1900"

    try:
        income = load(
            "income_per_person_gdppercapita_ppp_inflation_adjusted.csv")
        life = load("life_expectancy_years.csv")
        if income is None or life is None:
            return
        if year not in income.columns:
            raise AssertionError(f"year {year} not found in income file")
        if year not in life.columns:
            raise AssertionError(f"year {year} not found in life file")

        data = pd.merge(income[["country", year]],
                        life[["country", year]],
                        on="country",
                        suffixes=("_income", "_life"))
        plt.title(year)
        plt.xlabel("Gross domestic product")
        plt.ylabel("Life expectancy")
        plt.scatter(data[f"{year}_income"], data[f"{year}_life"])
        plt.xscale("log")
        plt.xticks([300, 1000, 10000], ["300", "1k", "10k"])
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
