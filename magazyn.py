import random
import pandas as pd

def generuj_towary(seed=42) -> pd.DataFrame:
    """
    Generuje początkową listę 6-8 towarów (wariant: Elektronika użytkowa)
    z losowymi stanami początkowymi przy użyciu określonego ziarna (seed).
    """
    # Dobrane przykładowe nazwy towarów (8 pozycji)
    artykuly = [
        "Smartfon XYZ", "Laptop Pro 15", "Słuchawki Bezprzewodowe",
        "Mysz Komputerowa", "Klawiatura Mechaniczna", "Monitor 27 cali",
        "Powerbank 20000mAh", "Ładowarka USB-C"
    ]
    
    rng = random.Random(seed)
    stany = [rng.randint(5, 30) for _ in artykuly]
    
    # Tworzenie DataFrame z wymaganymi kolumnami
    df = pd.DataFrame({
        "nazwa": artykuly,
        "liczba": stany
    })
    return df

def przyjecie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    """
    Zwiększa stan istniejącego towaru lub dopisuje nowy towar.
    Zwraca nowy DataFrame (pracuje na kopii).
    """
    df_copy = df.copy()
    nazwa_strip = nazwa.strip()
    
    # Sprawdzenie czy towar już istnieje w magazynie (ignorujać wielkość liter)
    maska = df_copy["nazwa"].str.lower() == nazwa_strip.lower()
    
    if maska.any():
        # Aktualizacja stanu istniejącego towaru
        idx = df_copy[maska].index[0]
        df_copy.loc[idx, "liczba"] += n
    else:
        # Dopisanie nowego towaru przez pd.concat (nigdy df.loc[len(df)])
        nowy_wiersz = pd.DataFrame([{"nazwa": nazwa_strip, "liczba": n}])
        df_copy = pd.concat([df_copy, nowy_wiersz], ignore_index=True)
        
    return df_copy
