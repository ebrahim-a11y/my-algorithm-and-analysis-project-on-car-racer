// DOM Elements
const startRaceBtn = document.getElementById('startRaceBtn');
const loadingDiv = document.getElementById('loading');
const resultsDiv = document.getElementById('results');
const originalRacersDiv = document.getElementById('originalRacers');
const sortedRacersDiv = document.getElementById('sortedRacersDiv');
const medianRacerDiv = document.getElementById('medianRacer');
const racerInputsDiv = document.getElementById('racerInputs');
const addRacerBtn = document.getElementById('addRacerBtn');
const randomBtn = document.getElementById('randomBtn');

// Event Listeners
startRaceBtn.addEventListener('click', startRace);
addRacerBtn.addEventListener('click', addRacerRow);
randomBtn.addEventListener('click', generateRandomRacers);

/**
 * Add a new racer input row
 */
function addRacerRow() {
    const newRow = document.createElement('div');
    newRow.className = 'racer-input-row';
    newRow.innerHTML = `
        <input type="text" class="racer-name-input" placeholder="Racer Name">
        <input type="number" class="racer-speed-input" placeholder="Speed" min="1" max="100">
        <button class="remove-racer-btn" onclick="removeRacer(this)">✕</button>
    `;
    racerInputsDiv.appendChild(newRow);
}

/**
 * Remove a racer input row
 */
function removeRacer(button) {
    const rows = racerInputsDiv.querySelectorAll('.racer-input-row');
    // Keep at least one row
    if (rows.length > 1) {
        button.parentElement.remove();
    } else {
        alert('You need at least one racer!');
    }
}

/**
 * Generate random racers with random names and speeds
 */
function generateRandomRacers() {
    const names = [
        "Lightning McQueen", "Speed Racer", "Turbo Tim", "Flash Gordon",
        "Rocket Rachel", "Nitro Nick", "Velocity Vince", "Dash Danny",
        "Blaze Betty", "Thunder Tom", "Storm Sarah", "Jet Jack",
        "Rapid Ray", "Swift Sam", "Quick Quinn", "Zoom Zoe"
    ];

    // Generate 8-12 random racers
    const numRacers = Math.floor(Math.random() * 5) + 8;

    // Clear existing inputs
    racerInputsDiv.innerHTML = '';

    // Shuffle and select random names
    const shuffled = names.sort(() => 0.5 - Math.random());
    const selectedNames = shuffled.slice(0, numRacers);

    // Create input rows with random values
    selectedNames.forEach(name => {
        const speed = Math.floor(Math.random() * 100) + 1;
        const row = document.createElement('div');
        row.className = 'racer-input-row';
        row.innerHTML = `
            <input type="text" class="racer-name-input" placeholder="Racer Name" value="${name}">
            <input type="number" class="racer-speed-input" placeholder="Speed" min="1" max="100" value="${speed}">
            <button class="remove-racer-btn" onclick="removeRacer(this)">✕</button>
        `;
        racerInputsDiv.appendChild(row);
    });
}

/**
 * Collect racer data from input fields
 */
function collectRacerData() {
    const rows = racerInputsDiv.querySelectorAll('.racer-input-row');
    const racers = [];

    rows.forEach(row => {
        const nameInput = row.querySelector('.racer-name-input');
        const speedInput = row.querySelector('.racer-speed-input');

        const name = nameInput.value.trim();
        const speed = parseInt(speedInput.value);

        // Validate inputs
        if (name && speed >= 1 && speed <= 100) {
            racers.push({ name, speed });
        }
    });

    return racers;
}

/**
 * Start a new race by fetching data from the backend
 */
async function startRace() {
    try {
        // Collect custom racer data
        const customRacers = collectRacerData();

        // Validate that we have at least one racer
        if (customRacers.length === 0) {
            alert('Please add at least one racer with a valid name and speed (1-100)!');
            return;
        }

        // Disable button and show loading
        startRaceBtn.disabled = true;
        loadingDiv.classList.remove('hidden');
        resultsDiv.classList.add('hidden');

        // Clear previous results
        originalRacersDiv.innerHTML = '';
        sortedRacersDiv.innerHTML = '';
        medianRacerDiv.innerHTML = '';

        // Send custom racer data to API
        const response = await fetch('/start_race', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ racers: customRacers })
        });

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();

        // Hide loading and show results
        loadingDiv.classList.add('hidden');
        resultsDiv.classList.remove('hidden');

        // Display all sections
        displayRacers(data.original, originalRacersDiv);
        displayRacers(data.sorted, sortedRacersDiv, true);
        displayMedian(data.median);

        // Re-enable button
        startRaceBtn.disabled = false;

    } catch (error) {
        console.error('Error starting race:', error);
        loadingDiv.classList.add('hidden');
        startRaceBtn.disabled = false;
        alert('Failed to start race. Please try again.');
    }
}

/**
 * Display racers in a grid
 * @param {Array} racers - Array of racer objects
 * @param {HTMLElement} container - Container element to append racers to
 * @param {boolean} isSorted - Whether this is the sorted results (to mark winner)
 */
function displayRacers(racers, container, isSorted = false) {
    racers.forEach((racer, index) => {
        const racerCard = createRacerCard(racer, isSorted && index === 0);

        // Add staggered animation delay
        racerCard.style.animationDelay = `${index * 0.05}s`;

        container.appendChild(racerCard);
    });
}

/**
 * Create a racer card element
 * @param {Object} racer - Racer object with name and speed
 * @param {boolean} isWinner - Whether this racer is the winner
 * @returns {HTMLElement} Racer card element
 */
function createRacerCard(racer, isWinner = false) {
    const card = document.createElement('div');
    card.className = `racer-card${isWinner ? ' winner' : ''}`;

    card.innerHTML = `
        <div class="racer-name">${racer.name}</div>
        <div class="racer-speed">
            <span class="speed-label">Speed:</span>
            <span class="speed-value">${racer.speed}</span>
        </div>
    `;

    return card;
}

/**
 * Display the median racer
 * @param {Object} median - Median racer object
 */
function displayMedian(median) {
    if (!median) {
        medianRacerDiv.innerHTML = '<p>No median racer found</p>';
        return;
    }

    const medianCard = document.createElement('div');
    medianCard.className = 'median-card';

    medianCard.innerHTML = `
        <div class="racer-name">${median.name}</div>
        <div class="racer-speed">
            <span class="speed-label">Speed:</span>
            <span class="speed-value">${median.speed}</span>
        </div>
    `;

    medianRacerDiv.appendChild(medianCard);
}
