"""Pytest configuration for blake_bimetalism tests.

Ensures matplotlib uses a headless backend and a temporary config directory
to prevent permission errors and race conditions when building the font cache.
"""

import os
import sys
import tempfile
import atexit
import shutil

# Force headless backend for matplotlib in tests
os.environ.setdefault("MPLBACKEND", "Agg")

# Handle Matplotlib cache permission errors transparently by auto-generating
# a temporary MPLCONFIGDIR for the test session if one is not set.
if not os.environ.get("MPLCONFIGDIR"):
    temp_mpl_dir = tempfile.mkdtemp(prefix="matplotlib_blake_tests_")
    os.environ["MPLCONFIGDIR"] = temp_mpl_dir
    
    # Clean up the directory after tests exit
    def cleanup_mpl_dir():
        if os.path.exists(temp_mpl_dir):
            shutil.rmtree(temp_mpl_dir, ignore_errors=True)
            
    atexit.register(cleanup_mpl_dir)

# Add src/ to path so we can import project modules
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SRC = os.path.join(ROOT, "src")
if SRC not in sys.path:
    sys.path.insert(0, SRC)
