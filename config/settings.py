"""Central configuration, overridable through a local ``.env`` file."""
import os

from dotenv import load_dotenv

BASE_DIR: str = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(os.path.join(BASE_DIR, ".env"))

# --- Application under test (UI) --------------------------------------------
BASE_URL: str = os.getenv("BASE_URL", "https://the-internet.herokuapp.com").rstrip("/")

# --- API under test ---------------------------------------------------------
API_BASE_URL: str = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com").rstrip("/")

# --- Credentials ------------------------------------------------------------
USERNAME: str = os.getenv("TEST_USERNAME", "tomsmith")
PASSWORD: str = os.getenv("TEST_PASSWORD", "SuperSecretPassword!")
INVALID_PASSWORD: str = os.getenv("TEST_INVALID_PASSWORD", "WrongPassword!")

# --- Timeouts ---------------------------------------------------------------
DEFAULT_TIMEOUT: int = int(os.getenv("DEFAULT_TIMEOUT", "10000"))  # UI, milliseconds
API_TIMEOUT_SECONDS: float = float(os.getenv("API_TIMEOUT_SECONDS", "10"))  # requests, seconds

# --- Artifact paths ---------------------------------------------------------
RESULTS_DIR: str = os.path.join(BASE_DIR, "results")
SCREENSHOTS_DIR: str = os.path.join(RESULTS_DIR, "screenshots")
