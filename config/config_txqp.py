"""
Texas QSO Party - Specific Configuration
Application logic and contest rules (NOT secrets/credentials)

This file must be at config_txqp.py for TXQP

NOTE: set up for Windows dev and deployment
"""
import os
from datetime import datetime
from pathlib import Path

# contest times
CONTEST_TIMES = [
        {'start': datetime(2026, 9, 19, 14, 0, 0),
         'end': datetime(2026, 9, 20, 2, 0, 0)},
        {'start': datetime(2026, 9, 20, 14, 0, 0),
                 'end': datetime(2026, 9, 21, 2, 0, 0)} 
    ]

# Load environment variables from .env file (for local development)
# In production (Fly.io), environment variables are already set
try:
    from dotenv import load_dotenv
    # Find .env file in parent directory
    env_path = Path(__file__).parent.parent / '.env'
    if env_path.exists():
        load_dotenv(env_path)
except ImportError:
    # dotenv not installed (production), that's OK
    pass

''' From the rules at https://www.txqp.net/?page_id=23
    # Texas – Fixed Station
    TX SO LP — 'TSL': 'Single Operator Mixed Mode (150 watts power limit)',
    TX SO HP — 'TSH':  'Single Operator Mixed Mode High-Power (>150 watts power)',
    TX MO LP — 'TML':  'Multi Operators (150 watts power limit)',
    TX MO HP — 'TMH':  'Multi Operators High-Power (>150 watts power)',
    TX QRP SO — 'TQS':  'QRP Single Operator (10 watts or less phone and 5 watts or less CW and other modes)',
    TX CWO SO LP — 'TCAL':  'CW Only Single Operator (150 watts power limit)',
    TX CWO SO HP — 'TCSH':  'CW Only Single Operator High-Power (>150 watts power)',
    TX PHO SO LP — 'TPSL':  'Phone Only Single Operator (150 watts power limit)',
    TX PHO SO HP — 'TPSH':  'Phone Only Single Operator High-Power (>150 watts power)',
    
    # Texas – Mobile Stations
    TXM SO — 'TMS':  'Texas Mobile Single Operator Mixed Mode–may be assisted (no contest power limit)',
    TXM MO — 'TMM':  'Texas Mobile Multi Operators (no contest power limit)',
    TXM SO CWO — 'TSC':  'Texas Mobile CW Only Single Operator–may be assisted (no contest power limit)',
    TXM SO PHO — 'TSP':  'Texas Mobile Phone Only Single Operator–may be assisted (no contest power limit)',
    # Note: The spirit of the mobile category is for vehicle-based *or* non-permanent stations who work from multiple counties during the event.',

    # Non-Texas Stations
    NTX SO — 'NS':  'Single Operator Mixed Mode (no contest power limits)',
    NTX SO QRP — 'NSQ':  'QRP Single Operator (10 watts or less phone and 5 watts or less CW and other modes)',
    NTX SO CWO — 'NSC':  'CW Only Single Operator (no contest power limits)',
    NTX SO PHO — 'NSP':  'Phone Only Single Operator (no contest power limits)',
    DX Stations
    DX SO — 'DS':  'Single Operator Mixed (no contest power limits)',
}
'''
'''
['C', 'DS', 'NS', 'NSC', 'NSP', 'NSQ', 'TCSH', 'TCSL', 'TMH', 'TML', 'TMS', 'TMSC', 'TMSP', 'TPSH', 'TPSL', 'TQS', 'TSH', 'TSL']
'''

TX = ['TSL', 'TSH', 'TML', 'TMH', 'TQS', ]
NTX = []
TXM = []
# ============================================================================
# FINAL REPORT TEXT
# ============================================================================

FINAL_REPORT_TXT = """
Congratulations to all participants in the Texas QSO Party!<br/><br/>The Texas DX Society is proud to present the final results.<br/>
Thank you for your participation and we look forward to seeing you next year!<br/><br/>73,<br/>Texas DX Society<br/><br/><br/>In the tables Score is the score including the total bonus points which is the sum of the following two types of bonus points available in the TXQP whereas w/o Bonus is the score before applying the bonus points.<br/><br/>Mobile Tracking Bonus (MTB):  For any station, fixed or mobile, a bonus of 500 points is awarded for each group of five different counties that the station has a QSO with a given mobile.<br/><br/>Mobile County Activation Bonus (CAB): Each county from which a mobile makes five or more contacts earns the mobile a bonus of 1000 points. This bonus is only available to mobile operators.<br/><br/>
"""
STATISTICS_TEXT_FINAL_REPORT = {
    # LOGS
    'title_logs': 'LOGS',
    'total_logs': 'Total Number of Logs Received',
    'rejected_logs': 'Number of Logs Rejected',
    # Sources of Logs
    'title_log_sources': 'Sources of Logs',
    'us_logs': 'US Non-Texas',
    'cdn_logs': 'Canada',
    'tx_fixed_logs': 'Texas Fixed Logs',
    'tx_mobile_logs': 'Texax Mobile Logs',
    'dx_logs': 'Outside North America',
    'unclassed_logs': 'Unclassified Logs',
    # QSOS
    'title_qsos': 'QSOS',
    'total_qsos': 'Total Number of QSOs',
    'scored_qsos': 'Number of Scored QSOs',
    'uniques': 'Number of Unique QSOs',
    # QSOS BY MODE
    'title_mode': "QSOs by Mode",
    'scored_mode': 'QSO Count for Mode',
    'qsos_by_mode': 'QSOs by Mode',
    # QSOS BY bAND
    'title_band': "QSOs by Band",
    'scored_band': 'QSO Count for Band',
    'qsos_by_band': "QSOs by Band",
    # QSOS BY HOUR
    'title_hour': 'QSOs by Hour',
    'scored_hour': 'QSO Count for hour',
    'qsos_by_hour': 'QSOs by Hour',
    # Counts of QSOS BY DESTINATION
    'title_dest': 'QSO Counts From TX to Destination',
    'with_receiver': 'Total Counted With a Receiver',
    'qsos_all_to_tx': 'Number With Texas',
    'qsos_tx_to_tx': 'Number With Texas',
    'qsos_tx_to_us': 'Number With US Non Texas',
    'qsos_tx_to_canada': 'Number With Canada',
    'qsos_tx_to_dx': 'Number With Non North America',
    # QSO ERRORS
    'title_qso_issues': 'QSO Issues',
    'duplicate_qsos': 'Numbre of Duplicate QSOs',
    'nils': 'Number of NILs',
    'busteds': 'Number of Busteds',
    'other_invalid_qsos': 'Number Invalidated for Other Reasons',
    'multi_county_exchanges': 'Number of Exchanges With Multiple Counties',
    'num_bad_exchanges': 'Number of Bad Exchanges',
    # checks
    'checks_title': 'Sums to Check the Previous Values',
    'uncategorized_logs': 'Number of Uncategorized Logs',
    'invalidated_qsos': 'Number of QSOs Invalidated',
    'with_receiver': 'Number of QSOs With a Receiver',
    'num_states_worked': 'Number of Non-TX States Worked',
    'num_provinces_worked': 'Number of Provinces Worked',
    'num_dx_worked': 'Number of Non North America Worked',
    'num_counties_activated': 'Number of Counties Activated - Non-Mobile',
    'num_counties_activated_mobile': 'Number of Counties Activated - Mobile',
    # lists
    'title_counties': 'Areas Activated and Worked',
    'bad_exchanges': 'Invalid Exchanges',
    'mobile_activation_counts': 'Number Mobile Activations by County',
    'worked_counties_mobile': 'Number Mobiles Worked By County',
    'counties_activated': 'Counties Activated',
    'counties_worked': 'List Counties Worked by Any Station',
    'states_worked': 'List of Non-TX States Worked',
    'provinces_worked': 'List of Provinces Worked',
    'dx_worked': 'List of Non North America Worked',
        }

'''
Tables:
    # logs by category (include percent in all counts)
    # logs by band
    # logs by mode
    # logs by destination
    # logs per hour FOR EACH OP?

'''
STATISTICS_TEXT = {
    # LOGS
    'title_logs': 'LOGS',
    'total_logs': 'Total Number of Logs Received',
    'rejected_logs': 'Number of Logs Rejected',
    # Sources of Logs
    'title_log_sources': 'Sources of Logs',
    'us_logs': 'US Non-Texas',
    'cdn_logs': 'Canada',
    'tx_fixed_logs': 'Texas Fixed Logs',
    'tx_mobile_logs': 'Texax Mobile Logs',
    'dx_logs': 'Outside North America',
    'unclassed_logs': 'Unclassified Logs',
    # QSOS
    'title_qsos': 'QSOS',
    'total_qsos': 'Total Number of QSOs',
    'scored_qsos': 'Number of Scored QSOs',
    'uniques': 'Number of Unique QSOs',
    # QSOS BY MODE
    'title_mode': "QSOs by Mode",
    'scored_mode': 'QSO Count for Mode',
    'qsos_by_mode': 'QSOs by Mode',
    # QSOS BY bAND
    'title_band': "QSOs by Band",
    'scored_band': 'QSO Count for Band',
    'qsos_by_band': "QSOs by Band",
    # QSOS BY HOUR
    'title_hour': 'QSOs by Hour',
    'scored_hour': 'QSO Count for hour',
    'qsos_by_hour': 'QSOs by Hour',
    # Counts of QSOS BY DESTINATION
    'title_dest': 'QSO Counts From TX to Destination',
    'with_receiver': 'Total Counted With a Receiver',
    'qsos_all_to_tx': 'Number With Texas',
    'qsos_tx_to_tx': 'Number With Texas',
    'qsos_tx_to_us': 'Number With US Non Texas',
    'qsos_tx_to_canada': 'Number With Canada',
    'qsos_tx_to_dx': 'Number With Non North America',
    # QSO ERRORS
    'title_qso_issues': 'QSO Issues',
    'duplicate_qsos': 'Numbre of Duplicate QSOs',
    'nils': 'Number of NILs',
    'busteds': 'Number of Busteds',
    'other_invalid_qsos': 'Number Invalidated for Other Reasons',
    'multi_county_exchanges': 'Number of Exchanges With Multiple Counties',
    'num_bad_exchanges': 'Number of Bad Exchanges',
    # checks
    'checks_title': 'Sums to Check the Previous Values',
    'uncategorized_logs': 'Number of Uncategorized Logs',
    'invalidated_qsos': 'Number of QSOs Invalidated',
    'with_receiver': 'Number of QSOs With a Receiver',
    'num_states_worked': 'Number of Non-TX States Worked',
    'num_provinces_worked': 'Number of Provinces Worked',
    'num_dx_worked': 'Number of Non North America Worked',
    'num_counties_activated': 'Number of Counties Activated - Non-Mobile',
    'num_counties_activated_mobile': 'Number of Counties Activated - Mobile',
    # lists
    'title_counties': 'Areas Activated and Worked',
    'bad_exchanges': 'Invalid Exchanges',
    'mobile_activation_counts': 'Number Mobile Activations by County',
    'worked_counties_mobile': 'Number Mobiles Worked By County',
    'counties_activated': 'Counties Activated',
    'counties_worked': 'List Counties Worked by Any Station',
    'states_worked': 'List of Non-TX States Worked',
    'provinces_worked': 'List of Provinces Worked',
    'dx_worked': 'List of Non North America Worked',
}

CATCONVERSIONS = {
    # Texas – Fixed Station
    'TSL': 'TX SO LP',
	'TSH':  'TX SO HP',
	'TML':  'TX MO LP',
	'TMH':  'TX MO HP',
	'TQS':  'TX QRP SO',
	'TCSL': 'TX CWO SO LP',
	'TCSH': 'TX CWO SO HP',
	'TPSL':  'TX PHO SO LP',
	'TPSH':  'TX PHO SO HP',
    
    # Texas – Mobile Stations
	'TMS':  'TXM SO',
	'TMM':  'TXM MO',
	'TMSC': 'TXM SO CWO',
	'TMSP':  'TXM MO CWO',
    # Note: The spirit of the mobile category is for vehicle-based *or* non-permanent stations who work from multiple counties during the event.',

    # Non-Texas Stations
	'NS':   'NTX SO',
	'NSQ':  'NTX SO QRP',
	'NSC':  'NTX SO CWO',
	'NSP':  'NTX SO PHO',

    # DX Stations
	'DS':  'DX SO',
}

RANKINGS = {
    # Texas – Fixed Station
    'TSL': 'Single Operator Mixed Mode (150 watts power limit)',
	'TSH':  'Single Operator Mixed Mode High-Power (>150 watts power)',
	'TML':  'Multi Operators Mixed Mode  (150 watts power limit)',
	'TMH':  'Multi Operators Mixed Mode  High-Power (>150 watts power)',
	'TQS':  'QRP Single Operator Mixed Mode (10 watts or less phone and 5 watts or less',
	'TCSL':  'CW Only Single Operator  (150 watts power limit)',
	'TCSH':  'CW Only Single Operator High-Power (>150 watts power)',
	'TPSL':  'Phone Only Single Operator (150 watts power limit)',
	'TPSH':  'Phone Only Single Operator High-Power (>150 watts power)',
    
    # Texas – Mobile Stations
	'TMS':  'Texas Mobile Single Operator Mixed Mode–may be assisted (no contest power limit)',
	'TMM':  'Texas Mobile Multi Operators (no contest power limit)',
	'TMSC':  'Texas Mobile CW Only Single Operator–may be assisted (no contest power limit)',
	'TMSP':  'Texas Mobile Phone Only Single Operator–may be assisted (no contest power limit)',
    # Note: The spirit of the mobile category is for vehicle-based *or* non-permanent stations who work from multiple counties during the event.',

    # Non-Texas Stations
	'NS':  'Single Operator Mixed Mode (no contest power limits)',
	'NSQ':  'QRP Single Operator (10 watts or less phone and 5 watts or less CW and other modes)',
	'NSC':  'CW Only Single Operator (no contest power limits)',
	'NSP':  'Phone Only Single Operator (no contest power limits)',

    # DX Stations
	'DS':  'DX Single Operator Mixed (no contest power limits)',

    # CheckLog
    'C': 'Check Log Not Including in Rankings'
}

RANK_TABLES = [ 
    ###############
    # SECTION 1 #
    ###############
    [
        {
            'section_title': 'Texas - Fixed Stations',
            'show': [
                ['callsign', 'Call'],
                ['final_score', 'Score'],
                ['qso_points', 'QSO Pts'],
                ['total_multipliers', 'Mults'],
                ['score_wo_bonus', 'w/o Bonus'],
                ['mtb_mobile_points', 'MTB Pts']
            ],
            'discussion': f"This is an area where discussion can be added",
        },
        # the 'show' list, if not empty adds columns after the final score column
        #   shows field name and column header 
        {'title': 'TSL', 'category': 'TX SO LP', 'show': [['cw_qsos', 'CW Qs'], ['ph_qsos', 'PH Qs'], ['dg_qsos', 'DG Qs'], ['ry_qsos', 'RY Qs']]},
        {'title': 'TSH', 'category': 'TX SO HP', 'show': [['cw_qsos', 'CW Qs'], ['ph_qsos', 'PH Qs'], ['dg_qsos', 'DG Qs'], ['ry_qsos', 'RY Qs']]},
        {'title': 'TML', 'category': 'TX MO LP', 'show': [['cw_qsos', 'CW Qs'], ['ph_qsos', 'PH Qs'], ['dg_qsos', 'DG Qs'], ['ry_qsos', 'RY Qs']]},
        {'title': 'TMH', 'category': 'TX MO HP', 'show':  [['cw_qsos', 'CW Qs'], ['ph_qsos', 'PH Qs'], ['dg_qsos', 'DG Qs'], ['ry_qsos', 'RY Qs']]},
        {'title': 'TQS', 'category': 'TX QRP SO', 'show':  [['cw_qsos', 'CW Qs'], ['ph_qsos', 'PH Qs'], ['dg_qsos', 'DG Qs'], ['ry_qsos', 'RY Qs']]},
        {'title': 'TCSL', 'category': 'TX CWO SO LP', 'show': [['cw_qsos', 'CW Qs']]},
        {'title': 'TCSH', 'category': 'TX CWO SO HP', 'show': [['cw_qsos', 'CW Qs']]},
        {'title': 'TPSL', 'category': 'TX PHO SO LP', 'show': [['ph_qsos', 'PH Qs']]},
        {'title': 'TPSH', 'category': 'TX PHO SO HP', 'show':  [['ph_qsos', 'PH Qs']]}
    ],
    ###############
    # SECTION 2 #
    ###############
    [
        {
            'section_title': 'Texas - Mobile Stations',
            'show': [
                ['callsign', 'Call'],
                ['final_score', 'Score'],
                ['qso_points', 'QSO Pts'],
                ['total_multipliers', 'Mults'],
                ['score_wo_bonus', 'w/o Bonus'],
                ['cab_mobile_points', 'CAB Pts'],
                ['mtb_mobile_points', 'MTB Pts']
            ],
        },
        {'title': 'TMS', 'category': 'TXM SO', 'show':[['cw_qsos', 'CW Qs'], ['ph_qsos', 'PH Qs'], ['dg_qsos', 'DG Qs'], ['ry_qsos', 'RY Qs']]},
        {'title': 'TMM', 'category': 'TXM MO', 'show':[['cw_qsos', 'CW Qs'], ['ph_qsos', 'PH Qs'], ['dg_qsos', 'DG Qs'], ['ry_qsos', 'RY Qs']]},
        {'title': 'TMSC', 'category': 'TXM SO CWO', 'show': [['cw_qsos', 'CW Qs']]},
        {'title': 'TMSP', 'category': 'TXM SO PHO', 'show':[['ph_qsos', 'PH Qs']]}
    ],
    ###############
    # SECTION   3 #
    ###############
    [
        {
            'section_title': 'Non-Texas Stations',
            'show': [
                ['callsign', 'Call'],
                ['final_score', 'Score'],
                ['qso_points', 'QSO Pts'],
                ['total_multipliers', 'Mults'],
                ['score_wo_bonus', 'w/o Bonus'],
                ['mtb_mobile_points', 'MTB Pts']
            ],
        },
        {'title': 'NS', 'category': 'NTX SO', 'show':[['cw_qsos', 'CW Qs'], ['ph_qsos', 'PH Qs'], ['dg_qsos', 'DG Qs'], ['ry_qsos', 'RY Qs']]},
        {'title': 'NSQ', 'category': 'NTX SO QRP', 'show':[['cw_qsos', 'CW Qs'], ['ph_qsos', 'PH Qs'], ['dg_qsos', 'DG Qs'], ['ry_qsos', 'RY Qs']]},
        {'title': 'NSC', 'category': 'NTX SO CWO', 'show':[['cw_qsos', 'CW Qs']]},
        {'title': 'NSP', 'category': 'NTX SO PHO', 'show':[['ph_qsos', 'PH Qs']]},
    ],

    ###############
    # SECTION   4 #
    ###############
    [
        {
            'section_title': 'DX Stations',
            'show': [
                ['callsign', 'Call'],
                ['final_score', 'Score'],
                ['qso_points', 'QSO Pts'],
                ['total_multipliers', 'Mults'],
                ['score_wo_bonus', 'QSO Score'],
                ['mtb_mobile_points', 'MTB Pts']
            ],
        },
        {'title': 'DS', 'category': 'DX SO', 'show':[['cw_qsos', 'CW Qs'], ['ph_qsos', 'PH Qs']]}
    ],

    ###############
    # SECTION  5 #
    ###############
    [
        {
            'section_title': 'Check Log',
            'show': [
                ['callsign', 'Call'],
                ['final_score', 'Score'],
                ['qso_points', 'QSO Pts'],
                ['total_multipliers', 'Mults'],
                ['score_wo_bonus', 'w/o Bonus'],
                ['mtb_mobile_points', 'MTB Pts']
            ],
        },
        {'title': 'C', 'category': 'CHK', 'show':[['cw_qsos', 'CW Qs'], ['ph_qsos', 'PH Qs'], ['dg_qsos', 'DG Qs'], ['ry_qsos', 'RY Qs']]}
    ]
]