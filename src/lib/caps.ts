// the site is lowercase by default (entropica.css). names and acronyms that
// keep their own capitals are wrapped in span.caps-in (text-transform: none,
// in brand.css). use with set:html; the text is escaped first.
const KEEP = ['SoBA', 'LEED', 'ASHRAE', 'NDA', 'PDF'];
const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const re = new RegExp(`\\b(${KEEP.join('|')})\\b`, 'g');
export const caps = (s: string) => esc(s).replace(re, '<span class="caps-in">$1</span>');
