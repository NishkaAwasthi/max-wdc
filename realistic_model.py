"""
Realistic F1 championship simulation model using historical data analysis.
"""
from ergast_api import fetch_current_standings
from utils import simulate_season, plot_results
from historical_analyzer import get_realistic_driver_probabilities
from visualizations import (
    plot_driver_probabilities, 
    plot_championship_standings, 
    plot_win_probability_comparison,
    create_comprehensive_dashboard
)


def main():
    """Run realistic model simulation with historical data-based probabilities."""
    print("Fetching current F1 standings...")
    
    # Get current standings and remaining races
    drivers, remaining_races = fetch_current_standings()
    
    print(f"Found {len(drivers)} drivers with {remaining_races} races remaining")
    print(f"Current standings: {dict(list(drivers.items())[:5])}...")  # Show first 5 drivers
    
    # Get driver probability distributions based on historical data
    print("\nAnalyzing historical performance data...")
    driver_probs = get_realistic_driver_probabilities()
    
    # Run simulation with historical data-based probabilities
    print("\nRunning realistic model simulation (10,000 seasons)...")
    win_probability = simulate_season(
        drivers=drivers,
        remaining_races=remaining_races,
        weighted=True,  # Use weighted finishing positions
        weights=driver_probs,
        simulations=10000
    )
    
    # Display results
    print(f"\nRealistic model → Max Verstappen win probability: {win_probability:.2%}")
    
    # Show probability distributions for top drivers
    print("\nTop driver probability distributions (positions 1-5) based on 2025 season data:")
    top_drivers = ["Max Verstappen", "Lando Norris", "George Russell", "Oscar Piastri"]
    for driver in top_drivers:
        if driver in driver_probs:
            probs = driver_probs[driver]
            print(f"{driver}: P1={probs[0]:.1%}, P2={probs[1]:.1%}, P3={probs[2]:.1%}, P4={probs[3]:.1%}, P5={probs[4]:.1%}")
    
    print("\nData Sources:")
    print("- Current 2025 F1 season race results")
    print("- Track-specific performance analysis")
    print("- Driver reliability statistics")
    print("- Car performance differences")
    
    # Create visualizations
    print("\n" + "="*60)
    print("CREATING VISUALIZATIONS")
    print("="*60)
    
    # 1. Driver Probability Distributions
    print("\n1. Driver Probability Distributions Chart...")
    plot_driver_probabilities(driver_probs, "2025 Season Driver Probability Distributions")
    
    # 2. Current Championship Standings
    print("\n2. Current Championship Standings Chart...")
    plot_championship_standings(drivers, "2025 F1 Championship Standings")
    
    # 3. Win Probability Comparison (Simple vs Realistic)
    print("\n3. Win Probability Comparison Chart...")
    # Run simple model for comparison
    simple_prob = simulate_season(drivers, remaining_races, weighted=False, simulations=1000)
    plot_win_probability_comparison(simple_prob, win_probability)
    
    # 4. Comprehensive Dashboard
    print("\n4. Comprehensive Dashboard...")
    create_comprehensive_dashboard(driver_probs, drivers, simple_prob, win_probability)
    
    print("\n" + "="*60)
    print("VISUALIZATION COMPLETE!")
    print("="*60)


if __name__ == "__main__":
    main()
