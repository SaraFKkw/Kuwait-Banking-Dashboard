"""
config.py - the settings in ONE place.

If a bank ticker does not work, or you want to add an indicator, change it here.
Both test_data.py and app.py read these settings.
"""

# Each bank has a list of possible Yahoo Finance tickers. The app tries them in
# order and uses the first one that returns prices. Banks with no working
# ticker are dropped automatically and listed in the sidebar.
BANKS = {
    "National Bank of Kuwait (NBK)": ["NBK.KW"],
    "Kuwait Finance House (KFH)": ["KFH.KW"],
    "Boubyan Bank": ["BOUBYAN.KW"],
    "Gulf Bank": ["GBK.KW"],
    "Burgan Bank": ["BURG.KW", "BURGAN.KW"],
    "Warba Bank": ["WARBABANK.KW", "WARB.KW"],
    "Al Ahli Bank of Kuwait (ABK)": ["ABKK.KW", "ABK.KW"],
    "Commercial Bank of Kuwait (CBK)": ["CBK.KW"],
    "Kuwait International Bank (KIB)": ["KIB.KW"],
}

# Brent crude oil futures on Yahoo Finance
BRENT_TICKER = "BZ=F"

# World Bank indicator codes (country code for Kuwait = KWT)
WB_INDICATORS = {
    "GDP growth (% per year)": "NY.GDP.MKTP.KD.ZG",
    "Inflation, consumer prices (% per year)": "FP.CPI.TOTL.ZG",
    "Domestic credit to private sector (% of GDP)": "FS.AST.PRVT.GD.ZS",
    "Lending interest rate (%)": "FR.INR.LEND",
    "Interest rate spread: lending minus deposit (%)": "FR.INR.LNDP",
    "Non-performing loans (% of total loans)": "FB.AST.NPER.ZS",
}

# NewsData.io search queries (the free plan returns recent English news only)
NEWS_QUERIES = [
    "Kuwait AND (bank OR banks OR banking)",
    "Kuwait AND (economy OR oil OR \"interest rates\" OR \"central bank\")",
]
