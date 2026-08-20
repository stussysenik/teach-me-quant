// Shared flashcard controller — EquiLibre / Notion Prep
// Include after lesson body content, before closing </body>

class FlashcardDeck {
  constructor(rootEl) {
    this.root = rootEl;
    this.cards = Array.from(rootEl.querySelectorAll('.flashcard'));
    this.shuffled = [...this.cards];
    this.currentIdx = 0;
    this.mode = 'all'; // 'all' | 'shuffle' | 'one-by-one'
    this.modeFilter = 'all'; // 'all' | 'l0' | 'l1' | etc
    this.init();
  }

  init() {
    // Add controls if not present
    if (!this.root.querySelector('.flashcard-controls')) {
      const controls = document.createElement('div');
      controls.className = 'flashcard-controls';
      controls.innerHTML = `
        <button data-action="show-all">Show All</button>
        <button data-action="shuffle">Shuffle</button>
        <button data-action="one-by-one">One by One</button>
        <button data-action="hide-all">Hide All</button>
      `;
      this.root.prepend(controls);

      // Add mastery level filter if there are tagged cards
      const hasTags = this.cards.some(c => c.querySelector('.fc-tag'));
      if (hasTags) {
        const levels = ['all', ...new Set(
          Array.from(this.cards).map(c => {
            const tag = c.querySelector('.fc-tag');
            return tag ? tag.textContent.trim().toLowerCase() : 'all';
          })
        )];
        const filterRow = document.createElement('div');
        filterRow.className = 'flashcard-controls';
        filterRow.style.marginTop = '-0.5rem';
        filterRow.innerHTML = levels.map(l =>
          `<button data-action="filter" data-level="${l}">${l.toUpperCase()}</button>`
        ).join(' ');
        this.root.insertBefore(filterRow, controls.nextSibling);
        this.filterBtns = filterRow.querySelectorAll('button');
      }
    }

    this.root.addEventListener('click', (e) => {
      const btn = e.target.closest('button');
      if (!btn) return;
      const action = btn.dataset.action;
      if (action === 'show-all') this.showAll();
      else if (action === 'shuffle') this.shuffle();
      else if (action === 'one-by-one') this.oneByOne();
      else if (action === 'hide-all') this.hideAll();
      else if (action === 'filter') this.filter(btn.dataset.level);
    });

    // Count
    const countEl = this.root.querySelector('.card-count');
    if (countEl) {
      countEl.textContent = `${this.cards.length} cards`;
    }
  }

  showAll() {
    this.mode = 'all';
    this.cards.forEach(c => { c.style.display = ''; c.querySelector('details').open = true; });
  }

  hideAll() {
    this.cards.forEach(c => { c.style.display = ''; c.querySelector('details').open = false; });
    this.mode = 'all';
  }

  shuffle() {
    this.shuffled = [...this.cards].sort(() => Math.random() - 0.5);
    this.currentIdx = 0;
    this.mode = 'shuffle';
    this.renderShuffle();
  }

  oneByOne() {
    this.shuffled = [...this.cards].sort(() => Math.random() - 0.5);
    this.currentIdx = 0;
    this.mode = 'one-by-one';
    this.renderOneByOne();
  }

  filter(level) {
    this.modeFilter = level;
    this.cards.forEach(c => {
      const tag = c.querySelector('.fc-tag');
      const cardLevel = tag ? tag.textContent.trim().toLowerCase() : 'all';
      c.style.display = (level === 'all' || cardLevel === level) ? '' : 'none';
    });
    // Highlight active filter
    if (this.filterBtns) {
      this.filterBtns.forEach(b => {
        b.style.background = b.dataset.level === level ? 'var(--accent)' : '';
        b.style.color = b.dataset.level === level ? 'white' : '';
      });
    }
  }

  renderShuffle() {
    this.cards.forEach(c => { c.style.display = 'none'; });
    this.shuffled.forEach(c => { c.style.display = ''; c.querySelector('details').open = false; });
  }

  renderOneByOne() {
    this.cards.forEach((c, i) => {
      if (i === this.currentIdx) {
        c.style.display = '';
        c.querySelector('details').open = false;
      } else {
        c.style.display = 'none';
      }
    });
    // Add navigation
    this.removeNav();
    const nav = document.createElement('div');
    nav.className = 'flashcard-controls fc-nav';
    nav.innerHTML = `
      <button data-action="prev" ${this.currentIdx === 0 ? 'disabled' : ''}>← Prev</button>
      <span style="font-size:0.85rem;color:var(--muted);align-self:center;">
        ${this.currentIdx + 1} / ${this.shuffled.length}
      </span>
      <button data-action="next" ${this.currentIdx >= this.shuffled.length - 1 ? 'disabled' : ''}>Next →</button>
      <button data-action="reveal">Reveal</button>
    `;
    this.root.appendChild(nav);
    nav.addEventListener('click', (e) => {
      const btn = e.target.closest('button');
      if (!btn) return;
      if (btn.dataset.action === 'next' && this.currentIdx < this.shuffled.length - 1) {
        this.currentIdx++;
        this.renderOneByOne();
      } else if (btn.dataset.action === 'prev' && this.currentIdx > 0) {
        this.currentIdx--;
        this.renderOneByOne();
      } else if (btn.dataset.action === 'reveal') {
        const current = this.shuffled[this.currentIdx];
        if (current) current.querySelector('details').open = true;
      }
    });
  }

  removeNav() {
    const existing = this.root.querySelector('.fc-nav');
    if (existing) existing.remove();
  }
}

// Auto-init all decks on page load
document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('.flashcard-deck').forEach(el => new FlashcardDeck(el));
});
