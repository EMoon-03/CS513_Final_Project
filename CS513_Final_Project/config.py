# Course      : CS 513 - Data Mining & Machine Learning
# First Name  : Sneh
# Last Name   : Nada
# Id          : 20047008
# Purpose     : One place for every setting the team shares: paths, the random
#               seed, dataset IDs and the column names of the raw files.
#

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# CS513_DATA_DIR / CS513_RESULTS_DIR let the tests point at fake data.
DATA_DIR = Path(os.environ.get("CS513_DATA_DIR", ROOT / "data"))
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
RESULTS_DIR = Path(os.environ.get("CS513_RESULTS_DIR", ROOT / "results"))

TABLE_PATH = PROCESSED_DIR / "facade_table.csv"
COMPARISON_PATH = RESULTS_DIR / "comparison_table.csv"

# ---------------------------------------------------------------------------
# Shared modeling rules. Do not change these without telling the group.
# ---------------------------------------------------------------------------
SEED = 513
TEST_SIZE = 0.20        # share of BUILDINGS (not rows) held out for the test set
CV_FOLDS = 5
CV_JOBS = int(os.environ.get("CS513_CV_JOBS", "2"))  # bound memory on laptops
PUBLISHED_ROC_AUC = 0.766   # filings-only model we compare against (see README)

# ---------------------------------------------------------------------------
# NYC Open Data (Socrata) datasets.
# "select" = columns to download. None = every column.
# "optional" = extra columns we try first and drop if the server rejects them.
# ---------------------------------------------------------------------------
SOCRATA_BASE = "https://data.cityofnewyork.us/resource"
PAGE_SIZE = 50_000

DATASETS = {
    # DOB NOW: Safety - Facades Compliance Filings (about 88K rows, 40 columns)
    "facades": {"id": "xubg-57si", "select": None, "optional": []},
    # PLUTO, one row per tax lot. Selected names verified against API metadata.
    "pluto": {
        "id": "64uk-42ks",
        "select": ["bbl", "borough", "block", "lot", "bldgclass", "numfloors",
                   "yearbuilt", "yearalter1", "yearalter2", "bldgarea",
                   "unitstotal", "landmark", "histdist", "latitude", "longitude"],
        "optional": [],
    },
    # DOB ECB Violations (about 1.75M rows). These five columns are confirmed.
    "ecb": {
        "id": "6bgk-3dad",
        "select": ["bin", "issue_date", "severity", "violation_type",
                   "ecb_violation_status"],
        "optional": [],
    },
}

# ---------------------------------------------------------------------------
# Column names in the facade filings file.
#
# Verified against the official API schema on 2026-11-29. Metadata is saved in
# results/metadata. Rerun src.data_check after future downloads to catch drift.
# Keep facade source-column mappings here rather than in individual notebooks.
# ---------------------------------------------------------------------------
FACADE_COLS = {
    "bin": "bin",                          # confirmed
    "cycle": "cycle",                      # confirmed
    "filing_type": "filing_type",          # confirmed
    "current_status": "current_status",    # confirmed (never used as a feature)
    "label_status": "filing_status",       # verified: this filing's result
    "prior_status": "prior_status",        # verified: optional, derived if absent
    "borough": "borough",                  # verified against API metadata
    "block": "block",                      # verified against API metadata
    "lot": "lot",                          # verified against API metadata
    "filing_date": "filing_date",          # verified against API metadata
    "wall_type": "exterior_wall_type_s_",  # verified against NYC API metadata
    "wall_material": "exterior_wall_material_s_",  # verified against NYC API metadata
}
# Columns the pipeline cannot run without.
FACADE_REQUIRED = ["bin", "cycle", "filing_type", "label_status",
                   "borough", "block", "lot", "filing_date"]

# A filing counts as "initial" if its filing type contains one of these words.
INITIAL_FILING_WORDS = ["initial"]

# How many of the most common wall types / materials become 0-1 flag columns.
TOP_N_FLAGS = 8

BOROUGH_CODES = {
    "MANHATTAN": "1", "MN": "1", "1": "1",
    "BRONX": "2", "BX": "2", "2": "2",
    "BROOKLYN": "3", "BK": "3", "3": "3",
    "QUEENS": "4", "QN": "4", "4": "4",
    "STATEN ISLAND": "5", "SI": "5", "5": "5",
}
