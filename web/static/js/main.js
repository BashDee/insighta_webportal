document.addEventListener("htmx:configRequest", function (event) {
    const csrfMeta = document.querySelector('meta[name="csrf-token"]');
    if (csrfMeta?.content) {
        event.detail.xhr.setRequestHeader("X-CSRF-Token", csrfMeta.content);
    }
});

