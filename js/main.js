// Example: Load term list (call /api/terms, no need to write http://localhost:8000)
document.addEventListener('DOMContentLoaded', async () => {
    const term1Select = document.getElementById('term1');
    const term2Select = document.getElementById('term2');

    // Load terms (after Render deployment, /api/terms will map to Render domain automatically)
    try {
        const response = await fetch('/api/terms');  // Use relative API path directly
        const data = await response.json();
        if (data.status === 'success') {
            data.terms.forEach(term => {
                const opt1 = document.createElement('option');
                opt1.value = term;
                opt1.textContent = term;
                term1Select.appendChild(opt1);

                const opt2 = document.createElement('option');
                opt2.value = term;
                opt2.textContent = term;
                term2Select.appendChild(opt2);
            });
        }
    } catch (err) {
        alert('Failed to load terms: ' + err.message);
    }

    // Click test button: call /api/chi2/single
    document.getElementById('test-btn').addEventListener('click', async () => {
        const term1 = term1Select.value;
        const term2 = term2Select.value;
        try {
            const response = await fetch('/api/chi2/single', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({ term1, term2 })
            });
            const result = await response.json();
            // Display result (your business logic)
            document.getElementById('result-area').style.display = 'block';
            document.getElementById('result-area').textContent = JSON.stringify(result, null, 2);
        } catch (err) {
            alert('Test failed: ' + err.message);
        }
    });
});