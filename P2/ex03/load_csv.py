import pandas as pd


def load(path: str) -> pd.DataFrame | None:
    """Charge un fichier CSV, affiche ses dimensions et le renvoie."""
    try:
        if not isinstance(path, str):
            raise AssertionError("path must be a string")
        if not path.lower().endswith(".csv"):
            raise AssertionError("only csv formats are supported")
        df = pd.read_csv(path)
    except AssertionError as e:
        print(f"Error: {e}")
        return None

    except FileNotFoundError:
        print(f"Error: file not found: {path}")
        return None
    except PermissionError:
        print(f"Error: Permission denied: {path}")
        return None
    except pd.errors.EmptyDataError:
        print(f"Error: file is empty: {path}")
        return None
    except pd.errors.ParserError:
        print(f"Error: invalid CSV format: {path}")
        return None
    except UnicodeDecodeError:
        print(f"Error: not a text file: {path}")
        return None
    except OSError as e:
        print(f"Error: cannot read {path}: {e}")
        return None

    print(f"Loading dataset of dimensions {df.shape}")
    return df


def main():
    print(load.__doc__)
    print(load("life_expectancy_years.csv"))


if __name__ == '__main__':
    main()
