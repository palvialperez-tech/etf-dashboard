# data_collection/etf_list.py

"""
Lista completa de ETFs para análisis y ranking
Categorías: US Stocks, International, Bonds, Commodities, Sector, Thematic, etc.
"""

COMPLETE_ETF_LIST = [
    # ===== US EQUITY ETFs =====
    # Large Cap
    {'symbol': 'SPY', 'name': 'SPDR S&P 500 ETF Trust', 'provider': 'State Street', 'category': 'Large Cap'},
    {'symbol': 'IVV', 'name': 'iShares Core S&P 500 ETF', 'provider': 'BlackRock', 'category': 'Large Cap'},
    {'symbol': 'VOO', 'name': 'Vanguard S&P 500 ETF', 'provider': 'Vanguard', 'category': 'Large Cap'},
    {'symbol': 'VTI', 'name': 'Vanguard Total Stock Market ETF', 'provider': 'Vanguard', 'category': 'Total Market'},
    {'symbol': 'SCHB', 'name': 'Schwab US Broad Market ETF', 'provider': 'Schwab', 'category': 'Total Market'},
    {'symbol': 'ITOT', 'name': 'iShares Core S&P Total US Stock Market ETF', 'provider': 'BlackRock', 'category': 'Total Market'},
    {'symbol': 'VV', 'name': 'Vanguard Large-Cap ETF', 'provider': 'Vanguard', 'category': 'Large Cap'},
    {'symbol': 'ILCB', 'name': 'iShares Morningstar US Equity ETF', 'provider': 'BlackRock', 'category': 'Large Cap'},
    {'symbol': 'SCHX', 'name': 'Schwab US Large-Cap ETF', 'provider': 'Schwab', 'category': 'Large Cap'},
    {'symbol': 'IWB', 'name': 'iShares Russell 1000 ETF', 'provider': 'BlackRock', 'category': 'Large Cap'},
    
    # Mid Cap
    {'symbol': 'IJH', 'name': 'iShares Core S&P Mid-Cap ETF', 'provider': 'BlackRock', 'category': 'Mid Cap'},
    {'symbol': 'MDY', 'name': 'SPDR S&P Midcap 400 ETF Trust', 'provider': 'State Street', 'category': 'Mid Cap'},
    {'symbol': 'VO', 'name': 'Vanguard Mid-Cap ETF', 'provider': 'Vanguard', 'category': 'Mid Cap'},
    {'symbol': 'SCHM', 'name': 'Schwab US Mid-Cap ETF', 'provider': 'Schwab', 'category': 'Mid Cap'},
    {'symbol': 'IVOO', 'name': 'Vanguard S&P Mid-Cap 400 ETF', 'provider': 'Vanguard', 'category': 'Mid Cap'},
    
    # Small Cap
    {'symbol': 'IWM', 'name': 'iShares Russell 2000 ETF', 'provider': 'BlackRock', 'category': 'Small Cap'},
    {'symbol': 'IJR', 'name': 'iShares Core S&P Small-Cap ETF', 'provider': 'BlackRock', 'category': 'Small Cap'},
    {'symbol': 'VB', 'name': 'Vanguard Small-Cap ETF', 'provider': 'Vanguard', 'category': 'Small Cap'},
    {'symbol': 'SCHA', 'name': 'Schwab US Small-Cap ETF', 'provider': 'Schwab', 'category': 'Small Cap'},
    {'symbol': 'SLY', 'name': 'SPDR S&P 600 Small Cap ETF', 'provider': 'State Street', 'category': 'Small Cap'},
    
    # Growth
    {'symbol': 'VUG', 'name': 'Vanguard Growth ETF', 'provider': 'Vanguard', 'category': 'Large Cap Growth'},
    {'symbol': 'IVW', 'name': 'iShares S&P 500 Growth ETF', 'provider': 'BlackRock', 'category': 'Large Cap Growth'},
    {'symbol': 'SCHG', 'name': 'Schwab US Large-Cap Growth ETF', 'provider': 'Schwab', 'category': 'Large Cap Growth'},
    {'symbol': 'QQQ', 'name': 'Invesco QQQ Trust', 'provider': 'Invesco', 'category': 'Large Cap Growth'},
    {'symbol': 'MGK', 'name': 'Vanguard Mega Cap Growth ETF', 'provider': 'Vanguard', 'category': 'Large Cap Growth'},
    
    # Value
    {'symbol': 'VTV', 'name': 'Vanguard Value ETF', 'provider': 'Vanguard', 'category': 'Large Cap Value'},
    {'symbol': 'IVE', 'name': 'iShares S&P 500 Value ETF', 'provider': 'BlackRock', 'category': 'Large Cap Value'},
    {'symbol': 'SCHV', 'name': 'Schwab US Large-Cap Value ETF', 'provider': 'Schwab', 'category': 'Large Cap Value'},
    {'symbol': 'SPYV', 'name': 'SPDR Portfolio S&P 500 Value ETF', 'provider': 'State Street', 'category': 'Large Cap Value'},
    
    # Dividend
    {'symbol': 'SCHD', 'name': 'Schwab US Dividend Equity ETF', 'provider': 'Schwab', 'category': 'Dividend'},
    {'symbol': 'VYM', 'name': 'Vanguard High Dividend Yield ETF', 'provider': 'Vanguard', 'category': 'Dividend'},
    {'symbol': 'VIG', 'name': 'Vanguard Dividend Appreciation ETF', 'provider': 'Vanguard', 'category': 'Dividend'},
    {'symbol': 'DGRO', 'name': 'iShares Core Dividend Growth ETF', 'provider': 'BlackRock', 'category': 'Dividend'},
    {'symbol': 'DVY', 'name': 'iShares Select Dividend ETF', 'provider': 'BlackRock', 'category': 'Dividend'},
    {'symbol': 'SPHD', 'name': 'Invesco S&P 500 High Dividend Low Volatility ETF', 'provider': 'Invesco', 'category': 'Dividend'},
    
    # ===== INTERNATIONAL EQUITY ETFs =====
    # Developed Markets
    {'symbol': 'EFA', 'name': 'iShares MSCI EAFE ETF', 'provider': 'BlackRock', 'category': 'International Developed'},
    {'symbol': 'VEA', 'name': 'Vanguard FTSE Developed Markets ETF', 'provider': 'Vanguard', 'category': 'International Developed'},
    {'symbol': 'SCHF', 'name': 'Schwab International Equity ETF', 'provider': 'Schwab', 'category': 'International Developed'},
    {'symbol': 'IEFA', 'name': 'iShares Core MSCI EAFE ETF', 'provider': 'BlackRock', 'category': 'International Developed'},
    {'symbol': 'IDEV', 'name': 'iShares Core MSCI International Developed Markets ETF', 'provider': 'BlackRock', 'category': 'International Developed'},
    
    # Emerging Markets
    {'symbol': 'EEM', 'name': 'iShares MSCI Emerging Markets ETF', 'provider': 'BlackRock', 'category': 'Emerging Markets'},
    {'symbol': 'VWO', 'name': 'Vanguard FTSE Emerging Markets ETF', 'provider': 'Vanguard', 'category': 'Emerging Markets'},
    {'symbol': 'IEMG', 'name': 'iShares Core MSCI Emerging Markets ETF', 'provider': 'BlackRock', 'category': 'Emerging Markets'},
    {'symbol': 'SCHE', 'name': 'Schwab Emerging Markets Equity ETF', 'provider': 'Schwab', 'category': 'Emerging Markets'},
    {'symbol': 'SPEM', 'name': 'SPDR Portfolio Emerging Markets ETF', 'provider': 'State Street', 'category': 'Emerging Markets'},
    
    # Europe
    {'symbol': 'VGK', 'name': 'Vanguard FTSE Europe ETF', 'provider': 'Vanguard', 'category': 'Europe'},
    {'symbol': 'IEUR', 'name': 'iShares Core MSCI Europe ETF', 'provider': 'BlackRock', 'category': 'Europe'},
    {'symbol': 'HEDJ', 'name': 'WisdomTree Europe Hedged Equity Fund', 'provider': 'WisdomTree', 'category': 'Europe Hedged'},
    
    # Asia/Pacific
    {'symbol': 'EWJ', 'name': 'iShares MSCI Japan ETF', 'provider': 'BlackRock', 'category': 'Japan'},
    {'symbol': 'VPL', 'name': 'Vanguard FTSE Pacific ETF', 'provider': 'Vanguard', 'category': 'Asia Pacific'},
    {'symbol': 'MCHI', 'name': 'iShares MSCI China ETF', 'provider': 'BlackRock', 'category': 'China'},
    {'symbol': 'FXI', 'name': 'iShares China Large-Cap ETF', 'provider': 'BlackRock', 'category': 'China'},
    {'symbol': 'EWT', 'name': 'iShares MSCI Taiwan ETF', 'provider': 'BlackRock', 'category': 'Taiwan'},
    {'symbol': 'EWY', 'name': 'iShares MSCI South Korea ETF', 'provider': 'BlackRock', 'category': 'South Korea'},
    {'symbol': 'INDA', 'name': 'iShares MSCI India ETF', 'provider': 'BlackRock', 'category': 'India'},
    
    # ===== SECTOR ETFs =====
    # Technology
    {'symbol': 'XLK', 'name': 'Technology Select Sector SPDR Fund', 'provider': 'State Street', 'category': 'Technology'},
    {'symbol': 'VGT', 'name': 'Vanguard Information Technology ETF', 'provider': 'Vanguard', 'category': 'Technology'},
    {'symbol': 'IYW', 'name': 'iShares US Technology ETF', 'provider': 'BlackRock', 'category': 'Technology'},
    {'symbol': 'FTEC', 'name': 'Fidelity MSCI Information Technology Index ETF', 'provider': 'Fidelity', 'category': 'Technology'},
    {'symbol': 'TECL', 'name': 'Direxion Daily Technology Bull 3X Shares', 'provider': 'Direxion', 'category': 'Technology Leveraged'},
    
    # Healthcare
    {'symbol': 'XLV', 'name': 'Health Care Select Sector SPDR Fund', 'provider': 'State Street', 'category': 'Healthcare'},
    {'symbol': 'VHT', 'name': 'Vanguard Health Care ETF', 'provider': 'Vanguard', 'category': 'Healthcare'},
    {'symbol': 'IHF', 'name': 'iShares US Healthcare Providers ETF', 'provider': 'BlackRock', 'category': 'Healthcare'},
    {'symbol': 'IBB', 'name': 'iShares Biotechnology ETF', 'provider': 'BlackRock', 'category': 'Biotechnology'},
    {'symbol': 'XBI', 'name': 'SPDR S&P Biotech ETF', 'provider': 'State Street', 'category': 'Biotechnology'},
    
    # Financials
    {'symbol': 'XLF', 'name': 'Financial Select Sector SPDR Fund', 'provider': 'State Street', 'category': 'Financials'},
    {'symbol': 'VFH', 'name': 'Vanguard Financials ETF', 'provider': 'Vanguard', 'category': 'Financials'},
    {'symbol': 'IYF', 'name': 'iShares US Financials ETF', 'provider': 'BlackRock', 'category': 'Financials'},
    {'symbol': 'KBE', 'name': 'SPDR S&P Bank ETF', 'provider': 'State Street', 'category': 'Banks'},
    {'symbol': 'KRE', 'name': 'SPDR S&P Regional Banking ETF', 'provider': 'State Street', 'category': 'Regional Banks'},
    
    # Energy
    {'symbol': 'XLE', 'name': 'Energy Select Sector SPDR Fund', 'provider': 'State Street', 'category': 'Energy'},
    {'symbol': 'VDE', 'name': 'Vanguard Energy ETF', 'provider': 'Vanguard', 'category': 'Energy'},
    {'symbol': 'IYE', 'name': 'iShares US Energy ETF', 'provider': 'BlackRock', 'category': 'Energy'},
    {'symbol': 'XOP', 'name': 'SPDR S&P Oil & Gas Exploration & Production ETF', 'provider': 'State Street', 'category': 'Oil & Gas'},
    
    # Consumer
    {'symbol': 'XLY', 'name': 'Consumer Discretionary Select Sector SPDR Fund', 'provider': 'State Street', 'category': 'Consumer Discretionary'},
    {'symbol': 'XLP', 'name': 'Consumer Staples Select Sector SPDR Fund', 'provider': 'State Street', 'category': 'Consumer Staples'},
    {'symbol': 'VCR', 'name': 'Vanguard Consumer Discretionary ETF', 'provider': 'Vanguard', 'category': 'Consumer Discretionary'},
    {'symbol': 'VDC', 'name': 'Vanguard Consumer Staples ETF', 'provider': 'Vanguard', 'category': 'Consumer Staples'},
    
    # Industrials
    {'symbol': 'XLI', 'name': 'Industrial Select Sector SPDR Fund', 'provider': 'State Street', 'category': 'Industrials'},
    {'symbol': 'VIS', 'name': 'Vanguard Industrials ETF', 'provider': 'Vanguard', 'category': 'Industrials'},
    
    # Real Estate
    {'symbol': 'XLRE', 'name': 'Real Estate Select Sector SPDR Fund', 'provider': 'State Street', 'category': 'Real Estate'},
    {'symbol': 'VNQ', 'name': 'Vanguard Real Estate ETF', 'provider': 'Vanguard', 'category': 'Real Estate'},
    {'symbol': 'IYR', 'name': 'iShares US Real Estate ETF', 'provider': 'BlackRock', 'category': 'Real Estate'},
    {'symbol': 'SCHH', 'name': 'Schwab US REIT ETF', 'provider': 'Schwab', 'category': 'REIT'},
    
    # Utilities
    {'symbol': 'XLU', 'name': 'Utilities Select Sector SPDR Fund', 'provider': 'State Street', 'category': 'Utilities'},
    {'symbol': 'VPU', 'name': 'Vanguard Utilities ETF', 'provider': 'Vanguard', 'category': 'Utilities'},
    
    # Materials
    {'symbol': 'XLB', 'name': 'Materials Select Sector SPDR Fund', 'provider': 'State Street', 'category': 'Materials'},
    {'symbol': 'VAW', 'name': 'Vanguard Materials ETF', 'provider': 'Vanguard', 'category': 'Materials'},
    
    # Communications
    {'symbol': 'XLC', 'name': 'Communication Services Select Sector SPDR Fund', 'provider': 'State Street', 'category': 'Communications'},
    {'symbol': 'VOX', 'name': 'Vanguard Communication Services ETF', 'provider': 'Vanguard', 'category': 'Communications'},
    
    # ===== BOND ETFs =====
    # Aggregate Bonds
    {'symbol': 'AGG', 'name': 'iShares Core US Aggregate Bond ETF', 'provider': 'BlackRock', 'category': 'Aggregate Bond'},
    {'symbol': 'BND', 'name': 'Vanguard Total Bond Market ETF', 'provider': 'Vanguard', 'category': 'Aggregate Bond'},
    {'symbol': 'SCHZ', 'name': 'Schwab US Aggregate Bond ETF', 'provider': 'Schwab', 'category': 'Aggregate Bond'},
    {'symbol': 'SPAB', 'name': 'SPDR Portfolio Aggregate Bond ETF', 'provider': 'State Street', 'category': 'Aggregate Bond'},
    
    # Treasury
    {'symbol': 'TLT', 'name': 'iShares 20+ Year Treasury Bond ETF', 'provider': 'BlackRock', 'category': 'Long Treasury'},
    {'symbol': 'IEF', 'name': 'iShares 7-10 Year Treasury Bond ETF', 'provider': 'BlackRock', 'category': 'Intermediate Treasury'},
    {'symbol': 'SHY', 'name': 'iShares 1-3 Year Treasury Bond ETF', 'provider': 'BlackRock', 'category': 'Short Treasury'},
    {'symbol': 'GOVT', 'name': 'iShares US Treasury Bond ETF', 'provider': 'BlackRock', 'category': 'Treasury'},
    {'symbol': 'VGIT', 'name': 'Vanguard Intermediate-Term Treasury ETF', 'provider': 'Vanguard', 'category': 'Intermediate Treasury'},
    {'symbol': 'VGLT', 'name': 'Vanguard Long-Term Treasury ETF', 'provider': 'Vanguard', 'category': 'Long Treasury'},
    
    # Corporate
    {'symbol': 'LQD', 'name': 'iShares iBoxx Investment Grade Corporate Bond ETF', 'provider': 'BlackRock', 'category': 'Corporate Bond'},
    {'symbol': 'VCIT', 'name': 'Vanguard Intermediate-Term Corporate Bond ETF', 'provider': 'Vanguard', 'category': 'Corporate Bond'},
    {'symbol': 'VCSH', 'name': 'Vanguard Short-Term Corporate Bond ETF', 'provider': 'Vanguard', 'category': 'Corporate Bond'},
    {'symbol': 'SPIB', 'name': 'SPDR Portfolio Intermediate Term Corporate Bond ETF', 'provider': 'State Street', 'category': 'Corporate Bond'},
    
    # High Yield
    {'symbol': 'HYG', 'name': 'iShares iBoxx High Yield Corporate Bond ETF', 'provider': 'BlackRock', 'category': 'High Yield Bond'},
    {'symbol': 'JNK', 'name': 'SPDR Bloomberg High Yield Bond ETF', 'provider': 'State Street', 'category': 'High Yield Bond'},
    {'symbol': 'USHY', 'name': 'iShares Broad USD High Yield Corporate Bond ETF', 'provider': 'BlackRock', 'category': 'High Yield Bond'},
    {'symbol': 'SHYG', 'name': 'iShares 0-5 Year High Yield Corporate Bond ETF', 'provider': 'BlackRock', 'category': 'Short High Yield'},
    
    # Municipal
    {'symbol': 'MUB', 'name': 'iShares National Muni Bond ETF', 'provider': 'BlackRock', 'category': 'Municipal Bond'},
    {'symbol': 'VTEB', 'name': 'Vanguard Tax-Exempt Bond ETF', 'provider': 'Vanguard', 'category': 'Municipal Bond'},
    {'symbol': 'SUB', 'name': 'iShares Short-Term National Muni Bond ETF', 'provider': 'BlackRock', 'category': 'Short Muni'},
    
    # International Bonds
    {'symbol': 'BNDX', 'name': 'Vanguard Total International Bond ETF', 'provider': 'Vanguard', 'category': 'International Bond'},
    {'symbol': 'IGOV', 'name': 'iShares International Treasury Bond ETF', 'provider': 'BlackRock', 'category': 'International Treasury'},
    {'symbol': 'EMB', 'name': 'iShares JP Morgan USD Emerging Markets Bond ETF', 'provider': 'BlackRock', 'category': 'Emerging Markets Bond'},
    
    # Inflation Protected
    {'symbol': 'TIP', 'name': 'iShares TIPS Bond ETF', 'provider': 'BlackRock', 'category': 'TIPS'},
    {'symbol': 'VTIP', 'name': 'Vanguard Short-Term Inflation-Protected Securities ETF', 'provider': 'Vanguard', 'category': 'TIPS'},
    {'symbol': 'SCHP', 'name': 'Schwab US TIPS ETF', 'provider': 'Schwab', 'category': 'TIPS'},
    
    # ===== COMMODITY ETFs =====
    # Gold
    {'symbol': 'GLD', 'name': 'SPDR Gold Shares', 'provider': 'State Street', 'category': 'Gold'},
    {'symbol': 'IAU', 'name': 'iShares Gold Trust', 'provider': 'BlackRock', 'category': 'Gold'},
    {'symbol': 'SGOL', 'name': 'Aberdeen Standard Physical Gold Shares ETF', 'provider': 'Aberdeen', 'category': 'Gold'},
    
    # Silver
    {'symbol': 'SLV', 'name': 'iShares Silver Trust', 'provider': 'BlackRock', 'category': 'Silver'},
    {'symbol': 'SIVR', 'name': 'Aberdeen Standard Physical Silver Shares ETF', 'provider': 'Aberdeen', 'category': 'Silver'},
    
    # Broad Commodities
    {'symbol': 'DBC', 'name': 'Invesco DB Commodity Index Tracking Fund', 'provider': 'Invesco', 'category': 'Commodity'},
    {'symbol': 'GSG', 'name': 'iShares S&P GSCI Commodity-Indexed Trust', 'provider': 'BlackRock', 'category': 'Commodity'},
    {'symbol': 'PDBC', 'name': 'Invesco Optimum Yield Diversified Commodity Strategy No K-1 ETF', 'provider': 'Invesco', 'category': 'Commodity'},
    
    # Energy Commodities
    {'symbol': 'USO', 'name': 'United States Oil Fund', 'provider': 'USCF', 'category': 'Oil'},
    {'symbol': 'UNG', 'name': 'United States Natural Gas Fund', 'provider': 'USCF', 'category': 'Natural Gas'},
    {'symbol': 'BNO', 'name': 'United States Brent Oil Fund', 'provider': 'USCF', 'category': 'Oil'},
    
    # Agriculture
    {'symbol': 'WEAT', 'name': 'Teucrium Wheat Fund', 'provider': 'Teucrium', 'category': 'Agriculture'},
    {'symbol': 'CORN', 'name': 'Teucrium Corn Fund', 'provider': 'Teucrium', 'category': 'Agriculture'},
    {'symbol': 'SOYB', 'name': 'Teucrium Soybean Fund', 'provider': 'Teucrium', 'category': 'Agriculture'},
    
    # ===== THEMATIC ETFs =====
    # ESG
    {'symbol': 'ESGU', 'name': 'iShares ESG Aware MSCI USA ETF', 'provider': 'BlackRock', 'category': 'ESG'},
    {'symbol': 'VSGX', 'name': 'Vanguard ESG International Stock ETF', 'provider': 'Vanguard', 'category': 'ESG'},
    {'symbol': 'SUSA', 'name': 'iShares MSCI USA ESG Select ETF', 'provider': 'BlackRock', 'category': 'ESG'},
    
    # Robotics & AI
    {'symbol': 'ROBO', 'name': 'Robo Global Robotics and Automation Index ETF', 'provider': 'Robo Global', 'category': 'Robotics'},
    {'symbol': 'AIQ', 'name': 'Global X Artificial Intelligence & Technology ETF', 'provider': 'Global X', 'category': 'AI'},
    {'symbol': 'BOTZ', 'name': 'Global X Robotics & Artificial Intelligence ETF', 'provider': 'Global X', 'category': 'Robotics'},
    
    # Cloud & Cybersecurity
    {'symbol': 'CLOU', 'name': 'Global X Cloud Computing ETF', 'provider': 'Global X', 'category': 'Cloud'},
    {'symbol': 'SKYY', 'name': 'First Trust Cloud Computing ETF', 'provider': 'First Trust', 'category': 'Cloud'},
    {'symbol': 'HACK', 'name': 'ETFMG Prime Cyber Security ETF', 'provider': 'ETFMG', 'category': 'Cybersecurity'},
    {'symbol': 'CIBR', 'name': 'First Trust NASDAQ Cybersecurity ETF', 'provider': 'First Trust', 'category': 'Cybersecurity'},
    
    # Clean Energy
    {'symbol': 'ICLN', 'name': 'iShares Global Clean Energy ETF', 'provider': 'BlackRock', 'category': 'Clean Energy'},
    {'symbol': 'QCLN', 'name': 'First Trust NASDAQ Clean Edge Green Energy Index Fund', 'provider': 'First Trust', 'category': 'Clean Energy'},
    {'symbol': 'TAN', 'name': 'Invesco Solar ETF', 'provider': 'Invesco', 'category': 'Solar'},
    {'symbol': 'FAN', 'name': 'First Trust Global Wind Energy ETF', 'provider': 'First Trust', 'category': 'Wind Energy'},
    
    # Electric Vehicles
    {'symbol': 'LIT', 'name': 'Global X Lithium & Battery Tech ETF', 'provider': 'Global X', 'category': 'Lithium'},
    {'symbol': 'DRIV', 'name': 'Global X Autonomous & Electric Vehicles ETF', 'provider': 'Global X', 'category': 'Electric Vehicles'},
    {'symbol': 'IDRV', 'name': 'iShares Self-Driving EV and Tech ETF', 'provider': 'BlackRock', 'category': 'Electric Vehicles'},
    
    # Genomics & Healthcare Innovation
    {'symbol': 'ARKG', 'name': 'ARK Genomic Revolution ETF', 'provider': 'ARK', 'category': 'Genomics'},
    {'symbol': 'IDNA', 'name': 'iShares Genomics Immunology and Healthcare ETF', 'provider': 'BlackRock', 'category': 'Genomics'},
    {'symbol': 'GNOM', 'name': 'Global X Genomics & Biotechnology ETF', 'provider': 'Global X', 'category': 'Genomics'},
    
    # Fintech
    {'symbol': 'ARKF', 'name': 'ARK Fintech Innovation ETF', 'provider': 'ARK', 'category': 'Fintech'},
    {'symbol': 'IPAY', 'name': 'ETFMG Prime Mobile Payments ETF', 'provider': 'ETFMG', 'category': 'Fintech'},
    {'symbol': 'FINX', 'name': 'Global X FinTech ETF', 'provider': 'Global X', 'category': 'Fintech'},
    
    # Internet
    {'symbol': 'FDN', 'name': 'First Trust Dow Jones Internet Index Fund', 'provider': 'First Trust', 'category': 'Internet'},
    {'symbol': 'PNQI', 'name': 'Invesco NASDAQ Internet ETF', 'provider': 'Invesco', 'category': 'Internet'},
    
    # ===== FACTOR ETFs =====
    # Low Volatility
    {'symbol': 'USMV', 'name': 'iShares MSCI USA Min Vol Factor ETF', 'provider': 'BlackRock', 'category': 'Low Volatility'},
    {'symbol': 'SPLV', 'name': 'Invesco S&P 500 Low Volatility ETF', 'provider': 'Invesco', 'category': 'Low Volatility'},
    
    # Quality
    {'symbol': 'QUAL', 'name': 'iShares MSCI USA Quality Factor ETF', 'provider': 'BlackRock', 'category': 'Quality'},
    {'symbol': 'SPHQ', 'name': 'Invesco S&P 500 Quality ETF', 'provider': 'Invesco', 'category': 'Quality'},
    
    # Momentum
    {'symbol': 'MTUM', 'name': 'iShares MSCI USA Momentum Factor ETF', 'provider': 'BlackRock', 'category': 'Momentum'},
    
    # Value
    {'symbol': 'VLUE', 'name': 'iShares MSCI USA Value Factor ETF', 'provider': 'BlackRock', 'category': 'Value Factor'},
    
    # Size
    {'symbol': 'SIZE', 'name': 'iShares MSCI USA Size Factor ETF', 'provider': 'BlackRock', 'category': 'Size Factor'},
    
    # Multi-Factor
    {'symbol': 'LRGF', 'name': 'iShares US Equity Factor ETF', 'provider': 'BlackRock', 'category': 'Multi-Factor'},
]

# Función para obtener la lista completa
def get_all_etfs():
    """Return the complete list of ETFs"""
    return COMPLETE_ETF_LIST

# Función para obtener ETFs por categoría
def get_etfs_by_category(category):
    """Return ETFs filtered by category"""
    return [etf for etf in COMPLETE_ETF_LIST if etf['category'] == category]

# Función para obtener todas las categorías únicas
def get_all_categories():
    """Return all unique categories"""
    categories = set()
    for etf in COMPLETE_ETF_LIST:
        categories.add(etf['category'])
    return sorted(list(categories))

# Función para obtener estadísticas de la lista
def get_etf_statistics():
    """Return statistics about the ETF list"""
    providers = {}
    categories = {}
    
    for etf in COMPLETE_ETF_LIST:
        # Count providers
        provider = etf['provider']
        providers[provider] = providers.get(provider, 0) + 1
        
        # Count categories
        category = etf['category']
        categories[category] = categories.get(category, 0) + 1
    
    return {
        'total_etfs': len(COMPLETE_ETF_LIST),
        'providers': providers,
        'categories': categories,
        'unique_categories': len(categories)
    }

if __name__ == "__main__":
    # Test
    stats = get_etf_statistics()
    print(f"Total ETFs: {stats['total_etfs']}")
    print(f"Unique Categories: {stats['unique_categories']}")
    print("\nTop Providers:")
    for provider, count in sorted(stats['providers'].items(), key=lambda x: x[1], reverse=True)[:10]:
        print(f"  {provider}: {count}")