import os
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Setup environment variables for testing
os.environ['POSTGRES_HOST'] = 'localhost'
os.environ['POSTGRES_PORT'] = '5432'
os.environ['POSTGRES_DB'] = 'test_db'
os.environ['POSTGRES_USER'] = 'test_user'
os.environ['POSTGRES_PASSWORD'] = 'test_pass'


@pytest.fixture(scope='function')
def mock_postgres(mocker):
    """
    Mocks the PostgresClient to intercept insert_batch calls 
    and avoid requiring a real postgres DB for ETL logic tests.
    """
    mock_client = mocker.patch('src.etl.extract_load.PostgresClient')
    mock_instance = mock_client.return_value
    mock_instance.insert_batch.return_value = True
    return mock_instance
