from view import *
from model import get_currencies, get_currency, get_exchangeRates,get_exchangeRate, get_cross_exchangeRate
from urllib.parse import urlparse, parse_qs


def handle_get_startform(self) -> None:
    self.send_response(200)
    self.send_header("Content-type", "text/html; charset=utf-8")
    self.end_headers()
    self.wfile.write(bytes(render_startform(), "utf-8"))


def handle_get_currencies(self) -> None:
    try:
        currencies = get_currencies()
        currencies_json = render_currencies(currencies)

        self.send_json_response(currencies_json)
    except Exception as error:
        print("Произошла ошибка при доступе к базе данных", error)
        message = "Database is unavailable"
        response = render_error(message)
        self.send_json_response(response, status_code=500)


def handle_get_currency(self, code: str) -> None:
    name_cur = code.strip()
    if len(name_cur) == 0:
        print("Отсутствует нужное поле формы")
        message = "Currency code is missing"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return

    if len(name_cur) != 3 or not name_cur.isalpha() or not name_cur.isupper():
        print("Отсутствует нужное поле формы")
        message = "Invalid currency code"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return

    try:
        currency = get_currency(name_cur)

        if currency is None:
            print("Валюта с таким кодом не найдена")
            message = "Currency not found"
            response = render_error(message)
            self.send_json_response(response, status_code=404)
            return

        cur_response_json = render_currency(currency)

        self.send_json_response(cur_response_json)

    except Exception as error:
        print("Произошла ошибка при доступе к базе данных", error)
        message = "Database is unavailable"
        response = render_error(message)
        self.send_json_response(response, status_code=500)


def handle_get_exchangeRates(self) -> None:
    try:
        exchange_rates = get_exchangeRates()
        response = render_exchange_rates(exchange_rates)

        self.send_json_response(response)
    except Exception as error:
        print("Произошла ошибка при доступе к базе данных", error)
        message = "Database is unavailable"
        response = render_error(message)
        self.send_json_response(response, status_code=500)


def handle_get_exchangeRate(self, pair: str) -> None:
    name_pair = pair.strip()
    if len(name_pair) == 0:
        message = "Exchange rate codes are missing"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return

    base_code = name_pair[:3]
    target_code = name_pair[3:]

    if not self.is_valid_currency_code(base_code) or not self.is_valid_currency_code(target_code):
        message = "Invalid currency codes"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return


    if base_code == target_code:
        message = "Base and target currency codes cannot be the same"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return

    try:
        exhange_rate = get_exchangeRate(base_code, target_code)

        if exhange_rate is None:
            message = "Exchange rate not found"
            response = render_error(message)
            self.send_json_response(response, status_code=404)
            return


        exchange_rate = render_exchange_rate(exhange_rate)

        self.send_json_response(exchange_rate)
    except Exception as error:
        print("Произошла ошибка при доступе к базе данных", error)
        message = "Database is unavailable"
        response = render_error(message)
        self.send_json_response(response, status_code=500)


def handle_get_exchange(self) -> None:
    parsed_url = urlparse(self.path)
    params = parse_qs(parsed_url.query)

    if "from" not in params or "to" not in params or "amount" not in params:
        print("Отсутствует нужное поле формы")
        message = "Missing required form field"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return

    curr_base = params["from"][0].strip()
    curr_target = params["to"][0].strip()
    amount = params["amount"][0].strip()

    if not curr_base or not curr_target or not amount:
        print("Отсутствует нужное поле формы")
        message = "Missing required form field"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return

    if not self.is_valid_currency_code(curr_base) or not self.is_valid_currency_code(curr_target):
        print("Отсутствует нужное поле формы")
        message = "Invalid currency codes"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return

    if curr_base == curr_target:
        print("Отсутствует нужное поле формы")
        message = "Base and target currency codes cannot be the same"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return

    try:
        amount_value = float(amount)
        if amount_value < 0:
            print("Отсутствует нужное поле формы")
            message = "Invalid amount"
            response = render_error(message)
            self.send_json_response(response, status_code=400)
            return
    except ValueError:
        print("Отсутствует нужное поле формы")
        message = "Invalid amount"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return

    try:

        main_pair = get_exchangeRate(curr_base, curr_target)

    except Exception as error:
        print("Произошла ошибка при доступе к базе данных", error)
        message = "Database error"
        response = render_error(message)
        self.send_json_response(response, status_code=500)
        return


    if main_pair:
        main_exchange_response = main_exchange_rate(main_pair, amount_value)
        self.send_json_response(main_exchange_response)
        return


    try:

        reverse_pair = get_exchangeRate(curr_target, curr_base)

    except Exception as error:
        print("Произошла ошибка при доступе к базе данных", error)
        message = "Database error"
        response = render_error(message)
        self.send_json_response(response, status_code=500)
        return

    if reverse_pair:
        reverse_exchange_response = reverse_exchange_rate(reverse_pair, amount_value)
        self.send_json_response(reverse_exchange_response)
        return


    try:
        cross = get_cross_exchangeRate(curr_base, curr_target)
        
        if cross is None:
            print("Валютная пара с таким кодом не найдена")
            message = "Exchange rate not found"
            response = render_error(message)
            self.send_json_response(response, status_code=404)
            return

        usd_base_pair, usd_target_pair = cross

        if not usd_base_pair or not usd_target_pair:
            print("Валютная пара с таким кодом не найдена")
            message = "Exchange rate not found"
            response = render_error(message)
            self.send_json_response(response, status_code=404)
            return

        usd_base_rate = usd_base_pair[9]
        usd_target_rate = usd_target_pair[9]

        cross_rate = usd_target_rate / usd_base_rate



    except Exception as error:
        print("Произошла ошибка при доступе к базе данных", error)
        message = "Database error"
        response = render_error(message)
        self.send_json_response(response, status_code=500)
        return

    cross_exchange_response = cross_exchange_rate(usd_base_pair, usd_target_pair, cross_rate, amount_value)
    self.send_json_response(cross_exchange_response)
    return
