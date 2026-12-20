import json
from decimal import Decimal, ROUND_HALF_UP

def round2(value) -> float:
    return float(Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def render_error(message):
    error_response = {"message": message}
    error_json = json.dumps(error_response, ensure_ascii=False)
    return error_json

def render_startform():
    text = "<html><body><h1>ОБМЕННИК ВАЛЮТ</h1></body></html>"
    return text


def render_currency_dict(exchange_rate, start_index):
    return {
        "id": exchange_rate[start_index],
        "name": exchange_rate[start_index + 1],
        "code": exchange_rate[start_index + 2],
        "sign": exchange_rate[start_index + 3]
    }


def render_currency_row(row):
    return {
        "id": row[0],
        "name": row[2],
        "code": row[1],
        "sign": row[3]
    }



def render_currencies(currencies):
    currencies_data = []
    for row in currencies:
        currency = render_currency_row(row)
        currencies_data.append(currency)

    currencies_json = json.dumps(currencies_data, ensure_ascii=False)
    return currencies_json


#delete
def render_currency(currency):
    currency_data = render_currency_row(currency)
    currency_json = json.dumps(currency_data, ensure_ascii=False)
    return currency_json



def render_exchange_rates(exchange_rates):
    exchange_rates_data = []
    for row in exchange_rates:
        exchange_rate = {
            "id": row[0],
            "baseCurrency": render_currency_dict(row, 1),
            "targetCurrency": render_currency_dict(row, 5),
            "rate": row[9]
        }
        exchange_rates_data.append(exchange_rate)
    exchange_rates_json = json.dumps(exchange_rates_data, ensure_ascii=False)
    return exchange_rates_json



def render_exchange_rate(exchange_rate):
    exchange = {
        "id": exchange_rate[0],
        "baseCurrency": render_currency_dict(exchange_rate, 1),
        "targetCurrency": render_currency_dict(exchange_rate, 5),
        "rate": exchange_rate[9]
    }
    exchange_rate_json = json.dumps(exchange, ensure_ascii=False)
    return exchange_rate_json



def main_exchange_rate(cross_rate, amount_value):
    exchange = {
        "baseCurrency": render_currency_dict(cross_rate, 1),
        "targetCurrency": render_currency_dict(cross_rate, 5),
        "rate": cross_rate[9],
        "amount": amount_value,
        "convertedAmount": round2(cross_rate[9] * amount_value)
    }
    main_exchange_rate_json = json.dumps(exchange, ensure_ascii=False)
    return main_exchange_rate_json




def reverse_exchange_rate(exchange_rate, amount_value):
    exchange = {
        "baseCurrency": render_currency_dict(exchange_rate, 5),
        "targetCurrency": render_currency_dict(exchange_rate, 1),
        "rate": 1 / exchange_rate[9],
        "amount": amount_value,
        "convertedAmount": round2((1/exchange_rate[9]) * amount_value)
    }
    reverse_exchange_rate_json = json.dumps(exchange, ensure_ascii=False)
    return reverse_exchange_rate_json



def cross_exchange_rate(usd_base_pair, usd_target_pair, cross_rate, amount_value):
    exchange = {
        "baseCurrency": render_currency_dict(usd_base_pair, 5),
        "targetCurrency": render_currency_dict(usd_target_pair, 5),
        "rate": cross_rate,
        "amount": amount_value,
        "convertedAmount": round2(cross_rate * amount_value)
    }
    cross_exchange_rate_json = json.dumps(exchange, ensure_ascii=False)
    return cross_exchange_rate_json
