from get_handlers import *
from post_handlers import *
from patch_handler import *


def route(path, method):
    if path == "/" and method == "GET":
        return {}, handle_get_startform

    elif path == "/currencies" and method == "GET":
        return {}, handle_get_currencies

    elif path.startswith("/currency/") and method == "GET":
        code = path.split("/")[-1]
        return {"code": code}, handle_get_currency

    elif path == "/exchangeRates" and method == "GET":
        return {}, handle_get_exchangeRates

    elif path.startswith("/exchangeRate/") and method == "GET":
        pair = path.split("/")[-1]
        return {"pair": pair}, handle_get_exchangeRate

    elif path.startswith("/exchange") and method == "GET":
        return {}, handle_get_exchange

    elif path == "/currencies" and method == "POST":
        return {}, handle_post_currencies

    elif path == "/exchangeRates" and method == "POST":
        return {}, handle_post_exchangeRates

    elif path.startswith("/exchangeRate/") and method == "PATCH":
        pair = path.split("/")[-1]
        return {"pair": pair}, handle_patch_exchangeRate

    return {}, None
