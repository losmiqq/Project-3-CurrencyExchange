import sqlite3
from decimal import Decimal, ROUND_HALF_UP

db = sqlite3.connect("DataBase_PR3.db")

cursor = db.cursor()

def to_rate_decimal(value):
    return float(Decimal(str(value)).quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP))

def select_exchange_rate(base_curr, target_curr):
    cursor.execute("""
        SELECT
            ExchangeRates.ID,
            BaseCurrency.ID,
            BaseCurrency.FullName,
            BaseCurrency.Code,
            BaseCurrency.Sign,
            TargetCurrency.ID,
            TargetCurrency.FullName,
            TargetCurrency.Code,
            TargetCurrency.Sign,
            ExchangeRates.Rate
        FROM ExchangeRates
        JOIN Currencies AS BaseCurrency
            ON ExchangeRates.BaseCurrencyId = BaseCurrency.ID
        JOIN Currencies AS TargetCurrency
            ON ExchangeRates.TargetCurrencyId = TargetCurrency.ID
        WHERE BaseCurrency.Code = ? AND TargetCurrency.Code = ?
    """, (base_curr, target_curr))
    return cursor.fetchone()


def get_sign(sign):
    cursor.execute("SELECT * FROM Signs WHERE Sign = ?", (sign,))
    signs = cursor.fetchone()
    return signs

def get_currencies():
    cursor.execute("SELECT * FROM Currencies")
    currencies = cursor.fetchall()
    return currencies


def get_currency(currency_code):
    cursor.execute("SELECT * FROM Currencies WHERE Code = ?", (currency_code,))
    currency = cursor.fetchone()
    return currency



def get_exchangeRates():
    cursor.execute("""
        SELECT
            ExchangeRates.ID,
            BaseCurrency.ID,
            BaseCurrency.FullName,
            BaseCurrency.Code,
            BaseCurrency.Sign,
            TargetCurrency.ID,
            TargetCurrency.FullName,
            TargetCurrency.Code,
            TargetCurrency.Sign,
            ExchangeRates.Rate
        FROM ExchangeRates
        JOIN Currencies AS BaseCurrency
            ON ExchangeRates.BaseCurrencyId = BaseCurrency.ID
        JOIN Currencies AS TargetCurrency
            ON ExchangeRates.TargetCurrencyId = TargetCurrency.ID
    """)
    exchange_rates = cursor.fetchall()
    return exchange_rates



def get_exchangeRate(base_currency, target_currency):
    cursor.execute("SELECT * FROM Currencies WHERE Code = ?",
                    (base_currency,))
    base_cur = cursor.fetchone()

    cursor.execute("SELECT * FROM Currencies WHERE Code = ?",
                    (target_currency,))
    target_cur = cursor.fetchone()

    if base_cur is None or target_cur is None:
        return None

    exchange_rate = select_exchange_rate(base_currency, target_currency)
    return exchange_rate




def get_cross_exchangeRate(base_currency, target_currency):
    usd_base_pair = select_exchange_rate("USD", base_currency)
    usd_target_pair = select_exchange_rate("USD", target_currency)
    return usd_base_pair, usd_target_pair

#############################################################################
#############################################################################
#############################################################################

def post_currencies(full_name, code, sign):
    cursor.execute("""
    INSERT INTO Currencies (FullName,Code,Sign)
    VALUES (?,?,?)
    """, (full_name, code, sign))
    cursor.connection.commit()



def post_exchangeRate(base_currency, target_currency, rate):
    rate = to_rate_decimal(rate)

    exchange_rate = select_exchange_rate(base_currency, target_currency)

    if exchange_rate is not None:
        return None

    cursor.execute("""
        INSERT INTO ExchangeRates(
        BaseCurrencyId,
        TargetCurrencyId,
        Rate)
        VALUES (
        (SELECT ID FROM Currencies WHERE Code = ?),
        (SELECT ID FROM Currencies WHERE Code = ?),
        ?)""", (base_currency, target_currency, rate))

    cursor.connection.commit()


def patch_exchangeRate(base_currency, target_currency, new_rate):
    new_rate = to_rate_decimal(new_rate)

    cursor.execute("""
    UPDATE ExchangeRates
    SET Rate = ?
    WHERE BaseCurrencyId = ? AND TargetCurrencyId = ?""",
    (new_rate, base_currency, target_currency))

    if cursor.rowcount == 0:
        return None

    cursor.connection.commit()
    return True
