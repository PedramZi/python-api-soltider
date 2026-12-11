from abc import ABC, abstractmethod
import requests

class ApiBase(ABC):
    @abstractmethod
    def getresults(self, data):
        pass

    def getrequest(self, url, params):
        response = requests.get(url, params=params, timeout=20)
        response.raise_for_status()
        return self.getresults(response.json())