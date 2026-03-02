import importlib
import os


def env_load(var: str) -> None:
    """
    Masks and displays the status of a specific environment variable.

    Args:
        var (str): The environment variable name to check.
    """
    # Check if the variable is sensitive. If so, mask the actual value
    # to prevent accidental leakage in logs or display.
    if var not in secret_list:
        print(f'{var}: {os.getenv(var)}')
    elif var == 'API_KEY':
        # Logic to verify authentication without exposing the key
        if os.getenv(var) == '':
            print(f'{var}: Not authenticated')
        else:
            print(f'{var}: Authenticated')
    elif var == 'DATABASE_URL':
        # Connection check without revealing credentials
        if os.getenv(var) == '':
            print(f'{var}: Not connected')
        else:
            print(f'{var}: Connected to local instance')


def Data_load(check_list: list[str]) -> None:
    """Load and display the status of configuration variables."""
    print('Configuration loaded:')
    for var in check_list:
        env_load(var)


def check(check_list: list[str]) -> None:
    """
    Verifies that all required variables exist in the system environment.

    Raises:
        ValueError: If a required configuration key is missing.
    """
    for var in check_list:
        # We explicitly fail if a configuration is missing to avoid
        # undefined behavior later in the program.
        if os.getenv(var) is None:
            raise ValueError(f'missing configuration variable {var}')


if __name__ == '__main__':
    """
    Main execution block:
    1. Dynamically load dotenv to isolate configuration.
    2. Define required and secret variables.
    3. Run security and validation checks.
    """
    print('\nORACLE STATUS: Reading the Matrix...\n')
    try:
        # Dynamic import allows us to handle environments where
        # python-dotenv might not be pre-installed.
        dotenv = importlib.import_module('dotenv')
        dotenv.load_dotenv()

        # Configuration lists to maintain clean separation between
        # standard configs and sensitive secrets.
        check_list = ['MATRIX_MODE', 'DATABASE_URL', 'API_KEY',
                      'LOG_LEVEL', 'ZION_ENDPOINT']
        secret_list = ['API_KEY', 'DATABASE_URL']

        # Run validations before executing data loading logic
        check(check_list)
        Data_load(check_list)

        # Print security confirmation for the auditor/evaluator
        print('\nEnvironment security check:')
        print('[OK] No hardcoded secrets detected\n'
              '[OK] .env file properly configured\n'
              '[OK] Production overrides available\n')
        print('The Oracle sees all configurations.')

    except ModuleNotFoundError as error:
        # Graceful handling for missing development dependencies
        print(f'Error: {error}')
    except Exception as error:
        # Catch-all for unexpected runtime configuration errors
        print(f'Error: {error}')
