from src import fund
from moccasin.boa_tools import VyperContract
from moccasin.config import get_active_network
from script.deploy_mocks import deploy_mock

#def deploy_fund():
    #print("Hii") 
    
    
def moccasin_main():
    
    active_network = get_active_network()
    price_feed: VyperContract = deploy_mock()
    fund_add = fund.deploy(price_feed)
    
    #price_feed = ""
    #if active_network.name == "sepolia":
    #    price_feed = "0x5f4eC3Df9cbd43714FE2740f5E3616155c5b8419"
    
    #deploy_fund()
    print(f'Contract deployed at {fund_add}')