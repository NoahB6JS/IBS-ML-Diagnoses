
const form = document.getElementById('form');
const done = document.getElementById('done');
const resultEl = document.getElementById('result');
const msgEl = document.getElementById('msg');
const probabilitiesEl = document.getElementById('probabilities');
const graph = document.getElementById('probability-graph');

form.addEventListener('submit', async e => {
    e.preventDefault();

    const data = Object.fromEntries(new FormData(form));

    for (const key in data) {
        if (key !== 'sex') data[key] = Number(data[key]);
    }

    form.style.display = 'none';
    done.style.display = 'block';

    msgEl.textContent = 'Working...';
    resultEl.textContent = '';
    probabilitiesEl.innerHTML = '';
    graph.removeAttribute('src');

    try {
        const response = await fetch('/submit', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });

        if (!response.ok) {
            throw new Error(`Server error: ${response.status}`);
        }

        const result = await response.json();

        // Display diagnosis
        msgEl.textContent = 'Your result:';
        resultEl.textContent = result.result;

        // Display probabilities
        for (const [category, probability] of Object.entries(result.probabilities)) {
            const p = document.createElement('p');
            p.textContent = `${category}: ${probability}%`;
            probabilitiesEl.appendChild(p);
        }

        // Display graph
        graph.src = result.graph_url + '?t=' + Date.now();

    } catch (error) {
        console.error(error);
        msgEl.textContent = 'Something went wrong: ' + error.message;
    }
});
