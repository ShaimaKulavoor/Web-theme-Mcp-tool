const applyButton = document.getElementById("apply");

applyButton.addEventListener("click", async () => {
    const input = document.getElementById("command").value.trim();

    if (!input) {
        alert("Enter a command");
        return;
    }

    chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
        if (!tabs || tabs.length === 0 || !tabs[0].id) {
            alert("No active tab found.");
            return;
        }

        const tabId = tabs[0].id;

        chrome.scripting.executeScript({
            target: { tabId },
            files: ["content.js"]
        }, () => {
            if (chrome.runtime.lastError) {
                console.error("Script injection failed:", chrome.runtime.lastError.message);
                alert("content.js injection failed. Reload and retry.");
                return;
            }

            chrome.tabs.sendMessage(tabId, { type: "GET_DOM" }, async (response) => {
                if (chrome.runtime.lastError) {
                    console.error("Shipping DOM failed:", chrome.runtime.lastError.message);
                    alert("Could not capture DOM info.");
                    return;
                }

                const ui_state = response || {};

                try {
                    const res = await fetch("http://127.0.0.1:5000/process", {
                        method: "POST",
                        headers: { "Content-Type": "application/json" },
                        body: JSON.stringify({ input, ui_state }),
                    });

                    if (!res.ok) {
                        throw new Error(`Backend error ${res.status}`);
                    }

                    const data = await res.json();

                    if (!data || data.type !== "inject_js" || typeof data.script !== "string") {
                        throw new Error("Invalid backend response");
                    }

                    chrome.scripting.executeScript({
                        target: { tabId },
                        world: "MAIN",
                        func: (script) => {
                            try {
                                eval(script);
                            } catch (e) {
                                console.error("Execution error:", e);
                            }
                        },
                        args: [data.script],
                    });

                } catch (err) {
                    console.error("Backend process error:", err);
                    alert("Backend not reachable or returned invalid response.");
                }
            });
        });
    });
});