import pandas as pd
import numpy as np
from .utils import calculate_age_in_months, normalize_gender, identify_play_type


# ---------------------------------------------------------------------------
# Column-mapping helpers
# The real columns in the uploaded Excel files may differ in capitalisation,
# spacing, or wording from what we expect.  These functions build a flexible
# mapping from "canonical" names to whichever column actually exists.
# ---------------------------------------------------------------------------

def _find_col(df_cols, candidates, label):
    """
    Return the first element of `candidates` found in `df_cols` (case-insensitive,
    leading/trailing whitespace ignored).  Raises ValueError if nothing matches.
    """
    normalised = {c.strip().lower(): c for c in df_cols}
    for cand in candidates:
        key = cand.strip().lower()
        if key in normalised:
            return normalised[key]
    raise ValueError(
        f"Cannot find '{label}' column.  "
        f"Tried {candidates}.  "
        f"Available columns: {list(df_cols)}"
    )


# Candidate synonyms for each logical column we need
_DETAILED_CANDIDATES = {
    'date':              ['date', 'data', 'Date', 'Data'],
    'actor':             ['actor', 'Actor', 'acteur', 'Acteur', 'executor', 'Executor'],
    'receiver':          ['receiver', 'Receiver', 'recetora', 'Recetora', 'recipient'],
    'target_behaviours': ['target behaviours', 'target behavior', 'target_behaviours',
                          'behaviours', 'behavior', 'Behaviour', 'comportamento'],
    'duration':          ['Duration', 'duration', 'Duração', 'duracao', 'time'],
    'dyad':              ['dyad', 'Dyad', 'pair', 'díade'],
}

_META_CANDIDATES = {
    'code':     ['Code', 'code', 'Código', 'codigo', 'ID', 'id', 'Nº', 'N'],
    'gender':   ['Gender', 'gender', 'Género', 'genero', 'sex', 'Sex', 'Sexo'],
    'birthdate':['Data de nascimento', 'birthdate', 'birth date', 'date of birth',
                 'dob', 'DOB', 'nascimento'],
}


def generate_daily_diary(detailed_path, metadata_path, country, group, output_path):
    # -----------------------------------------------------------------
    # 1. Load data
    # -----------------------------------------------------------------
    try:
        detailed_df = pd.read_excel(detailed_path)
        meta_df = pd.read_excel(metadata_path)
    except Exception as e:
        raise ValueError(f"Error reading Excel files: {e}")

    # -----------------------------------------------------------------
    # 2. Discover column names flexibly
    # -----------------------------------------------------------------
    # -- Metadata --
    col_code     = _find_col(meta_df.columns, _META_CANDIDATES['code'],      'Code/ID')
    col_gender   = _find_col(meta_df.columns, _META_CANDIDATES['gender'],    'Gender/Sex')
    col_birth    = _find_col(meta_df.columns, _META_CANDIDATES['birthdate'], 'Birth date')

    # Build demographic lookups
    meta_df['_code_key'] = meta_df[col_code].astype(str).str.strip().str.upper()
    gender_lookup = (
        meta_df.set_index('_code_key')[col_gender]
               .apply(normalize_gender)
               .to_dict()
    )
    birth_lookup  = meta_df.set_index('_code_key')[col_birth].to_dict()

    # -- Detailed --
    col_date      = _find_col(detailed_df.columns, _DETAILED_CANDIDATES['date'],             'Date')
    col_actor     = _find_col(detailed_df.columns, _DETAILED_CANDIDATES['actor'],            'Actor')
    col_receiver  = _find_col(detailed_df.columns, _DETAILED_CANDIDATES['receiver'],         'Receiver')
    col_behaviour = _find_col(detailed_df.columns, _DETAILED_CANDIDATES['target_behaviours'],'Target behaviours')
    # Duration is optional
    col_duration  = None
    try:
        col_duration = _find_col(detailed_df.columns, _DETAILED_CANDIDATES['duration'], 'Duration')
    except ValueError:
        pass  # will default to NaN

    # Optional dyad column (we can also compute it)
    col_dyad = None
    try:
        col_dyad = _find_col(detailed_df.columns, _DETAILED_CANDIDATES['dyad'], 'Dyad')
    except ValueError:
        pass

    # -----------------------------------------------------------------
    # 3. Process rows
    # -----------------------------------------------------------------
    records = []

    for _, row in detailed_df.iterrows():
        date_val = row[col_date]
        actor    = str(row[col_actor]).strip().upper()   if pd.notna(row[col_actor])    else None
        receiver = str(row[col_receiver]).strip().upper() if pd.notna(row[col_receiver]) else None

        # Skip rows with no participant information
        if not actor or not receiver or actor == 'NAN' or receiver == 'NAN':
            continue

        target_behaviours = row[col_behaviour] if pd.notna(row[col_behaviour]) else ''
        play_counts = identify_play_type(target_behaviours)

        # Dyad: prefer existing column, otherwise build it
        if col_dyad and pd.notna(row[col_dyad]):
            dyad = str(row[col_dyad]).strip()
        else:
            dyad = f"{actor}-{receiver}"

        # Demographics
        actor_sex      = gender_lookup.get(actor, "Unknown")
        receiver_sex   = gender_lookup.get(receiver, "Unknown")
        actor_birth    = birth_lookup.get(actor)
        actor_age      = calculate_age_in_months(actor_birth, date_val)
        receiver_birth = birth_lookup.get(receiver)
        receiver_age   = calculate_age_in_months(receiver_birth, date_val)

        # Duration
        observation_mins = row[col_duration] if col_duration else np.nan

        records.append({
            'date':                  date_val,
            'actor':                 actor,
            'receiver':              receiver,
            'dyad':                  dyad,
            'actor sex':             actor_sex,
            'receiver sex':          receiver_sex,
            'actor age (months)':    actor_age,
            'receiver age (months)': receiver_age,
            'kinship':               '',
            'observation minutes':   observation_mins,
            'aggression counts':     play_counts['aggression'],
            'social play counts':    play_counts['social_play'],
            'solitary play counts':  play_counts['solitary_play'],
            'affiliation behaviours':play_counts['affiliation'],
            'country':               country,
            'group':                 group,
        })

    if not records:
        raise ValueError(
            "No valid interactions found in the detailed file.  "
            "Please check that 'actor' and 'receiver' columns contain data."
        )

    # -----------------------------------------------------------------
    # 4. Aggregate by date + dyad
    # -----------------------------------------------------------------
    out_df = pd.DataFrame(records)
    out_df['observation minutes'] = pd.to_numeric(
        out_df['observation minutes'], errors='coerce'
    ).fillna(0)

    aggregated = out_df.groupby(
        ['date', 'actor', 'receiver', 'dyad',
         'actor sex', 'receiver sex',
         'actor age (months)', 'receiver age (months)',
         'kinship', 'country', 'group'],
        dropna=False
    ).agg({
        'observation minutes':    'sum',
        'aggression counts':      'sum',
        'social play counts':     'sum',
        'solitary play counts':   'sum',
        'affiliation behaviours': 'sum',
    }).reset_index()

    # -----------------------------------------------------------------
    # 5. Save
    # -----------------------------------------------------------------
    aggregated.to_excel(output_path, index=False)
    return output_path
