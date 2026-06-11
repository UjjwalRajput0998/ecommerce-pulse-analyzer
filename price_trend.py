import pandas as pd

def get_price_trends(df):
    df = df.copy()
    
    # price column find karo
    price_col = None
    for col in ['discounted_price', 'actual_price', 'price', 'selling_price']:
        if col in df.columns:
            price_col = col
            break
    
    if price_col is None:
        return pd.DataFrame({'index': [], 'discounted_price': []})
    
    # Clean price column - remove ₹ and commas
    df[price_col] = df[price_col].astype(str)
    df[price_col] = df[price_col].str.replace('₹', '', regex=False)
    df[price_col] = df[price_col].str.replace(',', '', regex=False)
    df[price_col] = pd.to_numeric(df[price_col], errors='coerce')
    df = df.dropna(subset=[price_col])
    
    # Reset index
    df = df.reset_index(drop=True)
    df['index'] = df.index
    df['discounted_price'] = df[price_col]
    
    return df[['index', 'discounted_price']]