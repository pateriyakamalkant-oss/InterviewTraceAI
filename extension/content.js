console.log("InterviewTraceAI Content Script Loaded");

document.addEventListener("copy", function () {
    chrome.runtime.sendMessage({
        type: "COPY_DETECTED",
        website: window.location.hostname
    });
});

document.addEventListener("paste", function () {
    chrome.runtime.sendMessage({
        type: "PASTE_DETECTED",
        website: window.location.hostname
    });
});

window.addEventListener("blur", function () {
    chrome.runtime.sendMessage({
        type: "WINDOW_FOCUS_LOST",
        website: window.location.hostname
    });
});

document.addEventListener("visibilitychange", function () {
    if (document.hidden) {
        chrome.runtime.sendMessage({
            type: "WINDOW_FOCUS_LOST",
            website: window.location.hostname
        });
    }
});