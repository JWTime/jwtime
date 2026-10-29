/* Exercise the real shared script with DOM stubs; never load or render a page. */
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const source = fs.readFileSync(process.argv[2] || path.join(__dirname, '../js/main.js'), 'utf8');
class Element {
    constructor() { this.events = {}; this.attributes = {}; this.style = {}; this.children = []; }
    addEventListener(name, callback) { this.events[name] = callback; }
    setAttribute(name, value) { this.attributes[name] = value; }
    appendChild(child) { this.children.push(child); }
}
function fixture(language, dark, automatic = false) {
    const toggle = new Element(), pre = new Element();
    const code = {parentElement: pre, textContent: 'A & {raw}\n  B: 00:42'};
    const classes = new Set(), timers = [], copied = [];
    // A previously saved different language must not override the page being read.
    const storage = new Map([['jwtime-lang', language === 'fr' ? 'en' : 'fr'], ['jwtime-theme', automatic ? 'auto' : dark ? 'dark' : 'light']]);
    const document = {
        documentElement: {lang: language}, readyState: 'complete',
        body: {classList: {remove: (...values) => values.forEach(v => classes.delete(v)), add: v => classes.add(v), contains: v => classes.has(v)}},
        getElementById: id => id === 'theme-toggle' ? toggle : null,
        querySelector: () => null,
        querySelectorAll: selector => selector === 'pre code' ? [code] : [],
        createElement: () => new Element()
    };
    const systemListeners = [];
    const mediaQuery = {matches: dark, addEventListener: (_event, listener) => systemListeners.push(listener)};
    const window = {location: {pathname: `/${language || 'en'}/manual.html`, hostname: 'unit.invalid'}, matchMedia: () => mediaQuery};
    const context = {document, window,
        localStorage: {getItem: key => storage.get(key) || null, setItem: (key, value) => storage.set(key, value)},
        navigator: {clipboard: {writeText: text => { copied.push(text); return Promise.resolve(); }}},
        setTimeout: (callback, delay) => {timers.push({callback, delay});}, console};
    vm.runInNewContext(source, context, {filename: 'main.js'});
    return {toggle, pre, code, timers, copied, storage, classes,
        systemChange: nextDark => { mediaQuery.matches = nextDark; systemListeners.forEach(listener => listener({matches:nextDark})); }};
}
(async () => {
    const rows = [];
    for (const language of ['it','en','es','de','nl','fr','pt_BR','hu','pl','tl','ja','fr-FR','FR-ca','fr_CA','','french']) {
        const french = ['fr','fr-FR','FR-ca','fr_CA'].includes(language);
        for (const dark of [false,true]) {
            const f = fixture(language, dark);
            const initialTitle = french ? dark ? 'Passer au thème clair' : 'Passer au thème sombre' : dark ? 'Switch to light mode' : 'Switch to dark mode';
            assert.equal(f.toggle.attributes.title, initialTitle);
            assert.equal(f.classes.has(dark ? 'dark-theme' : 'light-theme'), true);
            f.toggle.events.click();
            assert.equal(f.classes.has(dark ? 'light-theme' : 'dark-theme'), true);
            assert.equal(f.storage.get('jwtime-theme'), dark ? 'light' : 'dark');
            assert.notEqual(f.toggle.attributes.title, initialTitle);
            const button = f.pre.children[0];
            assert.equal(button.textContent, french ? 'Copier' : 'Copy');
            button.events.click();
            assert.equal(button.textContent, french ? 'Copier' : 'Copy');
            await Promise.resolve();
            assert.equal(f.copied[0], f.code.textContent);
            assert.equal(button.textContent, french ? 'Copié !' : 'Copied!');
            assert.equal(f.timers.length, 1);
            assert.equal(f.timers[0].delay, 2000);
            f.timers[0].callback();
            assert.equal(button.textContent, french ? 'Copier' : 'Copy');
            rows.push({language, initialDark:dark, french, passed:true});
            const automatic = fixture(language, dark, true);
            const originalTitle = automatic.toggle.attributes.title;
            automatic.systemChange(!dark);
            assert.equal(automatic.classes.has(dark ? 'light-theme' : 'dark-theme'), true);
            assert.notEqual(automatic.toggle.attributes.title, originalTitle, 'Automatic OS change must refresh the action title');
            assert.equal(automatic.storage.get('jwtime-theme'), 'auto');
            automatic.toggle.events.click();
            const selectedTitle = automatic.toggle.attributes.title;
            automatic.systemChange(!dark);
            assert.equal(automatic.classes.has(dark ? 'dark-theme' : 'light-theme'), true);
            assert.equal(automatic.toggle.attributes.title, selectedTitle);
            assert.equal(automatic.storage.get('jwtime-theme'), dark ? 'dark' : 'light');
            rows.push({language, initialDark:dark, french, automatic:true, passed:true});
        }
    }
    console.log(JSON.stringify({ok:true,cases:rows.length,rows,browser:false,rendering:false,network:false}));
})().catch(error => {console.error(error); process.exitCode = 1;});
