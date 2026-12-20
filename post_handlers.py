from model import *
from view import render_error, render_exchange_rate, render_currency


def handle_post_currencies(self) -> None:
    fields = self.read_form()

    if fields is None:
        print("Отсутствует тело запроса")
        message = "Missing request body"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return

    if "name" not in fields or "code" not in fields or "sign" not in fields:
        print("Отсутствует нужное поле формы")
        message = "Missing required form field"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return

    curr_name = fields["name"][0].strip()
    curr_code = fields["code"][0].strip()
    curr_sign = fields["sign"][0].strip()

    if not curr_name or not curr_code or not curr_sign:
        print("Отсутствует нужное поле формы")
        message = "Missing required form field (EMPTY FIELD)"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return

    if len(curr_code) != 3:
        print("Отсутствует нужное поле формы")
        message = "Missing required form field (INVALID CODE LENGTH)"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return

    if not curr_name.replace(" ", "").isalpha()or not curr_code.isalpha() or not curr_code.isupper():
        print("Отсутствует нужное поле формы")
        message = "Missing required form field (INVALID NAME or CODE)"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return

    try:
        currDB = get_currency(curr_code)

        if currDB is not None:
            print("Валютная  уже существует")
            message = "Currency already exists"
            response = render_error(message)
            self.send_json_response(response, status_code=409)
            return

        post_currencies(curr_name, curr_code, curr_sign)

        currency = get_currency(curr_code)

        if currency is None:
            print("Валюта с таким кодом не найдена")
            message = "Currency not found"
            response = render_error(message)
            self.send_json_response(response, status_code=404)
            return

        cur_response_json = render_currency(currency)

        self.send_json_response(cur_response_json, status_code=201)

    except Exception as error:
        print("Произошла ошибка при доступе к базе данных", error)
        message = "Database error"
        response = render_error(message)
        self.send_json_response(response, status_code=500)
        return


def handle_post_exchangeRates(self) -> None:
    fields = self.read_form()
    if fields is None:
        print("Отсутствует тело запроса")
        message = "Missing request body"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return


    if "baseCurrencyCode" not in fields or "targetCurrencyCode" not in fields or "rate" not in fields:
        print("Отсутствует нужное поле формы")
        message = "Missing required form field"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return

    base_code = fields["baseCurrencyCode"][0].strip()
    target_code = fields["targetCurrencyCode"][0].strip()
    rate = fields["rate"][0].strip()

    if not base_code or not target_code or not rate:
        print("Отсутствует нужное поле формы")
        message = "Missing required form field"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return


    if base_code == target_code:
        print("Отсутствует нужное поле формы")
        message = "Base and target currency codes cannot be the same"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return


    if not self.is_valid_currency_code(base_code) or not self.is_valid_currency_code(target_code):
        print("Отсутствует нужное поле формы")
        message = "Invalid currency codes"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return

    try:
        rate_value = float(rate)
        if rate_value <= 0:
            print("Отсутствует нужное поле формы")
            message = "Invalid rate"
            response = render_error(message)
            self.send_json_response(response, status_code=400)
            return
    except ValueError:
        print("Отсутствует нужное поле формы")
        message = "Invalid rate"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return

    try:

        base_codeDB = get_currency(base_code)
        target_codeDB = get_currency(target_code)

        if base_codeDB is None or target_codeDB is None:
            print("Одна (или обе) валюта из валютной пары не существует в БД")
            message = "Currency not found"
            response = render_error(message)
            self.send_json_response(response, status_code=404)
            return


        exchange_Rate = get_exchangeRate(base_code, target_code)

        if exchange_Rate is not None:
            print("Валютная пара с таким кодом уже существует")
            message = "Exchange rate already exists"
            response = render_error(message)
            self.send_json_response(response, status_code=409)
            return

        post_exchangeRate(base_code, target_code, rate_value)

        row = get_exchangeRate(base_code, target_code)

        if row is None:
            print("Валютная пара с таким кодом не найдена")
            message = "Exchange rate not found"
            response = render_error(message)
            self.send_json_response(response, status_code=404)
            return

        response = render_exchange_rate(row)

        self.send_json_response(response, status_code=201)

    except Exception as error:
        print("Произошла ошибка при доступе к базе данных", error)
        message = "Database error"
        response = render_error(message)
        self.send_json_response(response, status_code=500)
        return
