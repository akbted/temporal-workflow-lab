from dataclasses import dataclass

@dataclass
class ConversionInput:
    amount: float
    base: str
    target: str

@dataclass
class ExchangeRate:
    rate: float
    date: str

@dataclass
class ConversionResult:
    amount: float
    rate: float
    converted_amount: float
    rate_date: str