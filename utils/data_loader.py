import pandas as pd


class DataLoader:
    """Handles loading of CSV files."""

    @staticmethod
    def load_csv(file):
        """Load a CSV file into a pandas DataFrame."""
        try:
            return pd.read_csv(file)
        except Exception as e:
            raise ValueError(f"Error loading CSV: {e}")
