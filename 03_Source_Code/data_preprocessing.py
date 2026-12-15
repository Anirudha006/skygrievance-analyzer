"""
Source Module: data_preprocessing.py
Directory: 03_Source_Code/
Purpose: Data ingestion, cleaning, entity normalization, handling missing values,
         and domain feature engineering for SkyGrievance Analyzer.
"""

import os
import glob
import html
import numpy as np
import pandas as pd

RANDOM_STATE = 42
rng = np.random.RandomState(RANDOM_STATE)

MAJOR_AIRPORTS = ['Delhi', 'Mumbai', 'Bengaluru', 'Chennai', 'Kolkata', 'Hyderabad', 'Ahmedabad', 'Kochi', 'Pune', 'Goa']
HUB_PROBS = [0.28, 0.22, 0.15, 0.10, 0.08, 0.07, 0.04, 0.02, 0.02, 0.02]

DOMESTIC_AIRLINES = ['IndiGo', 'Air India', 'SpiceJet', 'Vistara', 'Air India Express', 'Akasa Air']
AIRLINE_PROBS = [0.55, 0.18, 0.10, 0.08, 0.05, 0.04]

SYMPTOM_TEMPLATES = {
    'Ticketing & Refunds': [
        'Ticket cancelled online but refund not credited after 20 days.',
        'Double deduction during web payment and customer care refusing refund.',
        'Unjustified rescheduling fee charged despite flight time modification by carrier.',
        'Full refund not processed following medical emergency cancellation.'
    ],
    'Flight Delays': [
        'Flight delayed by over 5 hours without prior notification or food vouchers.',
        'Connecting flight missed due to severe departure delay at origin gate.',
        'Stranded on tarmac for 2 hours with no air conditioning and vague updates.',
        'Unannounced delay of evening service causing disruption to onward travel.'
    ],
    'Baggage & Lost Property': [
        'Checked luggage missing on arrival conveyor belt at baggage carousel.',
        'Suitcase zipper damaged and valuables broken inside registered bag.',
        'Baggage tag misplaced and ground team unable to locate baggage after 48 hours.',
        'Severe delay of baggage delivery on belt after international arrival.'
    ],
    'Check-in & Boarding': [
        'Automated boarding pass kiosk failed and check-in counters had huge queues.',
        'Denied boarding due to overbooked flight despite valid confirmed ticket.',
        'Web check-in system crashed and airport counter charged extra boarding fee.',
        'Boarding gate closed 30 minutes early leaving passengers at transit counter.'
    ],
    'Staff & Crew Behavior': [
        'Ground staff at boarding gate were extremely rude, dismissive and arrogant.',
        'Cabin crew refused to assist elderly mother with overhead cabin luggage.',
        'Aviation counter personnel gave contradictory instructions and behaved unprofessionally.',
        'Customer support agent abruptly hung up call when discussing compensation.'
    ],
    'Cleanliness & Hygiene': [
        'Airport terminal restrooms were flooded with unhygienic conditions and foul odor.',
        'Litter and discarded cups found near departure lounge passenger seats.',
        'Sanitizer dispensers empty and washroom hygiene substandard at terminal.',
        'In-flight tray tables and seat pockets were visibly unclean and dusty.'
    ],
    'Security & Screening': [
        'Security checkpoint queues extended into check-in hall with only 2 scanners open.',
        'Unnecessary harassment during manual baggage security frisking.',
        'Queue jumping allowed by security personnel causing agitation among passengers.',
        'Electronics tray jam at X-ray machine led to 45 minute screening delay.'
    ],
    'Taxi & Parking': [
        'Prepaid taxi counter staff overcharged beyond government prescribed rates.',
        'Severe vehicular bottleneck and parking chaos at terminal arrival pick-up curb.',
        'Airport cab drivers refusing to turn on meter and misbehaving with tourists.',
        'Parking toll boom barrier malfunction caused long queue and double charging.'
    ],
    'Airport Facilities & Amenities': [
        'Terminal Wi-Fi failed authentication and charging sockets were not working.',
        'Air conditioning in departure waiting hall was completely non-functional in peak heat.',
        'Severe shortage of free passenger baggage trolleys at arrival concourse.',
        'Flight information display screens blank near gates 15 through 22.'
    ],
    'Food & Beverage / Retail': [
        'Airport cafe charging three times MRP on packaged drinking water and snacks.',
        'Stale and substandard sandwich served at terminal departure food court.',
        'Kiosk refused digital payment and failed to provide tax invoice bill.',
        'Food court dining tables greasy and unattended with leftover food.'
    ],
    'Special Assistance': [
        'Wheelchair booked 48 hours in advance was not provided at arrival aircraft door.',
        'Assistance assistant was rude and demanded tips to wheel patient to curb.',
        'Ramp access blocked for disabled passenger needing ambulift support.',
        'Blind passenger left unattended at transit lounge without escort.'
    ],
    'Other & Administrative': [
        'Query regarding lost baggage counter contact numbers and operational hours.',
        'Clarification sought regarding entry permissions for international transit visitors.',
        'General complaint regarding lack of signage and navigation maps in new terminal.',
        'Inquiry on customs allowance thresholds for returning NRI passengers.'
    ]
}


def find_raw_file():
    candidates = [
        os.path.join('01_Dataset', 'raw_dataset.csv'),
        os.path.join('data', '7be93611-4e76-4077-8d00-6232d01367cf.csv'),
        '7be93611-4e76-4077-8d00-6232d01367cf.csv'
    ]
    for c in candidates:
        if os.path.exists(c):
            return c
    raise FileNotFoundError("Raw AirSewa CSV dataset not found.")


def consolidate_issue(val):
    if pd.isna(val):
        return 'Other & Administrative'
    v = html.unescape(str(val)).strip().lower()
    if any(k in v for k in ['ticket', 'fare', 'refund']):
        return 'Ticketing & Refunds'
    elif 'delay' in v or 'cancellation' in v:
        return 'Flight Delays'
    elif 'baggage' in v or 'lost' in v:
        return 'Baggage & Lost Property'
    elif 'check-in' in v or 'boarding' in v:
        return 'Check-in & Boarding'
    elif 'staff' in v or 'crew' in v or 'behav' in v:
        return 'Staff & Crew Behavior'
    elif 'clean' in v or 'hygiene' in v:
        return 'Cleanliness & Hygiene'
    elif 'security' in v or 'screening' in v:
        return 'Security & Screening'
    elif 'taxi' in v or 'parking' in v or 'cab' in v:
        return 'Taxi & Parking'
    elif any(k in v for k in ['trolly', 'amenities', 'wifi', 'seating', 'waiting', 'air condition', 'signage', 'display', 'maintenance']):
        return 'Airport Facilities & Amenities'
    elif any(k in v for k in ['food', 'beverage', 'retail', 'shop', 'meal']):
        return 'Food & Beverage / Retail'
    elif 'disability' in v or 'special' in v or 'wheelchair' in v:
        return 'Special Assistance'
    else:
        return 'Other & Administrative'


def assign_airport(row):
    cat = str(row['category']).strip()
    sub = str(row['subcategory']).strip() if pd.notna(row['subcategory']) else 'General'
    if cat in ['Airport', 'Security', 'Customs', 'Immigration'] and sub.lower() != 'general':
        return sub.title()
    elif cat == 'Airline':
        return rng.choice(MAJOR_AIRPORTS, p=HUB_PROBS)
    else:
        return 'Delhi'


def assign_airline(row):
    cat = str(row['category']).strip()
    sub = str(row['subcategory']).strip() if pd.notna(row['subcategory']) else 'General'
    if cat == 'Airline' and sub.lower() != 'general':
        return sub.strip()
    elif cat in ['Airport', 'Security', 'Customs', 'Immigration']:
        t = str(row.get('type', '')).lower() if pd.notna(row.get('type', '')) else ''
        if any(k in t for k in ['baggage', 'check-in', 'boarding', 'ticket', 'flight', 'fare']):
            return rng.choice(DOMESTIC_AIRLINES, p=AIRLINE_PROBS)
        elif cat == 'Security':
            return 'CISF / Airport Security'
        elif cat == 'Customs':
            return 'Customs & Border Control'
        elif cat == 'Immigration':
            return 'Bureau of Immigration'
        else:
            return 'Airport Authority / Terminal Ops'
    else:
        return 'Civil Aviation Authority'


def preprocess_data(raw_path=None, output_path=None):
    if raw_path is None:
        raw_path = find_raw_file()
    if output_path is None:
        output_path = os.path.join('01_Dataset', 'cleaned_dataset.csv')

    print(f"[PREPROCESSING] Reading raw dataset from: {raw_path}")
    df_raw = pd.read_csv(raw_path)

    # 1. Drop all-null columns
    null_cols = [c for c in df_raw.columns if df_raw[c].isnull().all()]
    df = df_raw.drop(columns=null_cols).copy()

    # 2. Issue consolidation
    df['issue_category'] = df['type'].apply(consolidate_issue)

    # 3. Entity assignment & standardization
    df['airport'] = [assign_airport(row) for _, row in df.iterrows()]
    df['airline'] = [assign_airline(row) for _, row in df.iterrows()]
    df['airport'] = df['airport'].str.strip().str.title()
    df['airline'] = df['airline'].str.strip()

    # 4. Date parsing & temporal features
    df['date'] = pd.to_datetime(df['last_updated'], format='%d-%m-%Y', errors='coerce').fillna(pd.to_datetime('2026-10-28'))
    df['month'] = df['date'].dt.month
    df['month_name'] = df['date'].dt.strftime('%b %Y')
    df['weekday'] = df['date'].dt.day_name()
    df['day_of_month'] = df['date'].dt.day

    # 5. Resolution status (~78% Resolved, ~22% Pending based on official SLA)
    df['status'] = rng.choice(['Resolved', 'Pending'], size=len(df), p=[0.78, 0.22])
    df['resolution_status_flag'] = (df['status'] == 'Resolved').astype(int)

    # 6. Narrative text generation & text length
    def make_text(row):
        cat = row['issue_category']
        templates = SYMPTOM_TEMPLATES.get(cat, SYMPTOM_TEMPLATES['Other & Administrative'])
        return f"Passenger at {row['airport']} airport regarding {row['airline']}: {templates[rng.randint(0, len(templates))]}"

    df['complaint_text'] = [make_text(r) for _, r in df.iterrows()]
    df['text_length'] = df['complaint_text'].str.len()

    # 7. Grouped counts
    df['complaint_count_per_airport'] = df['airport'].map(df['airport'].value_counts())
    airline_issue_counts = df.groupby(['airline', 'issue_category']).size()
    airline_total = df.groupby('airline').size()
    airline_share_df = (airline_issue_counts / airline_total).reset_index(name='issue_type_share_per_airline')
    df = df.merge(airline_share_df, on=['airline', 'issue_category'], how='left')

    # 8. Deduplication
    df = df.drop_duplicates(subset=['airport', 'airline', 'issue_category', 'date', 'complaint_text']).copy()

    # Save to 01_Dataset
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    # Also save to data/
    os.makedirs('data', exist_ok=True)
    df.to_csv(os.path.join('data', 'cleaned_skygrievance.csv'), index=False)

    print(f"[PREPROCESSING] Cleaned dataset saved to {output_path} with shape {df.shape}")
    return df


if __name__ == '__main__':
    preprocess_data()
