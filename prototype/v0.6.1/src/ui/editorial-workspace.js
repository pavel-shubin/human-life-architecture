import {
  ARTICLE_STATES,
  ARTICLE_STATE_LABELS,
  createArticle,
  transitionArticle,
  uniqueSlug,
  updateArticle,
} from '../data/editorial-workflow.mjs';

const STORAGE_KEY = 'hla-editorial-workspace:v1';

const escapeHtml = (value) => String(value ?? '').replace(/[&<>"']/g, (character) => ({
  '&': '&amp;',
  '<': '&lt;',
  '>': '&gt;',
  '"': '&quot;',
  "'": '&#39;',
}[character]));

function renderMarkdown(source) {
  const lines = String(source ?? '').split(/\r?\n/);
  const output = [];
  let paragraph = [];
  let list = [];

  const flushParagraph = () => {
    if (paragraph.length) {
      output.push(`<p>${paragraph.map(escapeHtml).join('<br>')}</p>`);
      paragraph = [];
    }
  };
  const flushList = () => {
    if (list.length) {
      output.push(`<ul>${list.map((item) => `<li>${escapeHtml(item)}</li>`).join('')}</ul>`);
      list = [];
    }
  };

  for (const rawLine of lines) {
    const line = rawLine.trim();
    if (!line) {
      flushParagraph();
      flushList();
    } else if (line.startsWith('### ')) {
      flushParagraph(); flushList();
      output.push(`<h3>${escapeHtml(line.slice(4))}</h3>`);
    } else if (line.startsWith('## ')) {
      flushParagraph(); flushList();
      output.push(`<h2>${escapeHtml(line.slice(3))}</h2>`);
    } else if (/^[-*] /.test(line)) {
      flushParagraph();
      list.push(line.slice(2));
    } else {
      flushList();
      paragraph.push(line);
    }
  }
  flushParagraph();
  flushList();
  return output.join('\n');
}

export class EditorialWorkspace {
  constructor({ content, breadcrumbs, toast, onClose }) {
    this.content = content;
    this.breadcrumbs = breadcrumbs;
    this.toast = toast;
    this.onClose = onClose;
    this.handleClick = this.handleClick.bind(this);
    this.content.addEventListener('click', this.handleClick);
  }

  readAll() {
    try {
      const parsed = JSON.parse(window.localStorage.getItem(STORAGE_KEY) || '[]');
      return Array.isArray(parsed) ? parsed : [];
    } catch {
      return [];
    }
  }

  writeAll(articles) {
    window.localStorage.setItem(STORAGE_KEY, JSON.stringify(articles));
  }

  updateBreadcrumb(title) {
    if (!this.breadcrumbs) return;
    this.breadcrumbs.replaceChildren();
    const root = document.createElement('span');
    root.textContent = 'Редакция';
    const separator = document.createElement('span');
    separator.className = 'crumb-separator';
    separator.textContent = '/';
    const current = document.createElement('strong');
    current.textContent = title;
    this.breadcrumbs.append(root, separator, current);
  }

  open() {
    this.updateBreadcrumb('Материалы');
    this.renderDashboard();
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  close() {
    if (window.location.hash.startsWith('#published/')) {
      history.replaceState(null, '', `${location.pathname}${location.search}`);
    }
    this.onClose?.();
  }

  renderDashboard() {
    this.updateBreadcrumb('Материалы');
    const articles = this.readAll().sort((a, b) => b.updatedAt.localeCompare(a.updatedAt));
    const counts = Object.fromEntries(Object.keys(ARTICLE_STATE_LABELS).map((state) => [
      state,
      articles.filter((article) => article.status === state).length,
    ]));

    this.content.innerHTML = `
      <section class="editorial-workspace">
        <header class="editorial-heading">
          <div>
            <span class="page-kicker">УПРАВЛЕНИЕ СОДЕРЖАНИЕМ · ДЕМО-РЕЖИМ</span>
            <h1 class="page-title">Редакция</h1>
            <p class="page-lead">Создавайте материалы, отправляйте их на проверку и публикуйте в открытой библиотеке.</p>
          </div>
          <button class="primary-button" type="button" data-editorial-action="new">＋ Новый материал</button>
        </header>
        <div class="editorial-demo-notice"><strong>Локальный прототип.</strong> Материалы сохраняются только в этом браузере. Вход пользователей, разграничение ролей и общая серверная публикация пока не подключены.</div>
        <div class="editorial-stats" aria-label="Состояние материалов">
          <div><strong>${articles.length}</strong><span>Всего</span></div>
          <div><strong>${counts.draft}</strong><span>Черновики</span></div>
          <div><strong>${counts.in_review}</strong><span>На проверке</span></div>
          <div><strong>${counts.published}</strong><span>Опубликовано</span></div>
        </div>
        <section class="editorial-list-section">
          <div class="section-head">
            <div><span class="page-kicker">КОНТЕНТ</span><h2>Материалы</h2></div>
          </div>
          ${articles.length ? `
            <div class="editorial-list">
              ${articles.map((article) => this.renderArticleRow(article)).join('')}
            </div>
          ` : `
            <div class="editorial-empty">
              <span class="editorial-empty-mark">＋</span>
              <h3>Пока нет материалов</h3>
              <p>Создайте первую статью — она появится здесь как черновик.</p>
              <button class="secondary-button" type="button" data-editorial-action="new">Создать первый материал <span aria-hidden="true">→</span></button>
            </div>
          `}
        </section>
        <button class="text-button editorial-back" type="button" data-editorial-action="close">← Вернуться на сайт</button>
      </section>
    `;
  }

  renderArticleRow(article) {
    const actions = article.status === ARTICLE_STATES.DRAFT || article.status === ARTICLE_STATES.CHANGES_REQUESTED
      ? `<button class="secondary-button editorial-small-button" data-editorial-action="edit" data-article-id="${escapeHtml(article.id)}" type="button">Редактировать</button>
         <button class="text-button" data-editorial-action="submit" data-article-id="${escapeHtml(article.id)}" type="button">На проверку →</button>`
      : article.status === ARTICLE_STATES.IN_REVIEW
        ? `<button class="secondary-button editorial-small-button" data-editorial-action="review" data-article-id="${escapeHtml(article.id)}" type="button">Проверить материал</button>`
        : `<button class="secondary-button editorial-small-button" data-editorial-action="read" data-article-slug="${escapeHtml(article.slug)}" type="button">Открыть публикацию ↗</button>`;
    return `
      <article class="editorial-row">
        <div class="editorial-row-copy">
          <span class="editorial-status editorial-status-${escapeHtml(article.status)}">${escapeHtml(ARTICLE_STATE_LABELS[article.status] || 'Неизвестно')}</span>
          <h3>${escapeHtml(article.title)}</h3>
          <p>${escapeHtml(article.summary || 'Без краткого описания')}</p>
          <small>Обновлено: ${escapeHtml(new Date(article.updatedAt).toLocaleString('ru-RU'))}</small>
        </div>
        <div class="editorial-row-actions">${actions}</div>
      </article>
    `;
  }

  renderForm(article = null) {
    const isNew = !article;
    this.updateBreadcrumb(isNew ? 'Новый материал' : 'Редактирование');
    this.content.innerHTML = `
      <section class="editorial-workspace editorial-form-page">
        <button class="back-link" type="button" data-editorial-action="dashboard">← Все материалы</button>
        <header class="page-intro">
          <span class="page-kicker">${isNew ? 'НОВЫЙ МАТЕРИАЛ' : 'ЧЕРНОВИК'}</span>
          <h1 class="page-title">${isNew ? 'Создание материала' : 'Редактирование материала'}</h1>
          <p class="page-lead">Сначала сохраните черновик. Когда материал будет готов, отправьте его на проверку.</p>
        </header>
        <form class="editorial-form" id="editorialForm" data-article-id="${escapeHtml(article?.id || '')}">
          <label>Название материала<input name="title" required maxlength="180" value="${escapeHtml(article?.title || '')}" placeholder="Например, Что такое человеческая жизнь?"></label>
          <label>Краткое описание<textarea name="summary" rows="2" maxlength="320" placeholder="О чём этот материал?">${escapeHtml(article?.summary || '')}</textarea></label>
          <label>Текст материала<textarea name="body" rows="16" required placeholder="Начните писать. Можно использовать простой Markdown: ## заголовок, ### подзаголовок, - пункт списка.">${escapeHtml(article?.body || '')}</textarea></label>
          <div class="editorial-form-footer">
            <span class="editorial-local-hint">Сохранение — в этом браузере, без отправки на сервер.</span>
            <div>
              <button class="secondary-button" type="button" data-editorial-action="dashboard">Отмена</button>
              <button class="primary-button" type="submit" name="intent" value="save">Сохранить черновик</button>
              <button class="text-button" type="submit" name="intent" value="submit">Сохранить и отправить на проверку →</button>
            </div>
          </div>
          <p class="editorial-form-error" id="editorialFormError" role="alert" hidden></p>
        </form>
      </section>
    `;
    this.content.querySelector('#editorialForm').addEventListener('submit', (event) => this.saveForm(event));
  }

  saveForm(event) {
    event.preventDefault();
    const form = event.currentTarget;
    const data = new FormData(form);
    const intent = event.submitter?.value || 'save';
    const existingId = form.dataset.articleId;
    const articles = this.readAll();
    const existing = articles.find((article) => article.id === existingId);
    const now = new Date().toISOString();

    try {
      let article;
      if (existing) {
        article = updateArticle(existing, {
          title: data.get('title'),
          summary: data.get('summary'),
          body: data.get('body'),
        }, now);
        const index = articles.findIndex((item) => item.id === existingId);
        articles[index] = article;
      } else {
        article = createArticle({
          title: data.get('title'),
          summary: data.get('summary'),
          body: data.get('body'),
          id: `article-${crypto.randomUUID?.() || Date.now()}`,
          now,
        });
        articles.unshift(article);
      }
      article.slug = uniqueSlug(article.title, articles, article.id);
      if (intent === 'submit') {
        article = transitionArticle(article, ARTICLE_STATES.IN_REVIEW, now);
        const index = articles.findIndex((item) => item.id === article.id);
        articles[index] = article;
      }
      this.writeAll(articles);
      this.toast?.(intent === 'submit' ? 'Материал отправлен на проверку.' : 'Черновик сохранён.');
      this.renderDashboard();
    } catch (error) {
      const message = this.content.querySelector('#editorialFormError');
      message.textContent = error.message;
      message.hidden = false;
    }
  }

  findArticle(id) {
    return this.readAll().find((article) => article.id === id);
  }

  updateArticleState(id, nextState) {
    const articles = this.readAll();
    const index = articles.findIndex((article) => article.id === id);
    if (index < 0) return;
    try {
      articles[index] = transitionArticle(articles[index], nextState);
      this.writeAll(articles);
      this.toast?.(nextState === ARTICLE_STATES.PUBLISHED ? 'Материал опубликован.' : 'Материал возвращён автору на доработку.');
      this.renderDashboard();
    } catch (error) {
      this.toast?.(error.message);
    }
  }

  renderReview(article) {
    this.updateBreadcrumb('Проверка материала');
    this.content.innerHTML = `
      <section class="editorial-workspace">
        <button class="back-link" type="button" data-editorial-action="dashboard">← Все материалы</button>
        <header class="page-intro">
          <span class="page-kicker">РЕДАКЦИОННАЯ ПРОВЕРКА · ДЕМО-РЕЖИМ</span>
          <h1 class="page-title">${escapeHtml(article.title)}</h1>
          <p class="page-lead">${escapeHtml(article.summary)}</p>
        </header>
        <article class="editorial-review-preview">
          <div class="editorial-review-meta">Предварительный просмотр · ${escapeHtml(ARTICLE_STATE_LABELS[article.status])}</div>
          <div class="editorial-reading-body">${renderMarkdown(article.body)}</div>
        </article>
        <div class="editorial-review-actions">
          <button class="secondary-button" type="button" data-editorial-action="return" data-article-id="${escapeHtml(article.id)}">Вернуть на доработку</button>
          <button class="primary-button" type="button" data-editorial-action="publish" data-article-id="${escapeHtml(article.id)}">Одобрить и опубликовать →</button>
        </div>
        <p class="editorial-local-hint">Проверка выполняется в демонстрационном интерфейсе без учётных записей и разграничения прав.</p>
      </section>
    `;
  }

  showPublicArticle(slug) {
    const article = this.readAll().find((item) => item.slug === slug && item.status === ARTICLE_STATES.PUBLISHED);
    if (!article) {
      this.content.innerHTML = `
        <section class="editorial-workspace">
          <span class="page-kicker">ПУБЛИКАЦИЯ НЕ НАЙДЕНА</span>
          <h1 class="page-title">Материал недоступен</h1>
          <p class="page-lead">Публикация не найдена в локальном хранилище этого браузера. Возможно, она была создана на другом устройстве.</p>
          <button class="secondary-button" type="button" data-editorial-action="close">Вернуться на сайт</button>
        </section>
      `;
      return;
    }

    document.title = `${article.title} — Архитектура человеческой жизни`;
    this.updateBreadcrumb(article.title);
    this.content.innerHTML = `
      <article class="editorial-public-article">
        <header class="page-intro">
          <span class="page-kicker">ОТКРЫТАЯ БИБЛИОТЕКА · ОПУБЛИКОВАННЫЙ МАТЕРИАЛ</span>
          <h1 class="page-title">${escapeHtml(article.title)}</h1>
          <p class="page-lead">${escapeHtml(article.summary)}</p>
          <div class="editorial-public-meta">Опубликовано ${escapeHtml(new Date(article.publishedAt || article.updatedAt).toLocaleDateString('ru-RU'))}</div>
        </header>
        <div class="editorial-reading-body editorial-public-body">${renderMarkdown(article.body)}</div>
        <footer class="editorial-public-footer"><span>Архитектура человеческой жизни</span><button class="text-button" type="button" data-editorial-action="close">Перейти к библиотеке →</button></footer>
      </article>
    `;
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  handleClick(event) {
    const control = event.target.closest('[data-editorial-action]');
    if (!control) return;
    const { editorialAction: action, articleId, articleSlug } = control.dataset;
    if (action === 'new') this.renderForm();
    else if (action === 'edit') {
      const article = this.findArticle(articleId);
      if (article) this.renderForm(article);
    } else if (action === 'dashboard') this.renderDashboard();
    else if (action === 'close') this.close();
    else if (action === 'submit') this.updateArticleState(articleId, ARTICLE_STATES.IN_REVIEW);
    else if (action === 'review') {
      const article = this.findArticle(articleId);
      if (article) this.renderReview(article);
    } else if (action === 'return') this.updateArticleState(articleId, ARTICLE_STATES.CHANGES_REQUESTED);
    else if (action === 'publish') this.updateArticleState(articleId, ARTICLE_STATES.PUBLISHED);
    else if (action === 'read') {
      window.location.hash = `published/${articleSlug}`;
      this.showPublicArticle(articleSlug);
    }
  }
}
