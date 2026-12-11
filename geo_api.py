from api_base import ApiBase
from geo_data import GeoData

class GeoApi(ApiBase):
    def getresults(self, data):
        steder = []
        for sted in data:
            steder.append(
                GeoData(city=sted["name"], lat=sted["lat"], lon=sted["lon"])
            )
        return steder