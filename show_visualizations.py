"""
Standalone visualization script for F1 championship simulation.
Run this to see all visualizations without running the full simulation.
"""
from visualizations import (
    plot_driver_probabilities, 
    plot_championship_standings, 
    plot_win_probability_comparison,
    plot_track_performance_comparison,
    create_comprehensive_dashboard
)


def main():
    """Create sample visualizations using 2025 season data."""
    print("Creating F1 Championship Simulation Visualizations")
    print("=" * 60)
    
    # Sample data based on 2025 season performance
    driver_probs = {
        "Max Verstappen": [0.469, 0.141, 0.094, 0.053, 0.049, 0.045, 0.040, 0.035, 0.030, 0.044],
        "Lando Norris": [0.330, 0.264, 0.176, 0.041, 0.038, 0.035, 0.032, 0.029, 0.026, 0.029],
        "George Russell": [0.120, 0.150, 0.180, 0.200, 0.150, 0.100, 0.050, 0.030, 0.015, 0.005],
        "Oscar Piastri": [0.540, 0.194, 0.130, 0.024, 0.023, 0.022, 0.021, 0.020, 0.019, 0.007]
    }
    
    current_standings = {
        "Oscar Piastri": 346,
        "Lando Norris": 332,
        "Max Verstappen": 306,
        "George Russell": 252,
        "Lewis Hamilton": 142,
        "Charles Leclerc": 192,
        "Kimi Antonelli": 89,
        "Alex Albon": 73,
        "Nico Hulkenberg": 41,
        "Isack Hadjar": 39
    }
    
    # Sample probabilities
    simple_prob = 0.0512  # 5.12%
    realistic_prob = 0.2386  # 23.86%
    
    print("\n1. Driver Probability Distributions")
    print("   Showing P1-P5 probabilities for top drivers...")
    plot_driver_probabilities(driver_probs, "2025 Season Driver Probability Distributions")
    
    print("\n2. Current Championship Standings")
    print("   Showing current 2025 championship standings...")
    plot_championship_standings(current_standings, "2025 F1 Championship Standings")
    
    print("\n3. Win Probability Comparison")
    print("   Comparing Simple vs Realistic model results...")
    plot_win_probability_comparison(simple_prob, realistic_prob)
    
    print("\n4. Track Performance Comparison (Monaco)")
    print("   Radar chart comparing driver performance at Monaco...")
    plot_track_performance_comparison(driver_probs, "Monaco")
    
    print("\n5. Comprehensive Dashboard")
    print("   All visualizations in one comprehensive view...")
    create_comprehensive_dashboard(driver_probs, current_standings, simple_prob, realistic_prob)
    
    print("\n" + "=" * 60)
    print("All visualizations complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
