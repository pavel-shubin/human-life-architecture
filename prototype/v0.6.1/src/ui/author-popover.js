import { authors } from '../data/content.js';

const getElement = (id) => {
  const element = document.getElementById(id);
  if (!element) throw new Error(`Не найден элемент карточки автора: #${id}`);
  return element;
};

/**
 * Displays a compact author profile without leaving the current article.
 * Data lookup, content rendering, focus handling and positioning stay here;
 * navigation to the full profile is delegated through onDetails.
 */
export class AuthorPopover {
  constructor({ onDetails }) {
    this.dialog = getElement('authorPopover');
    this.backdrop = getElement('popoverBackdrop');
    this.closeButton = getElement('popoverClose');
    this.detailsButton = getElement('authorDetails');
    this.onDetails = onDetails;
    this.activeAuthor = null;
    this.lastTrigger = null;
    this.triggerSupportsExpansion = false;

    this.closeButton.addEventListener('click', () => this.close());
    this.backdrop.addEventListener('click', () => this.close());
    this.detailsButton.addEventListener('click', () => this.openDetails());
    document.addEventListener('keydown', (event) => this.handleKeydown(event));
    window.addEventListener('resize', () => this.reposition());
    window.addEventListener('scroll', () => this.reposition(), { passive: true });
  }

  open(authorId, trigger = document.activeElement) {
    const author = authors.find((item) => item.id === authorId);
    if (!author) return;

    if (!this.dialog.hidden && this.activeAuthor?.id === authorId && this.lastTrigger === trigger) {
      this.close();
      return;
    }
    if (!this.dialog.hidden) this.close({ restoreFocus: false });

    this.activeAuthor = author;
    this.lastTrigger = trigger;
    this.triggerSupportsExpansion = Boolean(trigger?.hasAttribute('data-author'));
    this.renderAuthor(author);
    this.dialog.hidden = false;
    this.backdrop.hidden = false;
    document.body.classList.add('has-open-popover');
    if (this.triggerSupportsExpansion) this.lastTrigger.setAttribute('aria-expanded', 'true');

    requestAnimationFrame(() => {
      this.reposition();
      this.closeButton.focus();
    });
  }

  renderAuthor(author) {
    getElement('popoverName').textContent = author.name;
    getElement('popoverYears').textContent = `${author.years} · ${author.field}`;
    getElement('popoverTradition').textContent = author.tradition;
    getElement('popoverBio').textContent = author.biography;
    getElement('popoverRelatedBooks').textContent = author.relatedBooks;
    const portrait = getElement('popoverPortrait');
    portrait.replaceChildren();
    if (author.portrait?.src) {
      const image = document.createElement('img');
      image.src = author.portrait.src;
      image.alt = `${author.name} — ${author.portrait.label || 'портрет'}`;
      image.loading = 'lazy';
      portrait.append(image);
      if (author.portrait.label) {
        const disclosure = document.createElement('span');
        disclosure.className = author.portrait.type === 'ai_reconstruction' ? 'portrait-disclosure' : 'portrait-historical-disclosure';
        disclosure.textContent = author.portrait.label;
        portrait.append(disclosure);
      }
    } else {
      const initials = document.createElement('span');
      initials.textContent = author.initials;
      portrait.append(initials);
    }

    this.renderList(getElement('popoverIdeas'), author.ideas);
    this.renderList(getElement('popoverWorks'), author.works);
  }

  renderList(listElement, items) {
    const listItems = items.map((item) => {
      const listItem = document.createElement('li');
      listItem.textContent = item;
      return listItem;
    });
    listElement.replaceChildren(...listItems);
  }

  reposition() {
    if (this.dialog.hidden || !this.lastTrigger) return;

    if (window.matchMedia('(max-width: 760px)').matches) {
      this.dialog.style.left = '';
      this.dialog.style.top = '';
      this.dialog.style.transform = '';
      return;
    }

    const triggerRect = this.lastTrigger.getBoundingClientRect();
    const dialogRect = this.dialog.getBoundingClientRect();
    const margin = 20;
    const gap = 12;
    const left = Math.min(
      Math.max(margin, triggerRect.left),
      window.innerWidth - dialogRect.width - margin,
    );
    const roomBelow = window.innerHeight - triggerRect.bottom;
    const top = roomBelow >= dialogRect.height + gap
      ? triggerRect.bottom + gap
      : Math.max(margin, triggerRect.top - dialogRect.height - gap);

    this.dialog.style.left = `${left}px`;
    this.dialog.style.top = `${top}px`;
    this.dialog.style.transform = 'none';
  }

  openDetails() {
    if (!this.activeAuthor) return;
    const authorId = this.activeAuthor.id;
    this.close({ restoreFocus: false });
    this.onDetails(authorId);
  }

  close({ restoreFocus = true } = {}) {
    if (this.dialog.hidden) return;

    this.dialog.hidden = true;
    this.backdrop.hidden = true;
    document.body.classList.remove('has-open-popover');
    if (this.triggerSupportsExpansion) this.lastTrigger.setAttribute('aria-expanded', 'false');
    this.dialog.style.left = '';
    this.dialog.style.top = '';
    this.dialog.style.transform = '';

    if (restoreFocus && this.lastTrigger?.isConnected) this.lastTrigger.focus();
    this.activeAuthor = null;
    this.lastTrigger = null;
    this.triggerSupportsExpansion = false;
  }

  handleKeydown(event) {
    if (this.dialog.hidden) return;

    if (event.key === 'Escape') {
      this.close();
      return;
    }

    if (event.key === 'Tab') this.keepFocusInside(event);
  }

  keepFocusInside(event) {
    const focusableElements = [...this.dialog.querySelectorAll('button:not([disabled]), a[href], input:not([disabled])')];
    if (focusableElements.length === 0) return;

    const first = focusableElements[0];
    const last = focusableElements[focusableElements.length - 1];
    if (event.shiftKey && document.activeElement === first) {
      event.preventDefault();
      last.focus();
    } else if (!event.shiftKey && document.activeElement === last) {
      event.preventDefault();
      first.focus();
    }
  }
}
