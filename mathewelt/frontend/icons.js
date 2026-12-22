// Linien-Symbole für die Kinderseite (seit 0.1.40, eigene Zeichnungen). Strich in currentColor, 24er-Raster.
const P = {
  start: '<path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V20h5v-6h4v6h5V9.5"/>',
  blitz: '<path d="M13 2 4 14h7l-1 8 9-12h-7l1-8Z"/>',
  ueben: '<path d="M4 20l1-4.5L16.5 4a2 2 0 0 1 2.8 0l.7.7a2 2 0 0 1 0 2.8L8.5 19 4 20Z"/><path d="m14.5 6 3.5 3.5"/>',
  sterne: '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9L12 3Z"/>',
  fortschritt: '<path d="M4 20V4"/><path d="M4 20h16"/><path d="m7 15 4-4 3 3 6-6"/><path d="M16 8h4v4"/>',
  mathe: '<rect x="4" y="3" width="16" height="18" rx="3"/><path d="M8 7h8"/><path d="M8 12h.01M12 12h.01M16 12h.01M8 16h.01M12 16h.01M16 16h.01"/>',
  deutsch: '<path d="M12 6.5C10 5 7 4.5 3 5v13c4-.5 7 0 9 1.5 2-1.5 5-2 9-1.5V5c-4-.5-7 0-9 1.5Z"/><path d="M12 6.5v13"/>',
  geografie: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3c2.5 2.5 3.8 5.5 3.8 9s-1.3 6.5-3.8 9c-2.5-2.5-3.8-5.5-3.8-9S9.5 5.5 12 3Z"/>',
  chemie: '<path d="M9 3h6"/><path d="M10 3v6L4.5 18.5A1.7 1.7 0 0 0 6 21h12a1.7 1.7 0 0 0 1.5-2.5L14 9V3"/><path d="M7 15h10"/>',
  physik: '<circle cx="12" cy="12" r="1.6"/><ellipse cx="12" cy="12" rx="9.5" ry="3.8"/><ellipse cx="12" cy="12" rx="9.5" ry="3.8" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="9.5" ry="3.8" transform="rotate(120 12 12)"/>',
  biologie: '<path d="M5 19c0-8 5-14 15-15 0 10-6 15-14 15"/><path d="M5 19 13 11"/>',
  englisch: '<path d="M4 5h9v9H8l-4 3V5Z"/><path d="M13 9h7v9l-3-2h-4v-7"/>',
  spanisch: '<path d="M4 5h9v9H8l-4 3V5Z"/><path d="M13 9h7v9l-3-2h-4v-7"/>',
  geschichte: '<path d="M4 21V9l2-2 2 2V6l2-2 2 2 2-2 2 2v3l2-2 2 2v12"/><path d="M4 21h16"/><path d="M10 21v-5h4v5"/>',
  ethik: '<path d="M12 3v18"/><path d="M5 21h14"/><path d="M4 7h16"/><path d="m4 7-2.5 6a3 3 0 0 0 5 0L4 7Z"/><path d="m20 7-2.5 6a3 3 0 0 0 5 0L20 7Z"/>',
  musik: '<path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/>',
  franzoesisch: '<path d="M4 5h9v9H8l-4 3V5Z"/><path d="M13 9h7v9l-3-2h-4v-7"/>',
  latein: '<path d="M3 21h18"/><path d="M4 7h16"/><path d="M12 3 4 7h16l-8-4Z"/><path d="M6 7v14M10 7v14M14 7v14M18 7v14"/>',
  russisch: '<path d="M4 5h9v9H8l-4 3V5Z"/><path d="M13 9h7v9l-3-2h-4v-7"/>',
  italienisch: '<path d="M4 5h9v9H8l-4 3V5Z"/><path d="M13 9h7v9l-3-2h-4v-7"/>',
  sozialkunde: '<circle cx="8" cy="8" r="3"/><circle cx="16" cy="8" r="3"/><path d="M2 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M14 14.3A6 6 0 0 1 22 20"/>',
  wirtschaft_recht: '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2"/><path d="M3 13h18"/>',
  informatik: '<path d="m8 8-4 4 4 4"/><path d="m16 8 4 4-4 4"/><path d="m14 5-4 14"/>',
  mnt: '<path d="M9 3h6"/><path d="M10 3v5l-5 9a2 2 0 0 0 1.7 3h10.6a2 2 0 0 0 1.7-3l-5-9V3"/>',
  mbi: '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M2 20h20"/>',
  fach: '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2V5Z"/><path d="M4 19a2 2 0 0 1 2-2h13v4H6a2 2 0 0 1-2-2Z"/>',
  hilfe: '<path d="M9 18h6"/><path d="M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3Z"/>',
  fertig: '<circle cx="12" cy="12" r="9"/><path d="m8 12.5 2.7 2.7L16 9.8"/>',
};

export function icon(name, cls = "lo-ico") {
  const body = P[name] || P.fach;
  return `<svg class="${cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${body}</svg>`;
}
