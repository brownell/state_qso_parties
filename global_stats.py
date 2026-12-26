
from pprint import pprint
import sys
import copy
from pathlib import Path
from typing import Dict, List, Set, Optional
from datetime import datetime
from unittest import result
from cabrillo.parser import parse_log_file
from cabrillo.qso import frequency_to_band_m
from utilities import generate_index_key, get_dxcc, writefile

# Import your existing modules
sys.path.insert(0, str(Path(__file__).parent.parent))
from config.config import (
    CONTEST_YEAR, BATCH_INPUT_DIR, HQ_FIELDS, SCRIPT_DIR, 
)

def categorize_log(s, result, qso):
    """
    Categorize the log based on the exchanges in the first QSOs.
    This function is called after reading and preparing each log file.
    It checks the exchanges in the QSOs to determine if the log is from a TX county, state, province, or DX station.
    It also updates the stats counters for the number of logs in each category.
    And it modifies the exchanges for qsos where the sender or reciever is a foreign entity to be "DX" + the DXCC codes.
    """
  
    cab = result['cab']

    # first look at the sender, since we have the result and cab object
    # if de_exch CAN be a country, fix the exchange to be "DX" + dxcc entity code (integer)
    if qso.de_exch[1] in list(s.exch_to_dxcc.keys()):
        code, entity = s.exch_to_dxcc[qso.de_exch[1]]
        if code > 0:
            qso.de_exch[1] = 'DX' + str(code)
            s.stats['qsos_with_dx'] += 1
            return True
    else:
        code, entity = get_dxcc(s, qso.de_exch[1], qso.de_call)
        if code > 0:  # the sender is a foreign entity
            s.stats['dx_logs'] += 1
            return True
    # see if de exchange is a county
    if qso.de_exch[1] in s.counties:
        # this is a TX log, so add it to the set of TX callsigns
        # is it mobile or fixed? check the cab.category for "MOBILE"
        if cab.category_station == "MOB":
            s.mobile_callsigns.add(cab.callsign)
            s.stats['tx_mobile_logs'] += 1
            return True
        else:
            s.stats['tx_fixed_logs'] += 1
            s.stats['counties_activated']
            return True
    # see if de exchange is a state
    elif qso.de_exch[1] in s.states:
        s.stats['us_logs'] += 1
        
        return True
    # see if de exchange is a province
    elif qso.dx_exch[1] in s.provinces or (len(qso.dx_exch[1]) > 2 and qso.dx_exch[1][:2] == qso.dx_call[:2]):
        s.stats['cdn_logs'] += 1
        return True
    else:
        qso.valid = False  # so it will not be used in scoring
        writefile(s, result, qso, 'Invalid QSO: bad de exchange', ['errors', 'other_invalid_qsos'])
        result['errors'].append([f"Invalid QSO: bad de exchange: {str(qso)}"])
        result['other_invalid_qsos'] += 1
        s.stats['other_invalid_qsos'] += 1
        s.stats['invalidated_qsos'] += 1
        return False

def record_recipient_location(s, qso, result, record_stats = False):
    # look at the receiver of the QSO
    # have the result and cab objects
    # if dx_exch CAN be a country, fix the exchange to be "DX" + dxcc entity code (integer)
    # in all cases where the recipient is not a TX county, the sender MUST be a TX county, so we don't need to check the sender's exchange here.
    # But when the desination is a TX county, we need to check the sender's exchange to see if it is a TX county, state, or province.
    code, entity = fix_exchange(s, qso.dx_exch[1], qso.dx_call)
    if code > 0:  # recipient is DX
        # store the results of this get_dxcc call for later use in scoring and reporting
        s.code_to_dxcc[code] = entity
        if record_stats:
            s.stats['qsos_tx_to_dx'] += 1
            s.stats['with_receiver'] += 1
            s.stats['dx_worked'].add(entity)
            result['dx_worked'].add(entity)
    elif qso.dx_exch[1] in s.counties: # recipient is TX county
        if qso.de_exch[1] in s.counties and record_stats: # sender is also TX county
            s.stats['qsos_tx_to_tx'] += 1
        if record_stats:
            s.stats['qsos_all_to_tx'] += 1 # 'all_to_tx' is a superset of 'tx_to_tx'
            s.stats['with_receiver'] += 1
            s.stats['counties_worked'].add(qso.dx_exch[1])
            result['counties_worked'].add(qso.dx_exch[1])
    elif qso.de_exch[1] in s.counties and (qso.dx_exch[1] in s.provinces or (len(qso.dx_exch[1]) > 2 and qso.dx_exch[1][:2] == qso.dx_call[:2])):  # recipient is Canadian province
        if record_stats:
            s.stats['qsos_tx_to_canada'] += 1
            s.stats['with_receiver'] += 1
            s.stats['provinces_worked'].add(qso.dx_exch[1])
            result['provinces_worked'].add(qso.dx_exch[1])
    elif qso.de_exch[1] in s.counties and qso.dx_exch[1] in s.states:
        if record_stats:
            s.stats['qsos_tx_to_us'] += 1
            s.stats['with_receiver'] += 1
            s.stats['states_worked'].add(qso.dx_exch[1])
            result['states_worked'].add(qso.dx_exch[1])
    else:
        qso.valid = False  # so it will not be used in scoring
        writefile(s, result, qso, 'Invalid QSO: bad dx exchange', ['errors', 'other_invalid_qsos'])
        result['errors'].append([f"Invalid QSO: bad dx exchange: {str(qso)}"])
        result['other_invalid_qsos'] += 1
        s.stats['other_invalid_qsos'] += 1
        s.stats['invalidated_qsos'] += 1
        s.stats['bad_exchanges'].add(qso.dx_exch[1])
        return False
    return True