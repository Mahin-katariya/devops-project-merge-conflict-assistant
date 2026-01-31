# import sys
# import os
# sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../src/main/python')))

# from conflict_resolver import parse_conflict

# def test_conflict_detection(capsys):
#     # Path to the dummy file
#     test_file = "tests/test-data/dummy_conflict.txt"
    
#     # Run the parser
#     count = parse_conflict(test_file)
    
#     # Assert that we found exactly 1 conflict
#     assert count == 1
import sys
import os
import pytest

# Add the source directory to the system path so Python can find the main app
# This steps up 3 levels (../../) from tests/unit/ to the root, then into src/main/python
# CORRECTED VERSION (Only 2 sets of '..')
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../src/main/python')))

from conflict_resolver import parse_conflict

class TestConflictResolver:
    
    def test_detects_single_conflict(self):
        """
        Test Case 1: Standard detection.
        Ensures the parser correctly counts 1 conflict in the dummy file.
        """
        # Define path relative to where pytest is run (usually root)
        test_file = "tests/test-data/dummy_conflict.txt"
        
        # Run the function
        count = parse_conflict(test_file)
        
        # Verify result
        assert count == 1, f"Expected 1 conflict, but found {count}"

    def test_no_conflicts_found(self):
        """
        Test Case 2: Clean file (Edge Case).
        Ensures the parser returns 0 for a file with no merge markers.
        """
        test_file = "tests/test-data/dummy_clean.txt"
        
        count = parse_conflict(test_file)
        
        assert count == 0, f"Expected 0 conflicts, but found {count}"

    def test_file_not_found(self, capsys):
        """
        Test Case 3: Missing file (Error Handling).
        Ensures the system prints an error message instead of crashing.
        """
        test_file = "non_existent_file.txt"
        
        parse_conflict(test_file)
        
        # Capture the print output from the script
        captured = capsys.readouterr()
        
        assert "Error: File non_existent_file.txt not found" in captured.out