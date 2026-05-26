import pytest


@pytest.fixture(autouse=True)
def _transaction_db(request, db):
    pass
