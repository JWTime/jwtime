// Un solo indice e una sola navigazione: cambiano posizione, non contenuto.
(() => {
    const narrow = window.matchMedia('(max-width: 980px)');
    const panels = [];
    const header = document.querySelector('.site-header');
    function updateHeaderOffset() {
        if (!header) return;
        document.body.style.setProperty('--site-header-height', `${Math.ceil(header.getBoundingClientRect().height)}px`);
    }
    // Copre anche variazioni di testo, zoom e altezza della barra dopo il caricamento.
    if (header) new ResizeObserver(updateHeaderOffset).observe(header);
    function attachDrawer(content, button, dialog) {
        if (!content || !button || !dialog || typeof dialog.showModal !== 'function') return;
        const home = document.createComment('Posizione della navigazione su schermi ampi');
        content.before(home);
        const close = () => {
            if (dialog.open) dialog.close();
            button.setAttribute('aria-expanded', 'false');
            document.body.classList.toggle('site-drawer-open', panels.some(panel => panel.dialog.open));
            // Lo scorrimento verso un capitolo deve usare la geometria dopo la chiusura.
            updateHeaderOffset();
        };
        const open = () => {
            if (!narrow.matches) return;
            panels.forEach(panel => panel.close());
            dialog.showModal();
            button.setAttribute('aria-expanded', 'true');
            document.body.classList.add('site-drawer-open');
        };
        button.addEventListener('click', open);
        dialog.querySelector('[data-close-drawer]').addEventListener('click', close);
        dialog.addEventListener('close', close);
        dialog.addEventListener('keydown', event => {
            if (event.key !== 'Tab') return;
            const controls = [...dialog.querySelectorAll('a[href],button:not([disabled]),summary')].filter(node => {
                const closed = node.closest('details:not([open])');
                return node.getClientRects().length && (!closed || closed.querySelector('summary') === node);
            });
            const first = controls[0], last = controls[controls.length - 1];
            if (event.shiftKey && document.activeElement === first) {
                event.preventDefault();
                last?.focus();
            } else if (!event.shiftKey && document.activeElement === last) {
                event.preventDefault();
                first?.focus();
            }
        });
        // Clic sulla zona scura, mai sui margini interni del pannello.
        dialog.addEventListener('click', event => {
            const bounds = dialog.getBoundingClientRect();
            if (event.target === dialog && (event.clientX < bounds.left || event.clientX > bounds.right || event.clientY < bounds.top || event.clientY > bounds.bottom)) close();
        });
        panels.push({ content, button, dialog, home, open, close });
    }
    attachDrawer(document.querySelector('.site-nav'), document.getElementById('site-menu-button'), document.getElementById('site-menu-drawer'));
    attachDrawer(document.querySelector('.guide-sidebar'), document.getElementById('guide-index-button'), document.getElementById('guide-index-drawer'));
    function updateLayout() {
        panels.forEach(panel => {
            const hadFocus = panel.dialog.contains(document.activeElement);
            panel.close();
            if (narrow.matches) panel.dialog.append(panel.content);
            else panel.home.after(panel.content);
            panel.button.hidden = !narrow.matches;
            if (hadFocus) {
                const target = narrow.matches ? panel.button : panel.content.querySelector('a');
                target?.focus({ preventScroll: true });
            }
        });
        updateHeaderOffset();
    }
    if (panels.length) document.body.classList.add('site-navigation-ready');
    narrow.addEventListener('change', updateLayout);
    updateLayout();
    // Espone solo le operazioni necessarie ai collegamenti interni del manuale.
    window.JWTimeManualIndex = {
        open() {
            const panel = panels.find(item => item.dialog.id === 'guide-index-drawer');
            if (!panel || !narrow.matches) return false;
            panel.open();
            return true;
        },
        close() { panels.filter(item => item.dialog.id === 'guide-index-drawer').forEach(panel => panel.close()); }
    };
    document.addEventListener('click', event => {
        document.querySelectorAll('.site-language[open]').forEach(list => {
            if (!list.contains(event.target)) list.open = false;
        });
    });
    document.addEventListener('keydown', event => {
        if (event.key !== 'Escape') return;
        const language = event.target.closest('.site-language[open]');
        if (language) {
            event.preventDefault();
            language.open = false;
            language.querySelector('summary').focus();
        }
    });
})();
