
async function scanText() {
    const kind = document.getElementById("kind").value;
    const text = document.getElementById("text").value.trim();
    const button = document.getElementById("scanButton");
    const status = document.getElementById("status");
    const resultBox = document.getElementById("result");

    resultBox.hidden = true;

    if (!text) {
        status.textContent = "Please enter a URL or message.";
        return;
    }

    button.disabled = true;
    status.textContent = "Analyzing...";

    try {
        const response = await fetch("/scan", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ text, kind })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Request failed");
        }

        document.getElementById("level").textContent = data.level;
        document.getElementById("score").textContent = data.score;

        const fill = document.getElementById("barFill");
        fill.style.width = data.score + "%";
        fill.style.background =
            data.score >= 50 ? "#ef4444" :
            data.score >= 20 ? "#f59e0b" : "#22c55e";

        const list = document.getElementById("findings");
        list.replaceChildren();

        data.findings.forEach(function (finding) {
            const item = document.createElement("li");
            item.textContent = finding;
            list.appendChild(item);
        });

        resultBox.hidden = false;
        status.textContent =
            "Analysis complete. This is a heuristic risk assessment.";
    } catch (error) {
        status.textContent = "Error: " + error.message;
    } finally {
        button.disabled = false;
    }
}
