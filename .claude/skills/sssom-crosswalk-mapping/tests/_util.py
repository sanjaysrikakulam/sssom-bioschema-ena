import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SK = os.path.dirname(HERE)
SCRIPTS = os.path.join(SK, "scripts")
FIXTURES = os.path.join(HERE, "fixtures")
PROJECT = os.path.abspath(os.path.join(SK, "..", "..", ".."))
SOURCES = os.path.join(PROJECT, "sources")
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)
