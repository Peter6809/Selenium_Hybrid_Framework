from dynaconf import Dynaconf
from pathlib import Path

settings = Dynaconf(
    settings_files=[Path("config/config.properties")],
)

def read_config(collection: str, name: str) -> str:
    """
        Author Name: Tejesh
        Method Name: read_config
        Method Description: Accesses values using Dynaconf. Dynaconf flattens nested sections
                            using dot or underscore notation.
        Parameters: collection (str): The section or category name in the config.
                    name (str): The specific key name to retrieve.
        Return Type: str (Returns the configuration value as a string).
    """
    try:
        key = f"{collection}.{name}"
        return str(settings.get(key))
    except Exception as e:
        raise e

# Usage
# url = read_config("default", "url")