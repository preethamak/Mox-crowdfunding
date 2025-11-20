import pytest
from script.deploy import deploy_fund
from script.deploy import deploy_mock
from moccasin.config import get_active_network

@pytest.fixture(scope="session")
def account():
    return get_active_network().get_default_account()

@pytest.fixture(scope="session")
def eth_usd():
    return deploy_mock()

@pytest.fixture(scope="function")
def fund(eth_usd):
    return deploy_fund(eth_usd)