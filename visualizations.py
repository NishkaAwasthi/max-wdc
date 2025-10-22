"""
Dark-mode Visualization Module for F1 Championship Simulation Results
Aesthetic: clean, cinematic, data-driven (F1 broadcast vibe)
"""
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from typing import Dict, List

# --- GLOBAL THEME SETTINGS ---
plt.style.use("dark_background")
sns.set_theme(style="darkgrid")

# Core F1 palette
F1_RED = "#DA291C"
GOLD = "#FFD700"
SILVER = "#C0C0C0"
BRONZE = "#CD7F32"
AQUA = "#4ECDC4"
AMBER = "#FF9F1C"
LILAC = "#C77DFF"

# Apply global style tweaks
plt.rcParams.update({
    "axes.facecolor": "#0D0D0D",
    "figure.facecolor": "#0D0D0D",
    "axes.edgecolor": "#222222",
    "axes.labelcolor": "#F5F5F5",
    "xtick.color": "#E0E0E0",
    "ytick.color": "#E0E0E0",
    "font.family": "DejaVu Sans",
    "axes.titlesize": 15,
    "axes.labelsize": 12,
    "axes.titleweight": "bold",
    "axes.labelweight": "semibold",
    "grid.alpha": 0.2,
    "grid.color": "#444444",
})


# --- Helper for bar labels ---
def add_value_labels(ax, spacing=3, fontsize=11, color="#FFFFFF"):
    """Add clean numeric labels above bars."""
    for rect in ax.patches:
        height = rect.get_height()
        ax.text(
            rect.get_x() + rect.get_width() / 2,
            height + spacing,
            f"{height:.1f}" if height > 1 else f"{height:.2f}",
            ha="center", va="bottom", fontsize=fontsize, fontweight="medium", color=color
        )


# --- Individual Plots ---
def plot_driver_probabilities(driver_probs: Dict[str, List[float]], title: str = "Driver Probability Distributions"):
    """Stacked probability bars with F1 dark aesthetic."""
    top_drivers = ["Max Verstappen", "Lando Norris", "George Russell", "Oscar Piastri"]
    drivers = [d for d in top_drivers if d in driver_probs]
    positions = list(range(1, 11))
    colors = sns.color_palette("mako_r", len(positions))

    fig, ax = plt.subplots(figsize=(13, 7))
    bottom = np.zeros(len(drivers))

    for i, pos in enumerate(positions):
        values = [driver_probs[d][i] * 100 for d in drivers]
        ax.bar(drivers, values, bottom=bottom, label=f"P{pos}", color=colors[i], alpha=0.9, edgecolor="#111")
        bottom += values

    ax.set_title(title, pad=15, fontweight="bold", color="#FFFFFF")
    ax.set_ylabel("Probability (%)", color="#FFFFFF")
    plt.setp(ax.get_xticklabels(), rotation=25, ha="right", color="#F0F0F0")
    ax.legend(bbox_to_anchor=(1.05, 1), loc="upper left", frameon=False, title="Position", labelcolor="#DDDDDD")
    sns.despine(left=True, bottom=True)
    plt.tight_layout()
    plt.show()


def plot_championship_standings(current_standings: Dict[str, int], title="Current Championship Standings"):
    """Horizontal bar chart with glowing highlights."""
    sorted_data = sorted(current_standings.items(), key=lambda x: x[1], reverse=True)[:10]
    drivers, points = zip(*sorted_data)
    colors = [GOLD if i == 0 else SILVER if i == 1 else BRONZE if i == 2 else AQUA for i in range(len(drivers))]

    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.barh(drivers, points, color=colors, alpha=0.9)
    ax.set_title(title, pad=15, fontweight="bold", color="#FFFFFF")
    ax.set_xlabel("Points", color="#FFFFFF")
    ax.invert_yaxis()
    add_value_labels(ax, spacing=2)
    sns.despine(left=True, bottom=True)
    plt.tight_layout()
    plt.show()


def plot_win_probability_comparison(simple_prob: float, realistic_prob: float):
    """Compare simple vs realistic model results."""
    models = ["Simple Model\n(Random)", "Realistic Model\n(2025 Data)"]
    probs = [simple_prob * 100, realistic_prob * 100]
    colors = [AMBER, AQUA]

    fig, ax = plt.subplots(figsize=(8, 6))
    bars = ax.bar(models, probs, color=colors, alpha=0.9)
    add_value_labels(ax, spacing=2)
    ax.set_ylabel("Win Probability (%)", color="#FFFFFF")
    ax.set_title("Max Verstappen Championship Win Probability", pad=15, fontweight="bold", color="#FFFFFF")
    ax.axhline(50, color=F1_RED, linestyle="--", alpha=0.4)
    sns.despine(left=True, bottom=True)
    plt.tight_layout()
    plt.show()


def plot_track_performance_comparison(driver_probs: Dict[str, List[float]], track: str = "Monaco"):
    """Radar chart comparing top drivers' track performance (P1–P5 probabilities)."""
    top_drivers = ["Max Verstappen", "Lando Norris", "George Russell", "Oscar Piastri"]
    drivers = [d for d in top_drivers if d in driver_probs]
    angles = np.linspace(0, 2 * np.pi, 5, endpoint=False).tolist()
    angles += angles[:1]

    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(projection="polar"))
    palette = [F1_RED, AQUA, AMBER, LILAC]

    for i, d in enumerate(drivers):
        values = driver_probs[d][:5]
        values += values[:1]
        ax.plot(angles, values, linewidth=2.2, label=d, color=palette[i])
        ax.fill(angles, values, alpha=0.25, color=palette[i])

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels([f"P{i}" for i in range(1, 6)], fontsize=11, fontweight="medium", color="#EEEEEE")
    ax.set_title(f"Track Performance Comparison – {track}", pad=20, fontweight="bold", color="#FFFFFF")
    ax.legend(loc="upper right", bbox_to_anchor=(1.2, 1), labelcolor="#FFFFFF", frameon=False)
    plt.tight_layout()
    plt.show()


def create_comprehensive_dashboard(driver_probs: Dict[str, List[float]], 
                                 current_standings: Dict[str, int],
                                 simple_prob: float, 
                                 realistic_prob: float):
    """
    Create a comprehensive dashboard with multiple visualizations.
    
    Args:
        driver_probs: Driver probability distributions
        current_standings: Current championship standings
        simple_prob: Simple model win probability
        realistic_prob: Realistic model win probability
    """
    print("Creating comprehensive visualization dashboard...")
    
    # Create a figure with multiple subplots
    fig = plt.figure(figsize=(20, 12), facecolor="#0D0D0D")
    
    # 1. Driver Probability Distributions (top left)
    ax1 = plt.subplot(2, 3, 1)
    top_drivers = ["Max Verstappen", "Lando Norris", "George Russell", "Oscar Piastri"]
    drivers_to_plot = [driver for driver in top_drivers if driver in driver_probs]
    
    positions = list(range(1, 6))  # P1 to P5
    colors = sns.color_palette("mako_r", len(positions))
    
    bottom = np.zeros(len(drivers_to_plot))
    for i, pos in enumerate(positions):
        values = [driver_probs[driver][i] * 100 for driver in drivers_to_plot]
        ax1.bar(drivers_to_plot, values, bottom=bottom, label=f'P{pos}', color=colors[i], alpha=0.9, edgecolor="#111")
        bottom += values
    
    ax1.set_title('Driver Probability Distributions\n(P1-P5)', fontweight='bold', color="#FFFFFF")
    ax1.set_ylabel('Probability (%)', color="#FFFFFF")
    ax1.legend(bbox_to_anchor=(1.05, 1), loc='upper left', frameon=False, labelcolor="#DDDDDD")
    plt.setp(ax1.get_xticklabels(), rotation=25, ha='right', color="#F0F0F0")
    
    # 2. Win Probability Comparison (top middle)
    ax2 = plt.subplot(2, 3, 2)
    models = ['Simple\nModel', 'Realistic\nModel']
    probabilities = [simple_prob * 100, realistic_prob * 100]
    colors = [AMBER, AQUA]
    
    bars = ax2.bar(models, probabilities, color=colors, alpha=0.9)
    for bar, prob in zip(bars, probabilities):
        ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                f'{prob:.1f}%', ha='center', va='bottom', fontweight='bold', color="#FFFFFF")
    
    ax2.set_title('Verstappen Win Probability\nComparison', fontweight='bold', color="#FFFFFF")
    ax2.set_ylabel('Win Probability (%)', color="#FFFFFF")
    ax2.set_ylim(0, max(probabilities) * 1.2)
    
    # 3. Current Standings (top right)
    ax3 = plt.subplot(2, 3, 3)
    sorted_drivers = sorted(current_standings.items(), key=lambda x: x[1], reverse=True)[:8]
    drivers = [driver for driver, _ in sorted_drivers]
    points = [points for _, points in sorted_drivers]
    
    colors = [GOLD if i == 0 else SILVER if i == 1 else BRONZE if i == 2 else AQUA for i in range(len(drivers))]
    bars = ax3.barh(drivers, points, color=colors, alpha=0.9)
    
    # Highlight Verstappen
    verstappen_idx = drivers.index("Max Verstappen") if "Max Verstappen" in drivers else -1
    if verstappen_idx >= 0:
        bars[verstappen_idx].set_color(F1_RED)
    
    ax3.set_title('Current Championship\nStandings', fontweight='bold', color="#FFFFFF")
    ax3.set_xlabel('Points', color="#FFFFFF")
    ax3.invert_yaxis()
    
    # 4. P1 Probability Comparison (bottom left)
    ax4 = plt.subplot(2, 3, 4)
    p1_probs = [driver_probs[driver][0] * 100 for driver in drivers_to_plot]
    bars = ax4.bar(drivers_to_plot, p1_probs, color=[F1_RED, AQUA, AMBER, LILAC], alpha=0.9)
    
    for bar, prob in zip(bars, p1_probs):
        ax4.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                f'{prob:.1f}%', ha='center', va='bottom', fontweight='bold', color="#FFFFFF")
    
    ax4.set_title('P1 Win Probability\nby Driver', fontweight='bold', color="#FFFFFF")
    ax4.set_ylabel('P1 Probability (%)', color="#FFFFFF")
    plt.setp(ax4.get_xticklabels(), rotation=25, ha='right', color="#F0F0F0")
    
    # 5. Podium Probability Comparison (bottom middle)
    ax5 = plt.subplot(2, 3, 5)
    podium_probs = [sum(driver_probs[driver][:3]) * 100 for driver in drivers_to_plot]
    bars = ax5.bar(drivers_to_plot, podium_probs, color=[F1_RED, AQUA, AMBER, LILAC], alpha=0.9)
    
    for bar, prob in zip(bars, podium_probs):
        ax5.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                f'{prob:.1f}%', ha='center', va='bottom', fontweight='bold', color="#FFFFFF")
    
    ax5.set_title('Podium Probability\nby Driver', fontweight='bold', color="#FFFFFF")
    ax5.set_ylabel('Podium Probability (%)', color="#FFFFFF")
    plt.setp(ax5.get_xticklabels(), rotation=25, ha='right', color="#F0F0F0")
    
    # 6. Points Finish Probability (bottom right)
    ax6 = plt.subplot(2, 3, 6)
    points_probs = [sum(driver_probs[driver][:10]) * 100 for driver in drivers_to_plot]
    bars = ax6.bar(drivers_to_plot, points_probs, color=[F1_RED, AQUA, AMBER, LILAC], alpha=0.9)
    
    for bar, prob in zip(bars, points_probs):
        ax6.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                f'{prob:.1f}%', ha='center', va='bottom', fontweight='bold', color="#FFFFFF")
    
    ax6.set_title('Points Finish Probability\nby Driver', fontweight='bold', color="#FFFFFF")
    ax6.set_ylabel('Points Probability (%)', color="#FFFFFF")
    plt.setp(ax6.get_xticklabels(), rotation=25, ha='right', color="#F0F0F0")
    
    plt.suptitle('MaxWDC - F1 Championship Simulation Dashboard', fontsize=20, fontweight='bold', y=0.98, color="#FFFFFF")
    plt.tight_layout()
    plt.subplots_adjust(top=0.93)
    plt.show()
