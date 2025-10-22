"""
Simple F1 championship simulation model using random finishing positions.
"""
from ergast_api import fetch_current_standings
from utils import simulate_season


def main():
    """Run simple model simulation with random race results."""
    print("Fetching current F1 standings...")
    
    # Get current standings and remaining races
    drivers, remaining_races = fetch_current_standings()
    
    print(f"Found {len(drivers)} drivers with {remaining_races} races remaining")
    print(f"Current standings: {dict(list(drivers.items())[:5])}...")  # Show first 5 drivers
    
    # Run simulation with random finishing positions
    print("\nRunning simple model simulation (10,000 seasons)...")
    win_probability = simulate_season(
        drivers=drivers,
        remaining_races=remaining_races,
        weighted=False,  # Use random finishing positions
        simulations=10000
    )
    
    # Display results
    print(f"\nSimple model → Max Verstappen win probability: {win_probability:.2%}")


if __name__ == "__main__":
    main()
