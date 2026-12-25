
const form = document.getElementById("analysis-form");
const urlInput = document.getElementById("url-input");
const analyzeButton = document.getElementById("analyze-button");

const loading = document.getElementById("loading");
const results = document.getElementById("results");
const errorMessage = document.getElementById("error-message");

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const url = urlInput.value.trim();

    if (!url) {
        showError("Please enter a URL first.");
        return;
    }

    results.classList.add("hidden");
    errorMessage.classList.add("hidden");
    loading.classList.remove("hidden");
    analyzeButton.disabled = true;
    analyzeButton.textContent = "Investigating...";

    try {
        const response = await fetch("/analyze", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ url: url })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong.");
        }

        displayResults(data);

    } catch (error) {
        showError(error.message || "Could not connect to Santa Mousse.");
    } finally {
        loading.classList.add("hidden");
        analyzeButton.disabled = false;
        analyzeButton.innerHTML = 'Investigate <span>→</span>';
    }
});


function showError(message) {
    errorMessage.textContent = message;
    errorMessage.classList.remove("hidden");
}


function displayResults(data) {
    const riskElement = document.getElementById("risk-level");
    const meter = document.getElementById("risk-meter-fill");

    // Display the risk level
    riskElement.textContent = data.risk;
    riskElement.className = "risk-level " + data.risk.toLowerCase();

    // Display the numerical score
    document.getElementById("risk-score").textContent = data.score;

    // Display the investigated URL
    document.getElementById("target-url").textContent = data.url;

    // Update the risk meter (visual scale, not a probability)
    const meterWidth = Math.min((data.score / 15) * 100, 100);
    meter.style.width = meterWidth + "%";
    meter.className = data.risk.toLowerCase();

    // Display threat categories
    const categoriesList = document.getElementById("categories-list");
    categoriesList.replaceChildren();

    if (data.categories.length > 0) {
        data.categories.forEach(category => {
            const item = document.createElement("span");
            item.className = "category-item";
            item.textContent = category;
            categoriesList.appendChild(item);
        });
    } else {
        categoriesList.textContent = "No specific Christmas scam pattern identified.";
        categoriesList.className = "empty-result";
    }

    // Display investigation findings
    const findingsList = document.getElementById("findings-list");
    findingsList.replaceChildren();

    if (data.findings.length > 0) {
        data.findings.forEach(finding => {
            const item = document.createElement("div");
            item.className = "result-item";
            item.textContent = `+${finding.points} points — ${finding.message}`;
            findingsList.appendChild(item);
        });
    } else {
        findingsList.textContent = "No obvious suspicious indicators detected.";
        findingsList.className = "empty-result";
    }

    // Display security recommendations
    const recommendationsList = document.getElementById("recommendations-list");
    recommendationsList.replaceChildren();

    data.recommendations.forEach(recommendation => {
        const item = document.createElement("li");
        item.textContent = recommendation;
        recommendationsList.appendChild(item);
    });

    results.classList.remove("hidden");

    results.scrollIntoView({
        behavior: "smooth",
        block: "start"
    });
}
