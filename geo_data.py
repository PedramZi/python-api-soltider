from dataclasses import dataclass

@dataclass
class GeoData:
    city: str
    lat: float
    lon: float