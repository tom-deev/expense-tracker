import os
from utilsf.constants import DEFAULT_BUDGET_LIMIT, DATA_FILE

# Base directory of the project
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Full path to the JSON data file
DATA_FILE_PATH = os.path.join(BASE_DIR, DATA_FILE)

# Monthly budget limit — change this to suit your needs
BUDGET_LIMIT = float(os.getenv("BUDGET_LIMIT", DEFAULT_BUDGET_LIMIT))

# How many expenses to show per page in the view
PAGE_SIZE = 10