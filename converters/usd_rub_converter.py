from .usd_converter import UsdConverter


class UsdRubConverter(UsdConverter):
    def __init__(self):
        super().__init__('RUB')