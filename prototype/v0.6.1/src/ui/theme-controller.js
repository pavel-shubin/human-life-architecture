const STORAGE_KEY = 'architecture-human-life-theme';
const THEMES = ['light', 'dark'];
const THEME_LABELS = {
  light: 'Светло-бежевая тема',
  dark: 'Тёмная тема',
};

/** Управляет переключением и сохранением цветовой темы интерфейса. */
export class ThemeController {
  constructor(buttons) {
    this.buttons = buttons.filter(Boolean);
    this.theme = this.readSavedTheme();

    this.buttons.forEach((button) => {
      button.addEventListener('click', () => this.toggle());
    });

    this.apply();
  }

  readSavedTheme() {
    try {
      const savedTheme = window.localStorage.getItem(STORAGE_KEY);
      return THEMES.includes(savedTheme) ? savedTheme : 'light';
    } catch {
      return 'light';
    }
  }

  toggle() {
    this.theme = this.theme === 'light' ? 'dark' : 'light';
    this.apply();
  }

  apply() {
    document.body.dataset.theme = this.theme;
    document.querySelector('meta[name="theme-color"]')?.setAttribute(
      'content',
      this.theme === 'dark' ? '#191b19' : '#f3f0e8',
    );

    try {
      window.localStorage.setItem(STORAGE_KEY, this.theme);
    } catch {
      // Переключение темы работает и без доступа к localStorage.
    }

    const nextTheme = this.theme === 'light' ? 'Тёмная тема' : 'Светло-бежевая тема';
    this.buttons.forEach((button) => {
      button.setAttribute('aria-label', `Включить оформление: ${nextTheme}`);
      button.setAttribute('aria-pressed', String(this.theme === 'dark'));
      const label = button.querySelector('[data-theme-label]');
      if (label) label.textContent = nextTheme;
    });

    document.dispatchEvent(new CustomEvent('themechange', { detail: { theme: this.theme } }));
  }
}
