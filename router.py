from get_handlers import handle_get_startform, handle_get_currencies, handle_get_currency, handle_get_exchangeRates, handle_get_exchangeRate, handle_get_exchange
from post_handlers import handle_post_currencies, handle_post_exchangeRates
from patch_handler import handle_patch_exchangeRate


def route(path: str, method: str):# -> tuple[dict[Any, Any], Callable[..., None]] | tuple[dict[str, str | Any], Callable[..., None]] | tuple[dict[str, str | Any], Callable[..., Any]] | tuple[dict[Any, Any], None]:# -> tuple[dict[Any, Any], Callable[..., None]] | tuple[dict[str, str | Any], Callable[..., None]] | tuple[dict[Any, Any], None]:# -> tuple[dict[Any, Any], Callable[..., None]] | tuple[dict[str, str | Any], Callable[..., None]] | tuple[dict[Any, Any], None]:# -> tuple[dict[Any, Any], Callable[..., None]] | tuple[dict[str, str | Any], Callable[..., None]] | tuple[dict[Any, Any], None]:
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
