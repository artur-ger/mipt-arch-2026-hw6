from .usd_converter import UsdConverter


class UsdGbpConverter(UsdConverter):
    def __init__(self):
        super().__init__('GBP')