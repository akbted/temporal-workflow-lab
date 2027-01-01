from dataclasses import dataclass


@dataclass
class ConversionInput:
    amount: float
    base: str
    target: str