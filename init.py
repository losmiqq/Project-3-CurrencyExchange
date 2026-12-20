import sqlite3

# Create DataBase
db = sqlite3.connect("DataBase_PR3.db")

# Create cursor
cursor = db.cursor()

cursor.execute("PRAGMA foreign_keys = ON")

# Creating CURRENCIES table in db
cursor.execute("""
CREATE TABLE Currencies (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Code TEXT NOT NULL UNIQUE,
    FullName TEXT NOT NULL,
    Sign TEXT NOT NULL
)
""")

#Full a fields with UAH in db
cursor.execute("""
INSERT INTO Currencies (Code, FullName, Sign)
VALUES ('UAH', 'Ukrainian Hryvnia', '₴')
""")

# Full a fields with USD in db
cursor.execute("""
INSERT INTO Currencies (Code, FullName, Sign)
VALUES ("USD", "United State Dollar", "$")
""")

# Full a fields with AUD in db
cursor.execute("""
INSERT INTO Currencies (Code, FullName, Sign)
VALUES ("AUD", "Australian Dollar", "A$")
""")

# Full a fields with EUR in db
cursor.execute("""
INSERT INTO Currencies (Code, FullName, Sign)
VALUES ("EUR", "Euro", "€")
""")


# Creating EXCHANGE table in db
cursor.execute("""
CREATE TABLE ExchangeRates (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    BaseCurrencyId INTEGER NOT NULL,
    TargetCurrencyId INTEGER NOT NULL,
    Rate DECIMAL(6) NOT NULL,

    FOREIGN KEY (BaseCurrencyId) REFERENCES Currencies(ID),
    FOREIGN KEY (TargetCurrencyId) REFERENCES Currencies(ID),

    UNIQUE (BaseCurrencyId, TargetCurrencyId)
)
""")



# Add exchange pair USD-AUD
cursor.execute("""INSERT INTO ExchangeRates (
    BaseCurrencyId,
    TargetCurrencyId,
    Rate
)
VALUES (
    (SELECT ID FROM Currencies WHERE Code = "USD"),
    (SELECT ID FROM Currencies WHERE Code = "AUD"),
    1.42
    )""")


# Add exchange pair AUD-USD
cursor.execute("""INSERT INTO ExchangeRates (
    BaseCurrencyId,
    TargetCurrencyId,
    Rate
)
VALUES (
    (SELECT ID FROM Currencies WHERE Code = "AUD"),
    (SELECT ID FROM Currencies WHERE Code = "USD"),
    0.7
    )""")


# Add exchange pair USD-EUR
cursor.execute("""INSERT INTO ExchangeRates (
    BaseCurrencyId,
    TargetCurrencyId,
    Rate
)
VALUES (
    (SELECT ID FROM Currencies WHERE Code = "USD"),
    (SELECT ID FROM Currencies WHERE Code = "EUR"),
    0.91
    )""")



#Creating SIGNS table in db
cursor.execute("""
CREATE TABLE Signs (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Sign TEXT NOT NULL UNIQUE
)
""")

CURRENCY_SIGNS = (
    "$", "€", "£", "¥", "￥", "₹", "₽", "₴",
    "₩", "₪", "₺", "₫", "฿", "₦", "₱", "₲",
    "₵", "₡", "₸", "₼", "֏", "؋", "৳", "ƒ",
    "L", "лв", "ден", "Kč", "zł", "Ft", "kr",
    "CHF", "R$", "A$", "B$", "C$", "NZ$", "S$",
    "HK$", "SG$", "US$", "BZ$", "Bds$", "TT$",
    "J$", "Kz", "KM", "Br", "FBu", "Bs.", "د.إ",
    "د.ب", "د.ج", "ر.ع.", "ر.ق", "ر.س", "ر.ي",
    "﷼", "៛", "₭", "₮", "₾", "₨", "৲", "৻",
    "د.ت", "د.م.",
    "FJ$", "MX$", "CL$", "AR$", "CO$", "EC$", "UY$",
    "G$", "GY$", "K$", "L$", "MOP$", "RD$", "NT$",
    "Z$", "ZK$", "G£", "£S", "£E", "£L", "£M", "ل.د"
)

#Full Signs table with signs
for sign in CURRENCY_SIGNS:
    cursor.execute("""
    INSERT INTO Signs (sign)
    VALUES (?)
    """, (sign,))

db.commit()
db.close()
