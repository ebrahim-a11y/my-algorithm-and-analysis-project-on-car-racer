from flask import Flask, render_template, jsonify, request
import random
from algorithms.sorter import randomized_quicksort, find_median

app = Flask(__name__)

# List of racer names for random generation
RACER_NAMES = [
    "Lightning McQueen", "Speed Racer", "Turbo Tim", "Flash Gordon",
    "Rocket Rachel", "Nitro Nick", "Velocity Vince", "Dash Danny",
    "Blaze Betty", "Thunder Tom", "Storm Sarah", "Jet Jack",
    "Rapid Ray", "Swift Sam", "Quick Quinn", "Zoom Zoe"
]


def generate_racers():
    """
    Generate a random list of racers with names and speeds.
    
    Returns:
        List of dictionaries with 'name' and 'speed' keys
    """
    # Randomly select 8-12 racers
    num_racers = random.randint(8, 12)
    
    # Shuffle and select random names
    selected_names = random.sample(RACER_NAMES, num_racers)
    
    # Generate racers with random speeds between 1-100
    racers = []
    for name in selected_names:
        racer = {
            'name': name,
            'speed': random.randint(1, 100)
        }
        racers.append(racer)
    
    return racers


@app.route('/')
def index():
    """Serve the main page."""
    return render_template('index.html')


@app.route('/start_race', methods=['GET', 'POST'])
def start_race():
    """
    API endpoint to start a new race.
    Accepts either GET (generates random racers) or POST (uses custom racers).
    
    Returns:
        JSON with original racers, sorted racers, median racer, and complexity metrics
    """
    # Check if custom racers are provided via POST
    if request.method == 'POST':
        data = request.get_json()
        if data and 'racers' in data and len(data['racers']) > 0:
            # Use custom racers from request
            original_racers = data['racers']
        else:
            # Fallback to random generation if invalid data
            original_racers = generate_racers()
    else:
        # GET request - generate random racers
        original_racers = generate_racers()
    
    # Create a copy for sorting (preserve original list)
    racers_to_sort = [racer.copy() for racer in original_racers]
    
    # Sort racers using randomized quicksort with metrics tracking
    sorted_racers, complexity_metrics = randomized_quicksort(
        racers_to_sort, 
        track_metrics=True
    )
    
    # Find median racer
    median_racer = find_median(original_racers)
    
    # Return JSON response with metrics
    return jsonify({
        'original': original_racers,
        'sorted': sorted_racers,
        'median': median_racer,
        'metrics': complexity_metrics
    })


if __name__ == '__main__':
    app.run(debug=True, port=5000)
