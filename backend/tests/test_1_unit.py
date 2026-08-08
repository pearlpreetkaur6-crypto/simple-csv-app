import sys
import os

# Allow finding main.py from parent directory
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from main import parse_csv

def test_csv_parser_unit():
    """1. UNIT TEST: Tests the parsing logic directly in isolation."""
    raw_csv = b"id,name\n10,Charlie"
    result = parse_csv(raw_csv)
    assert len(result) == 1
    assert result[0]["name"] == "Charlie"