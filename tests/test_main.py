import pytest
from io import StringIO
from unittest.mock import patch
import sys
import os

# Add the project root to the path so we can import main
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from main import main


def test_main_function(capsys):
    """Test the main function with a mock input."""
    # Mock user input
    with patch('builtins.input', return_value='Qwen'):
        # Capture the output of the main function
        main()

    # Capture the printed output
    captured = capsys.readouterr()

    # Check that the output contains expected text
    assert 'Hello, Qwen!' in captured.out