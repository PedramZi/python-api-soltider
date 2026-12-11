from dataclasses import dataclass

@dataclass
class SunData:
    sunrise: str | None
    sunset: str | None
    timezone: str | None