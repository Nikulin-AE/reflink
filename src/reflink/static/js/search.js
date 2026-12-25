(() => {
    const form = document.getElementById("search-form");
    if (!form) {
        return;
    }

    const applyFilter = (input) => {
        const list = document.getElementById(input.dataset.filterList);
        if (!list) {
            return;
        }
        const needle = input.value.trim().toLowerCase();
        list.querySelectorAll("[data-filter-text]").forEach((option) => {
            const haystack = (option.dataset.filterText || "").toLowerCase();
            option.hidden = Boolean(needle) && !haystack.includes(needle);
        });
        list.querySelectorAll("[data-filter-group]").forEach((group) => {
            const visible = [...group.querySelectorAll("[data-filter-text]")].some(
                (option) => !option.hidden,
            );
            group.hidden = !visible;
        });
    };

    form.querySelectorAll("[data-filter-list]").forEach((input) => {
        input.addEventListener("input", () => applyFilter(input));
    });
})();
