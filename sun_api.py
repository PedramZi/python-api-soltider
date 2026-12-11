from api_base import ApiBase
from sun_data import SunData


class SunApi(ApiBase):
    def getresults(self, data):
        return SunData(
            sunrise=data.get("sunrise"),
            sunset=data.get("sunset"),
            timezone=data.get("tzid")
        )