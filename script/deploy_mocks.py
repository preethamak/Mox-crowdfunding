from mocks import mock_v3_aggregator
from moccasin.boa_tools import VyperContract

starting_decimal = 8
starting_price = int(2000e8)
def deploy_mock():
    mocks_con = mock_v3_aggregator.deploy(starting_decimal, starting_price)
    print(mocks_con)

def moccasin_main() -> VyperContract:
    return deploy_mock()