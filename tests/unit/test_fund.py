import boa
from eth_utils import to_wei

SEND_VALUE = to_wei(1, "ether")

def test_price_is_correct(fund, eth_usd):
    assert fund.price_feed() == eth_usd.address
    
def test_starting_value(fund, account):
    assert fund.MINIMUM_USD() >= 50 * (10**18)
    assert fund.OWNER() == account.address
    
def test_fund_fail(fund):
    with boa.reverts():
        fund.fund()
        
def test_fund_with_money(fund, account):
    boa.env.set_balance(account.address, SEND_VALUE)
    fund.fund(value=SEND_VALUE)
    
    funders = fund.funders(0)
    
    assert funders == account.address
    
    assert fund.address_to_amount_funded(funders) == SEND_VALUE