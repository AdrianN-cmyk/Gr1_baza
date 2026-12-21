def wydanie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    """
    Zmniejsza stan magazynowy towaru. 
    Zgłasza ValueError, jeśli towaru nie ma lub stan byłby ujemny.
    Zwraca nowy DataFrame (pracuje na kopii).
    """
    df_copy = df.copy()
    nazwa_strip = nazwa.strip()
    
    maska = df_copy["nazwa"].str.lower() == nazwa_strip.lower()
    
    if not maska.any():
        raise ValueError(f"Błąd: Towar '{nazwa_strip}' nie istnieje w magazynie!")
        
    idx = df_copy[maska].index[0]
    stan_aktualny = df_copy.loc[idx, "liczba"]
    
    if stan_aktualny < n:
        raise ValueError(f"Błąd: Niewystarczająca ilość towaru '{df_copy.loc[idx, 'nazwa']}'. Dostępne: {stan_aktualny}, żądane: {n}.")
        
    # Aktualizacja stanu - przy stanie 0 towar również zostaje w tabeli
    df_copy.loc[idx, "liczba"] -= n
    return df_copy
