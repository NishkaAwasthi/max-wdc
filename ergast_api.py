"""
Ergast API module for fetching F1 current standings and remaining races.
"""
import requests
import json
from typing import Dict, Tuple


def fetch_current_standings() -> Tuple[Dict[str, int], int]:
    """
    Fetch current F1 driver standings and remaining races from Ergast API.
    
    Returns:
        Tuple of (drivers dict with name: points, remaining_races count)
    """
    try:
        # Fetch current driver standings
        response = requests.get("https://ergast.com/api/f1/current/driverStandings.json", timeout=10)
        response.raise_for_status()
        
        data = response.json()
        standings_data = data['MRData']['StandingsTable']['StandingsLists'][0]
        
        # Extract driver standings
        drivers = {}
        for driver in standings_data['DriverStandings']:
            driver_name = driver['Driver']['givenName'] + " " + driver['Driver']['familyName']
            points = int(driver['points'])
            drivers[driver_name] = points
        
        # Calculate remaining races
        total_races = int(data['MRData']['total'])
        completed_races = len(standings_data['DriverStandings'])
        remaining_races = max(0, total_races - completed_races)
        
        return drivers, remaining_races
        
    except requests.RequestException as e:
        print(f"Warning: Failed to fetch data from Ergast API: {e}")
        print("Using fallback data...")
        return get_fallback_data()
    except (KeyError, ValueError, IndexError) as e:
        print(f"Warning: Error parsing API response: {e}")
        print("Using fallback data...")
        return get_fallback_data()


def get_fallback_data() -> Tuple[Dict[str, int], int]:
    """
    Fallback data when API is unavailable.
    Based on typical 2025 F1 season structure.
    """
    drivers = {
        "Max Verstappen": 0,
        "Lando Norris": 0,
        "Charles Leclerc": 0,
        "Oscar Piastri": 0,
        "Carlos Sainz": 0,
        "Lewis Hamilton": 0,
        "George Russell": 0,
        "Fernando Alonso": 0,
        "Pierre Gasly": 0,
        "Esteban Ocon": 0,
        "Valtteri Bottas": 0,
        "Zhou Guanyu": 0,
        "Kevin Magnussen": 0,
        "Nico Hulkenberg": 0,
        "Daniel Ricciardo": 0,
        "Yuki Tsunoda": 0,
        "Alex Albon": 0,
        "Logan Sargeant": 0,
        "Lance Stroll": 0,
        "Sergio Perez": 0
    }
    
    # Assume 24 races total, 0 completed (start of season)
    remaining_races = 24
    
    return drivers, remaining_races


if __name__ == "__main__":
    # Test the API
    drivers, remaining = fetch_current_standings()
    print(f"Drivers: {drivers}")
    print(f"Remaining races: {remaining}")
