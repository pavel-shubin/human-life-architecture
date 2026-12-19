const STORAGE_PREFIX = 'architecture-human-life-article-draft:';
const ALLOWED_TAGS = new Set([
  'P', 'H2', 'H3', 'H4', 'STRONG', 'B', 'EM', 'I', 'U', 'BLOCKQUOTE',
  'UL', 'OL', 'LI', 'BR', 'DIV', 'SPAN', 'BUTTON', 'A',
]);

/** Редактор одной статьи. Сохраняет локальный черновик и экспортирует Markdown. */
export class ArticleEditor {
  constructor({ articleElement, toolbar, toggleButton, toast }) {
    this.article = articleElement;
    this.toolbar = toolbar;
    this.toggleButton = toggleButton;
    this.toast = toast;
    this.articleId = articleElement?.dataset.editableArticle;
    this.storageKey = `${STORAGE_PREFIX}${this.articleId}`;
    this.isEditing = false;
    this.defaultHtml = articleElement?.innerHTML || '';
    this.initialHtml = this.loadDraft() || this.defaultHtml;

    if (!this.article || !this.toolbar || !this.toggleButton || !this.articleId) return;

    this.article.innerHTML = this.initialHtml;
    this.bindEvents();
    this.setEditing(false);
  }

  loadDraft() {
    try {
      return window.localStorage.getItem(this.storageKey);
    } catch {
      return null;
    }
  }

  bindEvents() {
    this.toggleButton.addEventListener('click', () => this.toggleEditing());
    this.toolbar.addEventListener('mousedown', (event) => {
      if (event.target.closest('[data-editor-command]')) event.preventDefault();
    });
    this.toolbar.addEventListener('click', (event) => this.handleToolbarClick(event));
    this.article.addEventListener('input', () => this.updateStatus('Есть несохранённые изменения'));
  }

  toggleEditing() {
    if (this.isEditing) {
      this.save();
      return;
    }
    this.setEditing(true);
  }

  setEditing(enabled) {
    this.isEditing = enabled;
    this.article.contentEditable = String(enabled);
    this.article.spellcheck = enabled;
    this.article.classList.toggle('is-editing', enabled);
    this.toolbar.hidden = !enabled;
    this.toggleButton.setAttribute('aria-pressed', String(enabled));
    this.toggleButton.innerHTML = enabled ? '<span aria-hidden="true">✓</span> Завершить правку' : '<span aria-hidden="true">✎</span> Редактировать';
    if (enabled) this.updateStatus('Изменения пока не сохранены');
  }

  handleToolbarClick(event) {
    const commandButton = event.target.closest('[data-editor-command]');
    if (commandButton) {
      this.runCommand(commandButton.dataset.editorCommand, commandButton.dataset.editorValue);
      this.article.focus();
      return;
    }

    if (event.target.closest('#articleEditorSave')) this.save();
    else if (event.target.closest('#articleEditorExport')) this.exportMarkdown();
    else if (event.target.closest('#articleEditorCancel')) this.cancelChanges();
    else if (event.target.closest('#articleEditorReset')) this.resetDraft();
  }

  runCommand(command, value = null) {
    if (!this.isEditing) return;
    this.article.focus();
    try {
      document.execCommand(command, false, value);
      this.updateStatus('Есть несохранённые изменения');
    } catch {
      this.toast?.('Эта команда не поддерживается текущим браузером.');
    }
  }

  save() {
    const safeHtml = this.sanitize(this.article.innerHTML);
    this.article.innerHTML = safeHtml;
    try {
      window.localStorage.setItem(this.storageKey, safeHtml);
      this.initialHtml = safeHtml;
      this.updateStatus('Черновик сохранён на этом устройстве');
      this.setEditing(false);
      this.toast?.('Черновик сохранён в этом браузере. Его можно скачать в формате Markdown.');
    } catch {
      this.updateStatus('Не удалось сохранить локальный черновик');
      this.toast?.('Браузер не разрешил сохранить черновик. Скачайте Markdown-файл.');
    }
  }

  cancelChanges() {
    this.article.innerHTML = this.initialHtml;
    this.setEditing(false);
    this.updateStatus('Изменения отменены');
  }

  resetDraft() {
    try {
      window.localStorage.removeItem(this.storageKey);
      this.initialHtml = this.defaultHtml;
      this.article.innerHTML = this.defaultHtml;
      this.setEditing(false);
      this.toast?.('Локальный черновик удалён. Восстановлен исходный текст статьи.');
    } catch {
      this.toast?.('Не удалось удалить локальный черновик.');
    }
  }

  exportMarkdown() {
    const markdown = [
      '---',
      'id: article-01-01-01',
      'title: "Понятие человека"',
      'language: ru',
      'status: draft',
      '---',
      '',
      this.toMarkdown(this.article),
    ].join('\n');

    const blob = new Blob([markdown], { type: 'text/markdown;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = 'article-01-01-01-ponyatie-cheloveka.md';
    document.body.append(link);
    link.click();
    link.remove();
    URL.revokeObjectURL(url);
    this.updateStatus('Markdown-файл подготовлен');
  }

  sanitize(html) {
    const parser = new DOMParser();
    const documentFragment = parser.parseFromString(`<div>${html}</div>`, 'text/html').body.firstElementChild;
    const cleanNode = (node) => {
      [...node.childNodes].forEach((child) => {
        if (child.nodeType !== Node.ELEMENT_NODE) return;
        if (!ALLOWED_TAGS.has(child.tagName)) {
          child.replaceWith(...child.childNodes);
          return;
        }
        [...child.attributes].forEach((attribute) => {
          const isAuthorButton = child.tagName === 'BUTTON' && attribute.name === 'data-author';
          const isAuthorClass = attribute.name === 'class' && child.classList.contains('author-link');
          const isSafeLink = child.tagName === 'A' && attribute.name === 'href'
            && /^(https?:|mailto:|#)/i.test(attribute.value);
          if (!isAuthorButton && !isAuthorClass && !isSafeLink) child.removeAttribute(attribute.name);
        });
        cleanNode(child);
      });
    };
    cleanNode(documentFragment);
    return documentFragment.innerHTML;
  }

  toMarkdown(root) {
    const renderNode = (node) => {
      if (node.nodeType === Node.TEXT_NODE) return node.nodeValue.replace(/\s+/g, ' ');
      if (node.nodeType !== Node.ELEMENT_NODE) return '';

      const children = [...node.childNodes].map(renderNode).join('').trim();
      switch (node.tagName) {
        case 'H2': return `\n\n## ${children}\n\n`;
        case 'H3': return `\n\n### ${children}\n\n`;
        case 'H4': return `\n\n#### ${children}\n\n`;
        case 'P': return `${children}\n\n`;
        case 'STRONG':
        case 'B': return `**${children}**`;
        case 'EM':
        case 'I': return `*${children}*`;
        case 'U': return `<u>${children}</u>`;
        case 'BR': return '\n';
        case 'BLOCKQUOTE': return `\n> ${children.replace(/\n/g, '\n> ')}\n\n`;
        case 'LI': return `- ${children}\n`;
        case 'UL':
        case 'OL': return `\n${[...node.children].map(renderNode).join('')}\n`;
        case 'BUTTON': return children;
        case 'A': return node.getAttribute('href') ? `[${children}](${node.getAttribute('href')})` : children;
        default: return children;
      }
    };
    return [...root.childNodes].map(renderNode).join('').replace(/\n{3,}/g, '\n\n').trim();
  }

  updateStatus(message) {
    const status = document.getElementById('articleEditorStatus');
    if (status) status.textContent = message;
  }
}
