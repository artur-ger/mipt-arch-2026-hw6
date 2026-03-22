from converters import UsdRubConverter, UsdEurConverter, UsdGbpConverter, UsdCnyConverter


def main():
    amount = float(input('Введите значение в USD: \n'))

    converters = [
        ('RUB', UsdRubConverter()),
        ('EUR', UsdEurConverter()),
        ('GBP', UsdGbpConverter()),
        ('CNY', UsdCnyConverter()),
    ]

    for currency, converter in converters:
        print(f"{amount} USD to {currency}: {converter.convert(amount)}")


if __name__ == "__main__":
    main()