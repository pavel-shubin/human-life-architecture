/** Управляет выдвижной боковой навигацией на широких и мобильных экранах. */
export class SidebarController {
  constructor({ sidebar, toggleButton, closeButton, backdrop }) {
    this.sidebar = sidebar;
    this.toggleButton = toggleButton;
    this.closeButton = closeButton;
    this.backdrop = backdrop;
    this.mediaQuery = window.matchMedia('(max-width: 900px)');
    this.isOpen = !this.mediaQuery.matches;

    this.bindEvents();
    this.apply();
  }

  bindEvents() {
    this.toggleButton.addEventListener('click', () => this.toggle());
    this.closeButton.addEventListener('click', () => this.close());
    this.backdrop.addEventListener('click', () => this.close());
    document.addEventListener('keydown', (event) => this.handleKeydown(event));
    this.mediaQuery.addEventListener('change', () => {
      this.isOpen = !this.mediaQuery.matches;
      this.apply();
    });
  }

  toggle() {
    this.isOpen = !this.isOpen;
    this.apply();
  }

  close({ restoreFocus = true } = {}) {
    this.isOpen = false;
    this.apply();
    if (restoreFocus) this.toggleButton.focus();
  }

  closeAfterNavigation() {
    if (this.mediaQuery.matches) this.close({ restoreFocus: false });
  }

  apply() {
    const isMobile = this.mediaQuery.matches;
    document.body.classList.toggle('sidebar-open', isMobile && this.isOpen);
    document.body.classList.toggle('sidebar-collapsed', !isMobile && !this.isOpen);
    document.body.classList.toggle('sidebar-visible', this.isOpen);
    this.backdrop.hidden = !(isMobile && this.isOpen);
    this.toggleButton.setAttribute('aria-expanded', String(this.isOpen));
    this.toggleButton.setAttribute(
      'aria-label',
      this.isOpen ? 'Скрыть боковое меню' : 'Открыть боковое меню',
    );
    this.sidebar.setAttribute('aria-hidden', String(!this.isOpen));
    this.sidebar.inert = !this.isOpen;
  }

  handleKeydown(event) {
    if (event.key === 'Escape' && this.isOpen && this.mediaQuery.matches) {
      this.close();
      this.toggleButton.focus();
    }
  }
}
