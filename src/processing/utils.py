import pandas as pd
import numpy as np
from datetime import datetime
from dateutil.relativedelta import relativedelta

def calculate_age_in_months(birth_date, event_date):
    """
    Calculates age in months given a birth date and event date.
    Returns None if dates are invalid.
    """
    if pd.isna(birth_date) or pd.isna(event_date):
        return None
        
    try:
        # Ensure dates are datetime objects
        if isinstance(birth_date, str):
            birth_date = pd.to_datetime(birth_date)
        if isinstance(event_date, str):
            event_date = pd.to_datetime(event_date)
            
        rd = relativedelta(event_date, birth_date)
        return rd.years * 12 + rd.months
    except Exception as e:
        return None

def normalize_gender(gender_str):
    """
    Normalizes gender string to F or M.
    """
    if pd.isna(gender_str):
        return "Unknown"
    g = str(gender_str).strip().upper()
    if g.startswith('F'):
        return 'F'
    elif g.startswith('M'):
        return 'M'
    return g

def identify_play_type(target_behaviours_str):
    """
    Categorizes the behavior string into counts for aggression, social play, solitary play, and affiliation.
    This is illustrative based on common ethological coding. Will search for keywords.
    Returns dict of counts (either 0 or 1 for this row).
    """
    counts = {
        'aggression': 0,
        'social_play': 0,
        'solitary_play': 0,
        'affiliation': 0
    }
    
    if pd.isna(target_behaviours_str):
        return counts
        
    target = str(target_behaviours_str).lower()
    
    # Simple keyword heuristics for play types (can be adjusted by researchers)
    if any(k in target for k in ['hit', 'kick', 'bite', 'push', 'agress', 'agressão']):
        counts['aggression'] += 1
    elif any(k in target for k in ['social', 'together', 'coop', 'interact', 'brinca com']):
        counts['social_play'] += 1
    elif any(k in target for k in ['solitary', 'alone', 'independent', 'sozinho']):
        counts['solitary_play'] += 1
    elif any(k in target for k in ['hug', 'kiss', 'smile', 'share', 'afil', 'abraço']):
        counts['affiliation'] += 1
        
    return counts
