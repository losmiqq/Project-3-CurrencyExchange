from model import *
from view import render_error, render_exchange_rate


def handle_patch_exchangeRate(self, pair: str) -> None:
    fields = self.read_form()

    if fields is None:
        print("Отсутствует тело запроса")
        message = "Missing request body"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return

    if "rate" not in fields:
        print("Отсутствует нужное поле формы")
        message = "Missing required form field"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return

    curr_rate = fields["rate"][0].strip()

    if not curr_rate:
        print("Отсутствует нужное поле формы")
        message = "Missing required form field"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return

    try:
        rate_value = float(curr_rate)
        if rate_value <=0:
            print("Отсутствует нужное поле формы")
            message = "Invalid exchange rate"
            response = render_error(message)
            self.send_json_response(response, status_code=400)
            return
    except ValueError:
        print("Отсутствует нужное поле формы")
        message = "Invalid exchange rate"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return


    name_pair = pair.strip()

    base_code = name_pair[:3]
    target_code = name_pair[3:]


    if not self.is_valid_currency_code(base_code) or not self.is_valid_currency_code(target_code):
        print("Отсутствует нужное поле формы")
        message = "Invalid currency codes"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return


    if base_code == target_code:
        print("Отсутствует нужное поле формы")
        message = "Base and target currency codes cannot be the same"
        response = render_error(message)
        self.send_json_response(response, status_code=400)
        return

    try:
        base_cur = get_currency(base_code)
        target_cur = get_currency(target_code)


        if base_cur is None or target_cur is None:
            print("Одна (или обе) валюта из валютной пары не существует в БД")
            message = "Currency not found"
            response = render_error(message)
            self.send_json_response(response, status_code=404)
            return


        if patch_exchangeRate(base_cur[0], target_cur[0], rate_value) is None:
            print("Валютная пара не существует в БД")
            message = "Exchange rate not found"
            response = render_error(message)
            self.send_json_response(response, status_code=404)
            return

        updated_exchange_rate = get_exchangeRate(base_code, target_code)

        if updated_exchange_rate is None:
            print("Валютная пара не существует в БД")
            message = "Exchange rate not found"
            response = render_error(message)
            self.send_json_response(response, status_code=404)
            return

        response = render_exchange_rate(updated_exchange_rate)
        self.send_json_response(response)

    except Exception as error:
        print("Произошла ошибка при доступе к базе данных", error)
        message = "Database error"
        response = render_error(message)
        self.send_json_response(response, status_code=500)
        return
