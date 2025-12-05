import pytest
from script.deploy import deploy_fund
from script.deploy import deploy_mock
from moccasin.config import get_active_network
from eth_utils import to_wei
import boa

SEND_VALUE = to_wei(1, "ether")

@pytest.fixture(scope="session")
def account():
    return get_active_network().get_default_account()

@pytest.fixture(scope="session")
def eth_usd():
    return deploy_mock()

@pytest.fixture(scope="function")
def fund(eth_usd):
    return deploy_fund(eth_usd)

@pytest.fixture(scope="function")
def fund_funded(fund, account):
    boa.env.set_balance(account.address, SEND_VALUE)
    with boa.env.prank(account.address):
        fund.fund(value=SEND_VALUE)
        
    return fund