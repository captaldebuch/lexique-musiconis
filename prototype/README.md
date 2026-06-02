# Musiconis Lexicon Prototype

This directory contains a functional prototype of the Musiconis Lexicon digital interface.

## How to View
1. Open `index.html` in any modern web browser.
2. The interface will load the lexical data from `data.js`.

## Features
- **Faceted Search:** Filter 1,468 medieval musical terms by language (Latin, Oïl, Occitan) and category (Instruments, Performers, etc.).
- **Digital Humanities Aesthetic:** A parchment-inspired design optimized for scholarly readability.
- **Linked Data Ready:** Mockup links for OntoLex-Lemon, Musiconis iconographic fiches, and Wikidata alignments.

## Technical Notes
- Built with **React** and **Tailwind CSS** (via CDN).
- The data is embedded in `data.js` as a global variable to ensure it works when opened directly from the file system (bypassing CORS restrictions).
- **Interactive Graph:** Powered by **D3.js**.
