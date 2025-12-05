import pytest
from moccasin.config import get_active_network
from script.deploy import deploy_fund
from tests.conftest import SEND_VALUE
import boa

@pytest.mark.staging
@pytest.mark.local
@pytest.mark.ignore_isolation
def test_can_fund_live():
    active_net = get_active_network()
    price_feed = active_net.manifest_named("price_feed")
    fund = deploy_fund(price_feed)
    fund.fund(value = SEND_VALUE)
    amount_funded = fund.address_to_amount_funded(boa.env.eoa)
    assert amount_funded == SEND_VALUE
    fund.withdraw()
    assert boa.env.get_balance(fund.address) == 0