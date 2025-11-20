from src import fund
from moccasin.boa_tools import VyperContract
from moccasin.config import get_active_network
from script.deploy_mocks import deploy_mock

def deploy_fund(price_feed_address):
     
    # Deploy fund contract
    fund_contract = fund.deploy(price_feed_address)
    print(f'Fund contract deployed at: {fund_contract.address}')
    return fund_contract

def moccasin_main():
    active_network = get_active_network()
    
    if active_network.is_local_or_forked_network():
        # Use mock for local testing
        price_feed_contract = deploy_mock()
        price_feed_address = price_feed_contract.address
        print(f'Using mock price feed at: {price_feed_address}')
    else:
        # Use real Chainlink feed for live networks
        if active_network.name == "sepolia":
            price_feed_address = "0x694AA1769357215DE4FAC081bf1f309aDC325306"  # ETH/USD Sepolia
        elif active_network.name == "mainnet":
            price_feed_address = "0x5f4eC3Df9cbd43714FE2740f5E3616155c5b8419"  # ETH/USD Mainnet
        else:
            raise ValueError(f"No price feed configured for network: {active_network.name}")
        print(f'Using Chainlink price feed at: {price_feed_address}')

    deploy_fund(price_feed_address)
    #return fund_contract
