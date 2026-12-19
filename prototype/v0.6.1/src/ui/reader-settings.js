const STORAGE_KEY = 'architecture-human-life-reading-preferences';

const DEFAULTS = Object.freeze({
  fontSize: 19,
  width: 780,
  warmth: 0,
  focusMode: false,
});

const WIDTH_LABELS = new Map([
  [680, 'Компактная'],
  [780, 'Обычная'],
  [920, 'Широкая'],
  [1040, 'Очень широкая'],
  [1120, 'Максимальная'],
]);

const READER_PALETTES = Object.freeze({
  light: {
    base: {
      page: [244, 241, 233],
      surface: [251, 249, 243],
      raised: [255, 253, 248],
      soft: [238, 234, 224],
      hover: [233, 228, 216],
    },
    warm: {
      page: [237, 223, 194],
      surface: [247, 236, 215],
      raised: [250, 241, 224],
      soft: [231, 218, 193],
      hover: [224, 209, 179],
    },
  },
  dark: {
    base: {
      page: [25, 27, 25],
      surface: [32, 35, 31],
      raised: [39, 43, 38],
      soft: [42, 47, 41],
      hover: [52, 58, 50],
    },
    warm: {
      page: [40, 35, 28],
      surface: [48, 42, 33],
      raised: [55, 47, 36],
      soft: [63, 52, 38],
      hover: [73, 60, 42],
    },
  },
});

/** Управляет пользовательскими настройками чтения и сохраняет их локально. */
export class ReaderSettings {
  constructor() {
    this.preferences = this.loadPreferences();
    this.bindEvents();
    this.apply();
  }

  loadPreferences() {
    try {
      const saved = JSON.parse(window.localStorage.getItem(STORAGE_KEY) || '{}');
      return this.validate({ ...DEFAULTS, ...saved });
    } catch {
      return { ...DEFAULTS };
    }
  }

  validate(values) {
    const allowedWidths = [...WIDTH_LABELS.keys()];
    const requestedWidth = Number(values.width);
    const legacyWidths = new Map([[860, 920], [680, 680], [780, 780]]);
    const width = legacyWidths.get(requestedWidth) ?? requestedWidth;
    return {
      fontSize: Math.min(28, Math.max(16, Number(values.fontSize) || DEFAULTS.fontSize)),
      width: allowedWidths.includes(width) ? width : DEFAULTS.width,
      warmth: Math.min(100, Math.max(0, Number(values.warmth) || 0)),
      focusMode: Boolean(values.focusMode),
    };
  }

  bindEvents() {
    document.addEventListener('click', (event) => this.handleClick(event));
    document.addEventListener('input', (event) => this.handleInput(event));
    document.addEventListener('change', (event) => this.handleInput(event));
    document.addEventListener('keydown', (event) => this.handleKeydown(event));
    document.addEventListener('themechange', () => this.applyWarmth());
  }

  handleClick(event) {
    if (this.preferences.focusMode && !event.target.closest('.article-main')) {
      this.closeFocusMode();
      return;
    }

    const panel = document.getElementById('readerSettingsPanel');
    const settingsToggle = event.target.closest('#readerSettingsToggle');
    if (panel && !panel.hidden && !event.target.closest('#readerSettingsPanel') && !settingsToggle) {
      panel.hidden = true;
      document.getElementById('readerSettingsToggle')?.setAttribute('aria-expanded', 'false');
    }
    if (settingsToggle) {
      const panel = document.getElementById('readerSettingsPanel');
      if (!panel) return;
      panel.hidden = !panel.hidden;
      settingsToggle.setAttribute('aria-expanded', String(!panel.hidden));
      return;
    }

    if (event.target.closest('#readerReset')) {
      this.preferences = { ...DEFAULTS };
      this.persist();
      this.apply();
      this.syncControls();
      return;
    }

    if (event.target.closest('#readerFocusToggle')) {
      this.preferences.focusMode = !this.preferences.focusMode;
      this.persist();
      this.apply();
      this.syncControls();
    }
  }

  handleInput(event) {
    const { id, value } = event.target;
    if (id === 'readerFontSize') this.preferences.fontSize = Number(value);
    else if (id === 'readerWidth') this.preferences.width = Number(value);
    else if (id === 'readerWarmth') this.preferences.warmth = Number(value);
    else return;

    this.preferences = this.validate(this.preferences);
    this.persist();
    this.apply();
    this.syncControls();
  }

  handleKeydown(event) {
    if (event.key === 'Escape') {
      if (this.preferences.focusMode) {
        this.closeFocusMode();
        return;
      }

      const panel = document.getElementById('readerSettingsPanel');
      const toggle = document.getElementById('readerSettingsToggle');
      if (panel && !panel.hidden) {
        panel.hidden = true;
        toggle?.setAttribute('aria-expanded', 'false');
        toggle?.focus();
      }
    }
  }

  closeFocusMode() {
    if (!this.preferences.focusMode) return;
    this.preferences.focusMode = false;
    this.persist();
    this.apply();
    this.syncControls();
    document.getElementById('readerFocusToggle')?.focus();
  }

  persist() {
    try {
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(this.preferences));
    } catch {
      // Настройки остаются активными до закрытия вкладки, даже без localStorage.
    }
  }

  apply() {
    const root = document.documentElement;
    root.style.setProperty('--reader-font-size', `${this.preferences.fontSize}px`);
    root.style.setProperty('--reader-width', `${this.preferences.width}px`);
    document.body.classList.toggle('reading-focus-mode', this.preferences.focusMode);
    document.body.classList.toggle('reader-wide-layout', this.preferences.width >= 920);

    const focusToggle = document.getElementById('readerFocusToggle');
    if (focusToggle) {
      focusToggle.setAttribute('aria-pressed', String(this.preferences.focusMode));
      focusToggle.textContent = this.preferences.focusMode ? 'Вернуть навигацию' : 'Сосредоточиться';
    }

    this.applyWarmth();
    this.syncControls();
  }

  applyWarmth() {
    const theme = document.body.dataset.theme === 'dark' ? 'dark' : 'light';
    const palette = READER_PALETTES[theme];
    const amount = this.preferences.warmth / 100;
    const cssVariables = {
      page: '--page',
      surface: '--surface',
      raised: '--surface-raised',
      soft: '--surface-soft',
      hover: '--surface-hover',
    };

    Object.entries(cssVariables).forEach(([key, variable]) => {
      const base = palette.base[key];
      const warm = palette.warm[key];
      const color = base.map((channel, index) => (
        Math.round(channel + (warm[index] - channel) * amount)
      ));
      document.body.style.setProperty(variable, `rgb(${color.join(' ')})`);
    });

    // Область статьи использует те же переменные, что и остальные поверхности сайта.
    document.body.style.setProperty('--reader-surface', 'var(--surface-raised)');
  }

  syncControls() {
    const values = {
      readerFontSize: this.preferences.fontSize,
      readerWidth: this.preferences.width,
      readerWarmth: this.preferences.warmth,
    };

    Object.entries(values).forEach(([id, value]) => {
      const control = document.getElementById(id);
      if (control) control.value = String(value);
    });

    const focusToggle = document.getElementById('readerFocusToggle');
    if (focusToggle) {
      focusToggle.setAttribute('aria-pressed', String(this.preferences.focusMode));
      focusToggle.textContent = this.preferences.focusMode ? 'Вернуть навигацию' : 'Сосредоточиться';
    }

    const fontSizeValue = document.getElementById('readerFontSizeValue');
    const widthValue = document.getElementById('readerWidthValue');
    const warmthValue = document.getElementById('readerWarmthValue');
    if (fontSizeValue) fontSizeValue.textContent = `${this.preferences.fontSize} px`;
    if (widthValue) widthValue.textContent = WIDTH_LABELS.get(this.preferences.width) || 'Обычная';
    if (warmthValue) warmthValue.textContent = `${this.preferences.warmth}%`;
  }
}
