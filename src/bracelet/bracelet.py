import requests
from dataclasses import dataclass
from dotenv import load_dotenv
load_dotenv() # Just incase.

__all__= ["Bracelet", "__version__", "__endpoint__"]

global __version__
global __endpoint__
global err

@dataclass
class BraceletData:
    status: str
    user: dict
    kv: dict

class Bracelet():
    __version__ = "2.0.4"
    __endpoint__ = "https://api.bracelet.oriaxen.com"

    """The Bracelet Object is created/registered from here to save your config."""
    def __init__(self, endpoint: str = "https://api.bracelet.oriaxen.com", debug: bool = False):
        if not endpoint.startswith("https://") or endpoint.startswith("http://"):
            print(f"[Bracelet] {endpoint} does not contain a valid scheme. (https:// or http://)")
            raise Exception
        self.endpoint = endpoint
        __endpoint__ = endpoint
        self.debug = debug

    def fetch_data(self, UserID):
        err = "No Errors Yet!"
        if not (UserID and self and self.endpoint and self.debug):
            err = "Please initialize this properly, do not directly call this function like you just have, please do: 'from bracelet import Bracelet bc_api = Bracelet() bc_api.fetch_data('USER_ID_HERE');'"
            data = None
        endpoint_url = f'{self.endpoint}/v1/users/{UserID}' if self.endpoint.startswith('https://api.') == True else f'{self.endpoint}/api/v1/users/{UserID}'
        if self.debug == True:
            print(f"[Bracelet] Fetching BraceletData for {UserID} using {endpoint_url.replace(f'/{UserID}', '')}")
        try:
            data = requests.get(endpoint_url)
            data = data.json()
            if self.debug == True:
                print(f"[Bracelet] Response: {data}")
            if data and data['success'] and data['data']:
                if data['success'] == False:
                    err = data['data']
            else:
                err = f"Something really went wrong, the Bracelet API endpoint you requested ({self.endpoint}) seems to not be responding properly at all."
                data = None
        except Exception as e:
            err = e
            data = None
        if data == None:
            if self.debug == True:
                print(f"[Bracelet] An Error Occurred While Fetching BraceletData For {UserID}: {err}")
            err = f"[Bracelet] {err}"
            return err
        if self.debug == True:
            print(f"[Bracelet] Successfully Fetched BraceletData For {data['data']['user']['username']}")
        return data['data']

#print(Bracelet().fetch_data("448b2ed4-d03e-4dee-857c-14e03d3f688c")) # Was testing here
