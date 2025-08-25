"""
Comprehensive BSE (Bombay Stock Exchange) Stocks List
All major BSE stocks organized by sector
"""

BSE_STOCKS = {
    "IT & Software": [
        "TCS.BO",           # Tata Consultancy Services
        "INFY.BO",          # Infosys
        "WIPRO.BO",         # Wipro
        "HCLTECH.BO",       # HCL Technologies
        "TECHM.BO",         # Tech Mahindra
        "LTI.BO",           # L&T Infotech
        "MINDTREE.BO",      # Mindtree
        "MPHASIS.BO",       # Mphasis
        "COFORGE.BO",       # Coforge
        "LTTS.BO",          # L&T Technology Services
        "PERSISTENT.BO",    # Persistent Systems
        "CYIENT.BO",        # Cyient
        "HEXAWARE.BO",      # Hexaware Technologies
        "NIITTECH.BO",      # NIIT Technologies
        "ROLTA.BO",         # Rolta India
        "KPIT.BO",          # KPIT Technologies
        "ZENSAR.BO",        # Zensar Technologies
        "SONATA.BO",        # Sonata Software
        "INTELLECT.BO",     # Intellect Design Arena
        "RAMCO.BO",         # Ramco Systems
    ],
    
    "Banking & Finance": [
        "HDFCBANK.BO",      # HDFC Bank
        "ICICIBANK.BO",     # ICICI Bank
        "SBIN.BO",          # State Bank of India
        "KOTAKBANK.BO",     # Kotak Mahindra Bank
        "AXISBANK.BO",      # Axis Bank
        "INDUSINDBK.BO",    # IndusInd Bank
        "FEDERALBNK.BO",    # Federal Bank
        "BANDHANBNK.BO",    # Bandhan Bank
        "IDFCFIRSTB.BO",    # IDFC First Bank
        "PNB.BO",           # Punjab National Bank
        "BANKBARODA.BO",    # Bank of Baroda
        "CANBK.BO",         # Canara Bank
        "UNIONBANK.BO",     # Union Bank of India
        "INDIANB.BO",       # Indian Bank
        "CENTRALBK.BO",     # Central Bank of India
        "IOB.BO",           # Indian Overseas Bank
        "YESBANK.BO",       # Yes Bank
        "RBLBANK.BO",       # RBL Bank
        "SOUTHBANK.BO",     # South Indian Bank
        "KARURBANK.BO",     # Karur Vysya Bank
    ],
    
    "Oil & Gas": [
        "RELIANCE.BO",      # Reliance Industries
        "ONGC.BO",          # Oil & Natural Gas Corporation
        "IOC.BO",           # Indian Oil Corporation
        "BPCL.BO",          # Bharat Petroleum Corporation
        "HPCL.BO",          # Hindustan Petroleum Corporation
        "GAIL.BO",          # GAIL (India)
        "OIL.BO",           # Oil India
        "MGL.BO",           # Mahanagar Gas
        "IGL.BO",           # Indraprastha Gas
        "GSPL.BO",          # Gujarat State Petronet
        "PETRONET.BO",      # Petronet LNG
        "AEGISCHEM.BO",     # Aegis Logistics
        "DEEPAKNTR.BO",     # Deepak Nitrite
        "NOCIL.BO",         # NOCIL
        "TIDEWATER.BO",     # Tidewater Oil
    ],
    
    "Metals & Mining": [
        "TATASTEEL.BO",     # Tata Steel
        "JSWSTEEL.BO",      # JSW Steel
        "HINDALCO.BO",      # Hindalco Industries
        "VEDL.BO",          # Vedanta
        "COALINDIA.BO",     # Coal India
        "SAIL.BO",          # Steel Authority of India
        "JINDALSTEL.BO",    # Jindal Steel & Power
        "NMDC.BO",          # NMDC
        "MOIL.BO",          # MOIL
        "RATNAMANI.BO",     # Ratnamani Metals & Tubes
        "WELCORP.BO",       # Welspun Corp
        "JSWENERGY.BO",     # JSW Energy
        "ADANIENT.BO",      # Adani Enterprises
        "HINDZINC.BO",      # Hindustan Zinc
        "NATIONALUM.BO",    # National Aluminium Company
    ],
    
    "Automobiles": [
        "MARUTI.BO",        # Maruti Suzuki India
        "HYUNDAI.BO",       # Hyundai Motor India
        "M&M.BO",           # Mahindra & Mahindra
        "TATAMOTORS.BO",    # Tata Motors
        "BAJAJ-AUTO.BO",    # Bajaj Auto
        "TVSMOTOR.BO",      # TVS Motor Company
        "HEROMOTOCO.BO",    # Hero MotoCorp
        "EICHERMOT.BO",     # Eicher Motors
        "ASHOKLEY.BO",      # Ashok Leyland
        "BHARATFORG.BO",    # Bharat Forge
        "MOTHERSUMI.BO",    # Motherson Sumi Systems
        "BOSCHLTD.BO",      # Bosch
        "MRF.BO",           # MRF
        "APOLLOTYRE.BO",    # Apollo Tyres
        "CEAT.BO",          # CEAT
        "BALKRISIND.BO",    # Balkrishna Industries
        "EXIDEIND.BO",      # Exide Industries
        "AMARA.BO",         # Amara Raja Batteries
        "ESCORTS.BO",       # Escorts
        "FORCEMOT.BO",      # Force Motors
    ],
    
    "FMCG & Consumer": [
        "HINDUNILVR.BO",    # Hindustan Unilever
        "ITC.BO",           # ITC
        "NESTLEIND.BO",     # Nestle India
        "BRITANNIA.BO",     # Britannia Industries
        "DABUR.BO",         # Dabur India
        "MARICO.BO",        # Marico
        "GODREJCP.BO",      # Godrej Consumer Products
        "COLPAL.BO",        # Colgate-Palmolive (India)
        "PGHH.BO",          # Procter & Gamble Hygiene
        "VBL.BO",           # Varun Beverages
        "UBL.BO",           # United Breweries
        "RADICO.BO",        # Radico Khaitan
        "EMAMILTD.BO",      # Emami
        "JYOTHYLAB.BO",     # Jyothy Labs
        "GILLETTE.BO",      # Gillette India
        "HONAUT.BO",        # Honeywell Automation India
        "VGUARD.BO",        # V-Guard Industries
        "CROMPTON.BO",      # Crompton Greaves Consumer Electricals
        "HAVELLS.BO",       # Havells India
        "ORIENTELEC.BO",    # Orient Electric
    ],
    
    "Pharmaceuticals": [
        "SUNPHARMA.BO",     # Sun Pharmaceutical Industries
        "DRREDDY.BO",       # Dr. Reddy's Laboratories
        "CIPLA.BO",         # Cipla
        "DIVISLAB.BO",      # Divi's Laboratories
        "BIOCON.BO",        # Biocon
        "LUPIN.BO",         # Lupin
        "CADILAHC.BO",      # Cadila Healthcare
        "AUROPHARMA.BO",    # Aurobindo Pharma
        "TORNTPHARM.BO",    # Torrent Pharmaceuticals
        "GLENMARK.BO",      # Glenmark Pharmaceuticals
        "ALKEM.BO",         # Alkem Laboratories
        "IPCALAB.BO",       # IPCA Laboratories
        "LALPATHLAB.BO",    # Dr. Lal PathLabs
        "THYROCARE.BO",     # Thyrocare Technologies
        "METROPOLIS.BO",    # Metropolis Healthcare
        "FORTIS.BO",        # Fortis Healthcare
        "APOLLOHOSP.BO",    # Apollo Hospitals Enterprise
        "MAXHEALTH.BO",     # Max Healthcare Institute
        "NARAYANA.BO",      # Narayana Hrudayalaya
        "SYNGENE.BO",       # Syngene International
    ],
    
    "Telecom & Media": [
        "BHARTIARTL.BO",    # Bharti Airtel
        "IDEA.BO",          # Vodafone Idea
        "RCOM.BO",          # Reliance Communications
        "ZEEL.BO",          # Zee Entertainment Enterprises
        "SUNTV.BO",         # Sun TV Network
        "TVTODAY.BO",       # TV Today Network
        "JAGRAN.BO",        # Jagran Prakashan
        "DBCORP.BO",        # D.B. Corp
        "NAVNETEDUL.BO",    # Navneet Education
        "APTECH.BO",        # Aptech
        "NIIT.BO",          # NIIT
        "ZENTEC.BO",        # Zen Technologies
        "ROLTA.BO",         # Rolta India
        "ONMOBILE.BO",      # OnMobile Global
        "ROUTE.BO",         # Route Mobile
    ],
    
    "Power & Utilities": [
        "NTPC.BO",          # NTPC
        "POWERGRID.BO",     # Power Grid Corporation of India
        "TATAPOWER.BO",     # Tata Power
        "ADANIPOWER.BO",    # Adani Power
        "JSWENERGY.BO",     # JSW Energy
        "TORNTPOWER.BO",    # Torrent Power
        "CESC.BO",          # CESC
        "NHPC.BO",          # NHPC
        "SJVN.BO",          # SJVN
        "THERMAX.BO",       # Thermax
        "BHEL.BO",          # Bharat Heavy Electricals
        "SIEMENS.BO",       # Siemens
        "ABB.BO",           # ABB India
        "CROMPTON.BO",      # Crompton Greaves Consumer Electricals
        "HAVELLS.BO",       # Havells India
    ],
    
    "Real Estate": [
        "DLF.BO",           # DLF
        "GODREJPROP.BO",    # Godrej Properties
        "OBEROIRLTY.BO",    # Oberoi Realty
        "PRESTIGE.BO",      # Prestige Estates Projects
        "BRIGADE.BO",       # Brigade Enterprises
        "L&TFH.BO",         # L&T Finance Holdings
        "IBREALEST.BO",     # Indiabulls Real Estate
        "UNITECH.BO",       # Unitech
        "ANANTRAJ.BO",      # Anant Raj
        "SOBHA.BO",         # Sobha
        "MAHLIFE.BO",       # Mahindra Lifespace Developers
        "PHOENIXLTD.BO",    # Phoenix Mills
        "SUNTECK.BO",       # Sunteck Realty
        "KOLTEPATIL.BO",    # Kolte-Patil Developers
        "MAHSCOOTER.BO",    # Maharashtra Scooters
    ]
}

# Flatten all BSE stocks into a single list
ALL_BSE_STOCKS = []
for sector, stocks in BSE_STOCKS.items():
    ALL_BSE_STOCKS.extend(stocks)

# Sort alphabetically
ALL_BSE_STOCKS.sort()

def get_bse_stocks_by_sector(sector_name):
    """Get BSE stocks for a specific sector."""
    return BSE_STOCKS.get(sector_name, [])

def get_all_bse_stocks():
    """Get all BSE stocks as a sorted list."""
    return ALL_BSE_STOCKS

def search_bse_stocks(keyword):
    """Search BSE stocks by keyword."""
    keyword = keyword.upper()
    matching_stocks = []
    for stock in ALL_BSE_STOCKS:
        if keyword in stock:
            matching_stocks.append(stock)
    return matching_stocks

if __name__ == "__main__":
    print("📊 BSE Stocks Database")
    print("=" * 50)
    
    for sector, stocks in BSE_STOCKS.items():
        print(f"\n🏢 {sector} ({len(stocks)} stocks):")
        for i, stock in enumerate(stocks, 1):
            print(f"  {i:2d}. {stock}")
    
    print(f"\n📈 Total BSE Stocks: {len(ALL_BSE_STOCKS)}")
    print("\nExample usage:")
    print("- IT Stocks:", get_bse_stocks_by_sector("IT & Software")[:5])
    print("- Search 'TATA':", search_bse_stocks("TATA"))
