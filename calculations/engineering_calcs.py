"""Reproducible AV engineering calculations using only the Python standard library."""
from math import sqrt

def network_bandwidth(streams, mbps_per_stream, overhead_percent=20):
    return streams * mbps_per_stream * (1 + overhead_percent / 100)

def recording_storage_gb(mbps, hours):
    return mbps * 1_000_000 / 8 * hours * 3600 / 1_000_000_000

def poe_budget_watts(loads, reserve_percent=20):
    return sum(loads) * (1 + reserve_percent / 100)

def viewing_distance_ft(diagonal_inches, multiplier=1.5):
    return diagonal_inches * multiplier / 12

def audio_delay_ms(distance_feet, speed_fps=1125):
    return distance_feet / speed_fps * 1000

def display_height_inches(diagonal_inches, aspect_width=16, aspect_height=9):
    return diagonal_inches * aspect_height / sqrt(aspect_width**2 + aspect_height**2)

def report():
    values={
      'Planned multicast capacity (8 × 25 Mbps + 20%)': f'{network_bandwidth(8,25):.1f} Mbps',
      'One 8 Mbps recording for 2 hours': f'{recording_storage_gb(8,2):.2f} GB',
      'PoE requirement incl. 20% reserve': f'{poe_budget_watts([30,30,15,15,13,13,8]):.1f} W',
      'Recommended max distance for 75-inch display at 1.5×': f'{viewing_distance_ft(75):.2f} ft',
      'Delay for a speaker 18 ft farther away': f'{audio_delay_ms(18):.2f} ms',
      'Height of a 75-inch 16:9 display': f'{display_height_inches(75):.2f} in'
    }
    print('\nENGINEERING CALCULATION REPORT')
    for key,value in values.items(): print(f'- {key}: {value}')

if __name__=='__main__': report()

