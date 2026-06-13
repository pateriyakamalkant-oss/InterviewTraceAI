console.log("InterviewTraceAI Loaded");

let tabSwitchCount = 0;
let lastActiveUrl = "";

function getCategory(url) {
    if (!url) return "Unknown";

    const normalSites = [
        "github.com",
        "leetcode.com",
        "geeksforgeeks.org",
        "hackerrank.com",
        "w3schools.com"
    ];

    for (let site of normalSites) {
        if (url.includes(site)) {
            return "Normal";
        }
    }

    return "Suspicious";
}

function shouldTrack(url) {
    if (!url) return false;

    if (url.startsWith("chrome://")) return false;
    if (url.startsWith("chrome-extension://")) return false;
    if (url.startsWith("edge://")) return false;
    if (url.startsWith("about:")) return false;

    if (url.includes("127.0.0.1")) return false;
    if (url.includes("localhost")) return false;

    return true;
}

function saveActivity(url, category) {
    if (!shouldTrack(url)) {
        return;
    }

    fetch("http://127.0.0.1:8000/api/start-session/", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            website: url,
            category: category,
            duration: 0
        })
    })
    .then(response => response.json())
    .then(data => console.log("Saved:", data))
    .catch(error => console.log(error));
}

chrome.tabs.onActivated.addListener(function(activeInfo) {
    tabSwitchCount++;

    chrome.tabs.get(activeInfo.tabId, function(tab) {
        if (!tab || !shouldTrack(tab.url)) {
            return;
        }

        lastActiveUrl = tab.url;

        saveActivity(tab.url, getCategory(tab.url));

        if (tabSwitchCount > 5) {
            saveActivity(tab.url, "Frequent Tab Switching");
        }
    });
});

chrome.tabs.onUpdated.addListener(function(tabId, changeInfo, tab) {
    if (changeInfo.status === "complete" && tab.url && shouldTrack(tab.url)) {
        lastActiveUrl = tab.url;
    }
});

chrome.windows.onFocusChanged.addListener(function(windowId) {
    if (windowId === chrome.windows.WINDOW_ID_NONE) {
        if (lastActiveUrl) {
            saveActivity(lastActiveUrl, "Window Focus Lost");
        }
    }
});

chrome.runtime.onMessage.addListener(function(message) {
    if (!message || !shouldTrack(message.website)) {
        return;
    }

    if (message.type === "COPY_DETECTED") {
        saveActivity(message.website, "Copy Detected");
    }

    if (message.type === "PASTE_DETECTED") {
        saveActivity(message.website, "Paste Detected");
    }
});