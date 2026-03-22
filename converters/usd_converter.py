import logging
import time

import requests

from .currency_converter import CurrencyConverter

logger = logging.getLogger(__name__)


class UsdConverter(CurrencyConverter):
    API_URL = "https://api.exchangerate-api.com/v4/latest/USD"

    def __init__(self, currency: str, max_retries: int = 3, retry_delay: int = 2):
        self._currency = currency
        self._max_retries = max_retries
        self._retry_delay = retry_delay
        self._rates = self._fetch_rates()

    def _fetch_rates(self):
        for attempt in range(self._max_retries):
            try:
                response = requests.get(self.API_URL, timeout=10)
                response.raise_for_status()
                return response.json()['rates']
            except requests.exceptions.RequestException as e:
                logger.error(f"Request failed (attempt {attempt + 1}/{self._max_retries}): {e}")
                if attempt < self._max_retries - 1:
                    time.sleep(self._retry_delay)
        logger.error("Max retries reached. Unable to fetch rates.")
        return None

    def convert(self, amount: float) -> float:
        return amount * self._rates[self._currency]
