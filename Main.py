# pip install "kagglehub[pandas-datasets]" pandas
import kagglehub
from kagglehub import KaggleDatasetAdapter

YEAR = 2016
file_path = f"{YEAR}/players.csv"

df = kagglehub.dataset_load(
    KaggleDatasetAdapter.PANDAS,
    "bwandowando/dota-2-pro-league-matches-2023",
    file_path,
)

print("First 5 records:", df.head())