/* fixture copy of the page head's theme selection (pages.THEME_INIT) */
var h = (location.hash.match(/theme=(light|dark)/) || [])[1];
if (h) { document.documentElement.dataset.theme = h; }
