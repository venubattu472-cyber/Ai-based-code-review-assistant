document.getElementById('review-btn').addEventListener('click', async () => {
    const code = document.getElementById('code-input').value;
    
    if (!code.trim()) {
        alert('Please enter some code to review');
        return;
    }

    try {
        const response = await fetch('/api/review', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ code })
        });

        const result = await response.json();
        
        // Display results
        document.getElementById('complexity-score').innerHTML = 
            `<strong>Complexity Score:</strong> ${result.complexity}`;
        document.getElementById('review-text').innerHTML = 
            `<strong>Review:</strong> ${result.review}`;
        document.getElementById('suggestions').innerHTML = 
            `<strong>Suggestions:</strong> ${result.suggestions}`;
            
    } catch (error) {
        console.error('Error:', error);
        alert('Failed to get review. Please try again.');
    }
});