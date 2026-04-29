document.addEventListener("htmx:configRequest", function (event) {
    const csrfMeta = document.querySelector('meta[name="csrf-token"]');
    if (csrfMeta && csrfMeta.content) {
        event.detail.xhr.setRequestHeader("X-CSRF-Token", csrfMeta.content);
    }
});

(async function refreshIfNearExpiry() {
    try {
        const response = await fetch("/api/session/info", { credentials: "include" });
        if (!response.ok) {
            return;
        }

        const session = await response.json();
        const expiresAt = new Date(session.expires_at).getTime();
        const remaining = expiresAt - Date.now();
        if (remaining < 5 * 60 * 1000) {
            await fetch("/auth/refresh", {
                method: "POST",
                credentials: "include",
                headers: {
                    "X-CSRF-Token": document.querySelector('meta[name="csrf-token"]').content,
                },
            });
        }
    } catch (_err) {
        // Quiet failure keeps page functional even when auth endpoints are unavailable.
    }
})();
