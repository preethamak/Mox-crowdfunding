# Moccasin Project

🐍 Welcome to your Moccasin project!

## Quickstart

1. Deploy to a fake local network that titanoboa automatically spins up!

```bash
mox run deploy
```

2. Run tests

```
mox test
```

_For documentation, please run `mox --help` or visit [the Moccasin documentation](https://cyfrin.github.io/moccasin)_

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

from src.interfaces import AggregatorV3Interface
import get_price

#Constants and immutables
minimum_usd: public(constant(uint256)) = as_wei_value(5, "ether")
price_feed: public(immutable(AggregatorV3Interface)) #0x5f4eC3Df9cbd43714FE2740f5E3616155c5b8419
owner: public(immutable(address))

#Storage variables
funders: public(DynArray[address, 1000])    #Number of funders
funder_to_amount_funded: public(HashMap[address, uint256])  #How much who funded

@deploy
@payable
def __init__(price_feed_: address):
    #minimum_usd = 5 * (10**18) #or as_wei_value(5, "ether")
    #price_feed = AggregatorV3Interface(0x5f4eC3Df9cbd43714FE2740f5E3616155c5b8419)
    self.price_feed = price_feed_
    owner = msg.sender

price_feed: public(address)

@external
def fund():
    self._fund()

@internal
@payable
def _fund():
    usd_value_of_eth: uint256 = get_price._get_eth_to_usd_rate(price_feed, msg.value)
    assert usd_value_of_eth > minimum_usd, "You must send more USD"
    self.funders.append(msg.sender)
    self.funder_to_amount_funded[msg.sender] += msg.value

@external
def withdraw():
    assert msg.sender == owner, "You are not a owner to withdraw money you idiot"
    send(owner, self.balance)

    for funder: address in self.funders:
        self.funder_to_amount_funded[funder] = 0  
    self.funders = [] #Resetting

@external
@view
def get_eth_to_usd(eth_amount: uint256) -> uint256:
    return get_price._get_eth_to_usd_rate(price_feed, eth_amount)

@external
@payable
def __default__():
    self._fund()
