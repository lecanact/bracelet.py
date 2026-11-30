import requests
from dataclasses import dataclass
from dotenv import load_dotenv
load_dotenv() # Just incase.

global __version__
__version__ = "2.0.2"
global __endpoint__
__endpoint__ = "https://api.bracelet.oriaxen.com"
global __all__
__all__= ["Bracelet", "__version__", "__endpoint__"]
global err

@dataclass
class BraceletData:
    status: str
    user: dict
    kv: dict

class Bracelet():
    """The Bracelet Object is created/registred from here to save your config."""
    def __init__(self, endpoint: str | None = "https://api.bracelet.oriaxen.com", debug: bool = False):
        if not endpoint.startswith("https://") or endpoint.startswith("http://"):
            print(f"[Bracelet] {endpoint} does not contain a valid scheme. (https:// or http://)")
            raise Exception
        self.endpoint = endpoint
        __endpoint__ = endpoint
        self.debug = debug

    def fetch_data(self, UserID):
        err = "No Errors Yet!"
        if not (UserID and self and self.debug and self.endpoint):
            err = "Please initialize this properly, do not directly call this function like you just have, please do: 'from bracelet import Bracelet bc_api = Bracelet() bc_api.fetch_data('USER_ID_HERE');'"
            data = None
        if self.debug == True:
            print(f"[Bracelet] Fetching BraceletData for {UserID} using {self.endpoint}")
        sub = True if self.endpoint.startswith("https://api") else False
        try:
            data = requests.get(f'{self.endpoint}/v1/users/{UserID}' if sub == True else '{self.endpoint}/api/v1/users/{UserID}')
            data = data.json()
            if self.debug == True:
                print(f"Response: {data}")
            if data and data['success'] and data['data']:
                if data['success'] == False:
                    err = data['data']
            else:
                err = f"Something really went wrong, the Bracelet API endpoint you requested ({self.endpoint}) seems to not be responding properly at all."
                raise Exception
        except Exception as e:
            err = e
            data = None # This will be handled properly eventually.
        if self.debug == True and data == None:
            print(f"[Bracelet] An Error Occurred While Fetching BraceletData For {UserID}: {err}")
            return err
        else:
            print(f"[Bracelet] Successfully Fetched BraceletData For {data['data']['user']['username']}")
        return data['data']
