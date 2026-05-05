import pytest
import json
import os

def pytest_addoption(parser):
    """Add custom command line options for pytest."""
    parser.addoption(
        "--env",
        action="store",
        default="qa",
        help="Environment to run tests against: qa or prod"
    )

@pytest.fixture(scope="session")
def env_config(request):
    """Load the corresponding JSON fixture based on the --env argument for zero-code switching."""
    env = request.config.getoption("--env")
    config_path = os.path.join(os.path.dirname(__file__), "..", "config", f"{env}.json")
    
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Configuration file for environment '{env}' not found at {config_path}")
        
    with open(config_path, "r") as file:
        config = json.load(file)
        
    return config

@pytest.fixture(scope="session")
def base_url(env_config):
    """Fixture to provide the base URL for the tests."""
    return env_config["base_url"]
