import boa
from tests.conftest import SEND_VALUE

RANDOM_USER = boa.env.generate_address()


def test_price_is_correct(fund, eth_usd):
    assert fund.price_feed() == eth_usd.address
    
def test_starting_value(fund, account):
    assert fund.MINIMUM_USD() >= 50 * (10**18)
    assert fund.OWNER() == account.address
    
def test_fund_fail(fund):
    with boa.reverts():
        fund.fund()
        
def test_fund_with_money(fund_funded, account):
    boa.env.set_balance(account.address, SEND_VALUE)
    funders = fund_funded.funders(0)
    
    assert funders == account.address
    
    assert fund_funded.address_to_amount_funded(funders) == SEND_VALUE
    
def test_non_owner(fund_funded, account):
    
    with boa.env.prank(RANDOM_USER):
        with boa.reverts("Not the contract owner"):
            fund_funded.withdraw()
            
def test_owner_withdraw(fund_funded):
    with boa.env.prank(fund_funded.OWNER()):
        fund_funded.withdraw()
        
    assert boa.env.get_balance(fund_funded.address) == 0