// I collegamenti aprono gli approfondimenti necessari prima di scorrere.
(() => {
    const index = document.querySelector('.guide-index');
    const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

    // Apertura esplicita: i capitoli vicini non si spostano al passaggio del mouse
    // o quando si segue un collegamento. Ogni freccia gestisce il proprio elenco.
    index?.querySelectorAll('.index-chapter').forEach(chapter => {
        const button = chapter.querySelector('.index-toggle');
        const list = chapter.querySelector('.index-subtopics');
        if (!button || !list) return;
        const setExpanded = expanded => {
            list.hidden = !expanded;
            button.setAttribute('aria-expanded', String(expanded));
        };
        setExpanded(false);
        button.hidden = false;
        button.addEventListener('click', () => setExpanded(list.hidden));
        chapter.addEventListener('keydown', event => {
            if (event.key !== 'Escape' || list.hidden) return;
            event.preventDefault();
            setExpanded(false);
            button.focus();
        });
    });

    function findTarget(hash) {
        if (!hash || hash === '#') return null;
        try { return document.getElementById(decodeURIComponent(hash.slice(1))); }
        catch { return null; }
    }

    function reveal(target) {
        for (let node = target; node; node = node.parentElement) {
            if (node instanceof HTMLDetailsElement) node.open = true;
        }
    }

    function navigate(target, { focus = false, smooth = false } = {}) {
        reveal(target);
        if (focus) {
            const focusTarget = target instanceof HTMLDetailsElement ? target.querySelector('summary') : target;
            if (!focusTarget.hasAttribute('tabindex') && !focusTarget.matches('a,button,summary,input')) {
                focusTarget.setAttribute('tabindex', '-1');
            }
            focusTarget.focus({ preventScroll: true });
        }
        target.scrollIntoView({ behavior: smooth && !reducedMotion.matches ? 'smooth' : 'instant', block: 'start' });
    }

    document.addEventListener('click', (event) => {
        const link = event.target.closest('a[href^="#"]');
        if (!link || event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
        const target = findTarget(link.hash);
        if (!target) return;
        event.preventDefault();
        event.stopImmediatePropagation();
        if (target === index && window.JWTimeManualIndex?.open()) return;
        window.JWTimeManualIndex?.close();
        if (location.hash !== link.hash) history.pushState(null, '', link.hash);
        navigate(target, { focus: true, smooth: true });
    }, true);

    const restoreHash = () => {
        const target = findTarget(location.hash);
        if (target === index && window.JWTimeManualIndex?.open()) return;
        if (target) navigate(target);
    };
    window.addEventListener('hashchange', restoreHash);
    if (document.readyState === 'complete') restoreHash();
    else window.addEventListener('load', restoreHash, { once: true });

    // La stampa include anche le spiegazioni chiuse; dopo la stampa si ripristina la lettura.
    let printState = [];
    window.addEventListener('beforeprint', () => {
        printState = Array.from(document.querySelectorAll('main details'), detail => [detail, detail.open]);
        printState.forEach(([detail]) => { detail.open = true; });
    });
    window.addEventListener('afterprint', () => {
        printState.forEach(([detail, open]) => { detail.open = open; });
        printState = [];
    });
})();
