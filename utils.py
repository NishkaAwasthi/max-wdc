"""
Utility functions for F1 championship simulation.
"""
import random
import matplotlib.pyplot as plt
from typing import Dict, List, Optional


# F1 points system (positions 1-10)
F1_POINTS = [25, 18, 15, 12, 10, 8, 6, 4, 2, 1]


def simulate_race(drivers: List[str], weighted: bool = False, weights: Optional[Dict[str, List[float]]] = None) -> Dict[str, int]:
    """
    Simulate a single F1 race and return driver points.
    
    Args:
        drivers: List of driver names
        weighted: Whether to use weighted probabilities
        weights: Dict mapping driver names to probability distributions for positions 1-10
    
    Returns:
        Dict mapping driver names to points earned in this race
    """
    if weighted and weights:
        # Weighted simulation based on driver probabilities
        race_results = {}
        remaining_drivers = drivers.copy()
        
        for position in range(1, 11):  # Positions 1-10 get points
            if not remaining_drivers:
                break
                
            # Calculate probabilities for remaining drivers
            probs = []
            for driver in remaining_drivers:
                if driver in weights and position <= len(weights[driver]):
                    probs.append(weights[driver][position - 1])
                else:
                    probs.append(0.01)  # Small probability for unlisted drivers
            
            # Normalize probabilities
            total_prob = sum(probs)
            if total_prob > 0:
                probs = [p / total_prob for p in probs]
            else:
                probs = [1.0 / len(remaining_drivers)] * len(remaining_drivers)
            
            # Select driver for this position
            selected_driver = random.choices(remaining_drivers, weights=probs)[0]
            race_results[selected_driver] = F1_POINTS[position - 1]
            remaining_drivers.remove(selected_driver)
        
        # Assign 0 points to remaining drivers
        for driver in remaining_drivers:
            race_results[driver] = 0
            
    else:
        # Random simulation - shuffle drivers randomly
        shuffled_drivers = drivers.copy()
        random.shuffle(shuffled_drivers)
        
        race_results = {}
        for i, driver in enumerate(shuffled_drivers):
            if i < 10:  # Only top 10 get points
                race_results[driver] = F1_POINTS[i]
            else:
                race_results[driver] = 0
    
    return race_results


def simulate_season(drivers: Dict[str, int], remaining_races: int, weighted: bool = False, 
                   weights: Optional[Dict[str, List[float]]] = None, simulations: int = 10000) -> float:
    """
    Simulate multiple seasons to calculate Verstappen's win probability.
    
    Args:
        drivers: Dict mapping driver names to current points
        remaining_races: Number of races left in season
        weighted: Whether to use weighted probabilities
        weights: Dict mapping driver names to probability distributions
        simulations: Number of season simulations to run
    
    Returns:
        Verstappen's win probability as a float (0.0 to 1.0)
    """
    driver_names = list(drivers.keys())
    verstappen_wins = 0
    
    for _ in range(simulations):
        # Initialize season points with current standings
        season_points = drivers.copy()
        
        # Simulate remaining races
        for _ in range(remaining_races):
            race_points = simulate_race(driver_names, weighted, weights)
            
            # Add race points to season totals
            for driver, points in race_points.items():
                season_points[driver] += points
        
        # Check if Verstappen won
        max_points = max(season_points.values())
        verstappen_points = season_points.get("Max Verstappen", 0)
        
        if verstappen_points == max_points:
            # Check for ties - Verstappen wins ties
            tied_drivers = [driver for driver, points in season_points.items() 
                          if points == max_points]
            if len(tied_drivers) == 1 or "Max Verstappen" in tied_drivers:
                verstappen_wins += 1
    
    return verstappen_wins / simulations


def plot_results(final_scores: Dict[str, int]) -> None:
    """
    Create a bar chart of simulated final standings.
    
    Args:
        final_scores: Dict mapping driver names to final points
    """
    # Sort drivers by points (descending)
    sorted_drivers = sorted(final_scores.items(), key=lambda x: x[1], reverse=True)
    
    drivers = [driver for driver, _ in sorted_drivers]
    points = [points for _, points in sorted_drivers]
    
    # Create the plot
    plt.figure(figsize=(12, 8))
    bars = plt.bar(range(len(drivers)), points)
    
    # Highlight Verstappen's bar
    verstappen_idx = drivers.index("Max Verstappen") if "Max Verstappen" in drivers else -1
    if verstappen_idx >= 0:
        bars[verstappen_idx].set_color('red')
    
    # Customize the plot
    plt.xlabel('Drivers')
    plt.ylabel('Points')
    plt.title('Simulated F1 Championship Standings')
    plt.xticks(range(len(drivers)), drivers, rotation=45, ha='right')
    
    # Add value labels on bars
    for i, (bar, point) in enumerate(zip(bars, points)):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                str(point), ha='center', va='bottom')
    
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    # Test the simulation functions
    test_drivers = ["Max Verstappen", "Lando Norris", "Charles Leclerc", "Oscar Piastri"]
    test_weights = {
        "Max Verstappen": [0.45, 0.25, 0.15, 0.10, 0.05],
        "Lando Norris": [0.20, 0.30, 0.25, 0.15, 0.10],
        "Charles Leclerc": [0.15, 0.25, 0.25, 0.20, 0.15],
        "Oscar Piastri": [0.10, 0.20, 0.25, 0.25, 0.20]
    }
    
    # Test single race simulation
    race_result = simulate_race(test_drivers, weighted=True, weights=test_weights)
    print(f"Race result: {race_result}")
    
    # Test season simulation
    current_points = {driver: 0 for driver in test_drivers}
    win_prob = simulate_season(current_points, 5, weighted=True, weights=test_weights, simulations=1000)
    print(f"Verstappen win probability: {win_prob:.2%}")
