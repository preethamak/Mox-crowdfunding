
# @pragma 0.4.0
"""
@license MIT
@ title: Funding
@ Author: Preetham AK
@ Notice: This is a contract to demonstrate funding mechanism.
    1. Get funds
    2. Withdraw funds
    3. Set minimum funding value
    4. Store the funders address

This type of addressing at the top is called Natspec Metadata:
Etherum Natural Language Specification Format(NatSpec) Metadata
"""

#interface AggregatorV3Interface:
#    def decimals() -> uint8: view
#    def description() -> String[1000]: view
#    def version() -> uint256: view
#    def latestAnswer() -> int256: view
from interfaces import AggregatorV3Interface
import get_price

# minimum_usd_decimals: public(constant(decimal)) = 50.0 
MINIMUM_USD: public(constant(uint256)) = 50 * (10**18)
OWNER: public(immutable(address))

funders: public(DynArray[address, 100])
address_to_amount_funded: public(HashMap[address, uint256])
price_feed: public(AggregatorV3Interface)

@deploy
def __init__(price_feed: address):
    self.price_feed = AggregatorV3Interface(price_feed)
    OWNER = msg.sender


@internal
def _only_owner():
    assert msg.sender == OWNER, "Not the contract owner"


@external
@payable
def fund():
    usd_value_of_eth: uint256 = get_price._get_eth_to_usd_rate(self.price_feed, msg.value)

    assert usd_value_of_eth >= MINIMUM_USD, "You need to spend more ETH!"
    self.address_to_amount_funded[msg.sender] += msg.value
    self.funders.append(msg.sender)


@external
def withdraw():
    self._only_owner()
    for funder: address in self.funders:
        self.address_to_amount_funded[funder] = 0
    self.funders = []
    # send(OWNER, self.balance)
    raw_call(OWNER, b"", value = self.balance)


@external
@view
def get_version() -> uint256:
    return staticcall self.price_feed.version()


@external
@view
def get_funder(index: uint256) -> address:
    return self.funders[index]


@external
@view
def get_owner() -> address:
    return OWNER

@external
@payable
def __default__():
    pass