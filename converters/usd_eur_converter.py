from .usd_converter import UsdConverter


class UsdEurConverter(UsdConverter):
    def __init__(self):
        super().__init__('EUR')