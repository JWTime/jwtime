// Progressive enhancement: without JavaScript every section link stays visible.
(() => {
    const index = document.querySelector('#indice');
    if (!index) return;

    let active = null;
    const close = (item) => {
        clearTimeout(item.leaveTimer);
        item.list.hidden = true;
        item.button.setAttribute('aria-expanded', 'false');
        if (active === item) active = null;
    };
    const open = (item, fromHover) => {
        if (active && active !== item) close(active);
        clearTimeout(item.leaveTimer);
        item.fromHover = fromHover;
        item.list.hidden = false;
        item.button.setAttribute('aria-expanded', 'true');
        active = item;
    };

    index.querySelectorAll('.index-chapter').forEach((chapter) => {
        const button = chapter.querySelector('.index-toggle');
        const list = chapter.querySelector('.index-subtopics');
        const item = { chapter, button, list, fromHover: false, leaveTimer: null };
        close(item);
        button.hidden = false;

        chapter.querySelector('.index-chapter-row > a').addEventListener('pointermove', (event) => {
            if (event.pointerType !== 'mouse') return;
            // React to actual mouse movement, not layout shifts under a stationary pointer.
            if (active !== item) open(item, true);
        });
        chapter.addEventListener('pointerenter', () => {
            clearTimeout(item.leaveTimer);
        });
        chapter.addEventListener('pointerleave', () => {
            if (!item.fromHover) return;
            // Allow travel from the chapter title to its links without flicker.
            item.leaveTimer = setTimeout(() => {
                if (!chapter.contains(document.activeElement)) close(item);
            }, 180);
        });
        chapter.addEventListener('focusout', (event) => {
            if (item.fromHover && !chapter.contains(event.relatedTarget) && !chapter.matches(':hover')) close(item);
        });
        button.addEventListener('click', () => {
            if (list.hidden) open(item, false);
            else close(item);
        });
        chapter.addEventListener('keydown', (event) => {
            if (event.key !== 'Escape' || list.hidden) return;
            event.preventDefault();
            close(item);
            button.focus();
        });
    });

    index.addEventListener('click', (event) => {
        if (event.target.closest('a') && active) close(active);
    }, true); // Collapse before the site's smooth-scroll handler measures the target.
    document.addEventListener('click', (event) => {
        if (active && !active.chapter.contains(event.target)) close(active);
    });
})();
