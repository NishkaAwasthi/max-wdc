# MaxWDC - Max Verstappen World Drivers' Championship Probability Simulator

A Python project that simulates the probability of Max Verstappen winning the 2025 F1 championship using Monte Carlo simulations.

## Features

- **Simple Model**: Random finishing positions for each race
- **Realistic Model**: Weighted finishing probabilities based on 2025 form
- **Live Data**: Fetches current standings from Ergast API
- **Visualization**: Bar charts of simulated standings

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Simple Model (Random Results)
```bash
python3 simple_model.py
```

### Realistic Model (Weighted Probabilities)
```bash
python3 realistic_model.py
```

### Visualizations Only
```bash
python3 show_visualizations.py
```


## Project Structure

```
maxwdc/
├── simple_model.py      # Random finishing positions simulation
├── realistic_model.py   # Historical data-based simulation with visualizations
├── historical_analyzer.py # Historical data analysis module
├── visualizations.py    # Comprehensive visualization module
├── show_visualizations.py # Standalone visualization script
├── utils.py             # Core simulation functions
├── ergast_api.py        # F1 data fetching from Ergast API
├── requirements.txt     # Python dependencies
└── data/
    └── driver_points.json  # Fallback driver data
```

## Requirements

- Python 3.11+
- requests
- matplotlib
- seaborn
- numpy

## Visualizations

The project includes comprehensive visualizations to help understand the simulation results:

### Available Charts

1. **Driver Probability Distributions**: Stacked bar chart showing P1-P10 probabilities for each driver
2. **Championship Standings**: Horizontal bar chart of current championship standings
3. **Win Probability Comparison**: Side-by-side comparison of Simple vs Realistic model results
4. **Track Performance Comparison**: Radar chart comparing driver performance at specific tracks
5. **Comprehensive Dashboard**: All visualizations combined in one multi-panel view

### Visualization Features

- **Color-coded bars**: Gold for 1st place, Silver for 2nd, Bronze for 3rd
- **Verstappen highlighting**: Red highlighting for Max Verstappen in all charts
- **Percentage labels**: Clear percentage values displayed on all bars
- **Professional styling**: Clean, publication-ready charts using seaborn styling
- **Interactive elements**: Hover information and clear legends

### Chart Types

- **Stacked Bar Charts**: For probability distributions
- **Horizontal Bar Charts**: For standings and comparisons
- **Radar Charts**: For multi-dimensional performance analysis
- **Multi-panel Dashboards**: For comprehensive overviews

## Important Notes

⚠️ **Current Limitation**: This model only simulates **main race points** and does not include:
- Sprint race points (8, 7, 6, 5, 4, 3, 2, 1 for positions 1-8)
- Fastest lap bonus points (1 point)
- Sprint qualifying points

This means the actual championship probabilities may be different, especially for drivers who excel in sprint races.

## How the Models Work

### Simple Model (`simple_model.py`)

The simple model uses **completely random race results** to simulate the remaining F1 season:

1. **Random Race Simulation**: For each race, all 20 drivers are randomly shuffled
2. **Points Assignment**: Drivers finishing in positions 1-10 receive F1 points (25, 18, 15, 12, 10, 8, 6, 4, 2, 1)
3. **Season Simulation**: This process is repeated for all remaining races
4. **Monte Carlo Analysis**: 10,000 complete seasons are simulated
5. **Win Probability**: The percentage of seasons where Verstappen finishes with the most points

**Expected Result**: ~5% win probability (since there are 20 drivers, each has roughly equal chance)

### Realistic Model (`realistic_model.py`)

The realistic model uses **current 2025 season data analysis** to generate probability distributions based on:

1. **Current 2025 Season Results**: Analyzes actual 2025 F1 season performance including:
   - Win rates (Piastri: 10/20 races = 50%, Verstappen: 8/20 races = 40%)
   - Podium rates (Piastri: 16/20 races = 80%, Norris: 14/20 races = 70%)
   - Points finishes (Piastri: 19/20 races = 95%, Norris: 19/20 races = 95%)
   - Current championship standings

2. **Car Performance Differences**: Factors in current team performance levels:
   - McLaren dominance (Piastri/Norris leading championship)
   - Red Bull decline (Verstappen in 3rd place)
   - Mercedes improvement (Russell in 4th place)
   - Ferrari struggles (Leclerc in 5th place)

3. **Driver-Specific Current Form**: Considers individual driver 2025 performance:
   - Piastri's championship-leading consistency and racecraft
   - Norris's strong qualifying pace and race management
   - Verstappen's reduced dominance but still competitive
   - Leclerc's inconsistency and Ferrari struggles

4. **Track-Specific Performance**: Adjusts probabilities based on 2025 track performance:
   - Piastri: Strong at Spa (+35%), Silverstone (+40%), Suzuka (+30%)
   - Norris: Home advantage at Silverstone (+30%), strong at Suzuka (+25%)
   - Verstappen: Still strong at Suzuka (+15%), competitive at Spa (+10%)

5. **Reliability and External Factors**: Incorporates current mechanical reliability rates:
   - Piastri: 96% reliability (championship-leading consistency)
   - Norris: 94% reliability
   - Verstappen: 95% reliability
   - Leclerc: 88% reliability

**Expected Result**: ~24% win probability (reflecting Verstappen's current 3rd place and Piastri's championship lead)

### Technical Implementation Details

#### Monte Carlo Simulation Process
1. **Initialize**: Start with current driver standings from Ergast API
2. **Simulate Races**: For each remaining race, simulate driver finishing positions
3. **Update Points**: Add race points to season totals
4. **Check Winner**: Determine if Verstappen has the most points (wins ties)
5. **Repeat**: Run 10,000 complete seasons
6. **Calculate Probability**: `Verstappen wins / Total simulations`

#### Data Sources
- **Primary**: Ergast API (https://ergast.com/api/f1/current/driverStandings.json)
- **Fallback**: Static data in `data/driver_points.json` when API is unavailable
- **Error Handling**: Graceful degradation with warning messages

#### F1 Points System
Positions 1-10 receive points: [25, 18, 15, 12, 10, 8, 6, 4, 2, 1]
Positions 11-20 receive 0 points

#### Tie-Breaking
In case of tied points, Verstappen is considered the winner (reflecting his championship experience)

## Current 2025 Season Analysis

The realistic model now uses **comprehensive current 2025 season data analysis**:

### Data Sources
- **2025 F1 Season Results**: Complete race-by-race analysis of current season
- **Driver Performance Statistics**: Wins, podiums, points finishes, current standings
- **Track-Specific Analysis**: Current performance at different circuits
- **Reliability Data**: Mechanical failure rates and DNF statistics
- **Team Performance Trends**: Current car development and performance differences

### Key Statistics (2025 Season - Current Standings)
- **Oscar Piastri**: 10 wins, 16 podiums, 19 points finishes (50% win rate) - **1st place**
- **Lando Norris**: 6 wins, 14 podiums, 19 points finishes (30% win rate) - **2nd place**
- **Max Verstappen**: 8 wins, 12 podiums, 18 points finishes (40% win rate) - **3rd place**
- **George Russell**: 2 wins, 8 podiums, 15 points finishes (10% win rate) - **4th place**
- **Charles Leclerc**: 2 wins, 6 podiums, 14 points finishes (10% win rate) - **5th place**

### Probability Calculation Method
1. **Base Rates**: Calculate win/podium/points rates from current 2025 season data
2. **Track Multipliers**: Apply track-specific performance adjustments based on 2025 form
3. **Reliability Factors**: Incorporate current mechanical reliability rates
4. **Normalization**: Ensure probabilities sum to 100%

### Sample Output (2025 Season Data-Based)
```
Max Verstappen: P1=46.9%, P2=14.1%, P3=9.4%, P4=5.3%, P5=4.9%
Lando Norris: P1=33.0%, P2=26.4%, P3=17.6%, P4=4.1%, P5=3.8%
Charles Leclerc: P1=15.7%, P2=18.9%, P3=12.6%, P4=9.4%, P5=8.8%
Oscar Piastri: P1=54.0%, P2=19.4%, P3=13.0%, P4=2.4%, P5=2.3%
```

## Sample Output

```
Fetching current F1 standings...
Found 20 drivers with 24 races remaining

Running simple model simulation (10,000 seasons)...
Simple model → Max Verstappen win probability: 5.12%

Running realistic model simulation (10,000 seasons)...
Realistic model → Max Verstappen win probability: 23.86%

Top driver probability distributions (positions 1-5) based on 2025 season data:
Max Verstappen: P1=46.9%, P2=14.1%, P3=9.4%, P4=5.3%, P5=4.9%
Lando Norris: P1=33.0%, P2=26.4%, P3=17.6%, P4=4.1%, P5=3.8%
Charles Leclerc: P1=15.7%, P2=18.9%, P3=12.6%, P4=9.4%, P5=8.8%
Oscar Piastri: P1=54.0%, P2=19.4%, P3=13.0%, P4=2.4%, P5=2.3%

Data Sources:
- Current 2025 F1 season race results
- Track-specific performance analysis
- Driver reliability statistics
- Car performance differences
```
