"""analysis.py - Analyzing the journal entries using pandas and SQL (Duck DB)"""

import pandas as pd
from storage import load_entries

DATA_FILE = "data/sample_entries.jsonl"
LOCAL_TIMEZONE = "America/New_York"