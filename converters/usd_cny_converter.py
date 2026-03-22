from .usd_converter import UsdConverter


class UsdCnyConverter(UsdConverter):
    def __init__(self):
        super().__init__('CNY')