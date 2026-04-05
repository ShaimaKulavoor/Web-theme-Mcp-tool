// content.js

(function () {
    if (window.__MCP_ALREADY_INJECTED__) return;
    window.__MCP_ALREADY_INJECTED__ = true;

    chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {

        if (request.type === "GET_DOM") {
            try {
                const elements = [];

                document.querySelectorAll("*").forEach((el) => {
                    const style = window.getComputedStyle(el);

                    elements.push({
                        tag: el.tagName,
                        text: el.innerText?.slice(0, 30),
                        styles: {
                            color: style.color,
                            backgroundColor: style.backgroundColor
                        }
                    });
                });

                sendResponse({
                    url: window.location.href,
                    elements: elements.slice(0, 50)
                });

            } catch (err) {
                console.error(err);
                sendResponse({});
            }

            return true; // ✅ critical
        }
    });
})();