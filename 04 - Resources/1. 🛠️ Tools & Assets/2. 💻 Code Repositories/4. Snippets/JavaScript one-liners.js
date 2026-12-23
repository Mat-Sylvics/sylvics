// Small JavaScript answers to everyday questions about lists, text and dates. Paste into the browser console to try.

const sum = (xs) => xs.reduce((a, b) => a + b, 0);
const average = (xs) => (xs.length ? sum(xs) / xs.length : 0);
const unique = (xs) => [...new Set(xs)];
const groupBy = (xs, key) => xs.reduce((g, x) => ((g[x[key]] ||= []).push(x), g), {});
const sortBy = (xs, key) => [...xs].sort((a, b) => (a[key] > b[key] ? 1 : a[key] < b[key] ? -1 : 0));
const chunk = (xs, n) => Array.from({ length: Math.ceil(xs.length / n) }, (_, i) => xs.slice(i * n, i * n + n));

const slugify = (s) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
const capitalise = (s) => s.charAt(0).toUpperCase() + s.slice(1);

const isoDate = (d = new Date()) => d.toISOString().slice(0, 10);              // 2025-12-31
const daysBetween = (a, b) => Math.round((new Date(b) - new Date(a)) / 86400000);
const addDays = (d, n) => new Date(new Date(d).getTime() + n * 86400000);

const copy = (text) => navigator.clipboard.writeText(text);
const wait = (ms) => new Promise((r) => setTimeout(r, ms));

// sum([1, 2, 3]) -> 6   ·   slugify("Café au lait!") -> "cafe-au-lait"   ·   daysBetween("2025-01-01", "2025-12-31") -> 364
