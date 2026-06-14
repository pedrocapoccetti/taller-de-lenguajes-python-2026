import os, csv

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

IADIZA_PATH = os.path.join(BASE_DIR, "raw_datasets", "Iadiza", "occurrence.iadiza.txt")

INATURALIST_PATH = os.path.join(BASE_DIR, "raw_datasets", "Inaturalist", "observations.inaturalist.csv")

XENOCANTO_PATH = os.path.join(BASE_DIR, "raw_datasets", "xenocanto", "occurrence.xeno-canto.txt")

LOGS_PATH = os.path.join(BASE_DIR, "logs", "operations.log")

PROCESSED_DATASETS_PATH = os.path.join(BASE_DIR, "processed_datasets")
