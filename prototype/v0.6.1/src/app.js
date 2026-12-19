import { authors, books, chapterArticles, chapterGroups, pageTitles } from './data/content.js';
import { AuthorPopover } from './ui/author-popover.js';
import { renderPage, getBookTitle } from './ui/renderers.js?v=20261219-32';
import { ThemeController } from './ui/theme-controller.js';
import { Toast } from './ui/toast.js';
import { SidebarController } from './ui/sidebar-controller.js';
import { ReaderSettings } from './ui/reader-settings.js';
import { ArticleEditor } from './ui/article-editor.js';
import { downloadArticlePdf } from './ui/article-pdf.js';

const PAGE_IDS = new Set(Object.keys(pageTitles));
const INTERACTIVE_SELECTOR = '[data-page], [data-book], [data-chapter], [data-article], [data-author], [data-author-view], [data-toast], [data-download-pdf]';

/**
 * Application coordinator.
 * Owns navigation state and delegates focused responsibilities to UI modules.
 */
class ArchitectureApp {
  constructor() {
    this.content = this.getRequiredElement('content');
    this.breadcrumbs = this.getRequiredElement('breadcrumbs');
    this.searchInput = this.getRequiredElement('searchInput');
    this.toast = new Toast(this.getRequiredElement('toast'));
    this.readerSettings = new ReaderSettings();
    this.articleEditor = null;

    let authorViewMode = 'large';
    try {
      const savedAuthorView = localStorage.getItem('hla-author-view');
      if (savedAuthorView === 'compact' || savedAuthorView === 'large') authorViewMode = savedAuthorView;
    } catch {
      // Storage can be unavailable in private or restricted browsing contexts.
    }

    this.state = {
      authorViewMode,
      currentPage: 'home',
      currentBook: '01',
      currentChapter: 0,
      currentArticle: '01-01',
      selectedAuthor: 'vygotsky',
    };

    this.authorPopover = new AuthorPopover({
      onDetails: (authorId) => this.openAuthorProfile(authorId),
    });
    this.themeController = new ThemeController([
      this.getRequiredElement('themeToggle'),
      this.getRequiredElement('mobileTheme'),
    ]);
    this.sidebar = new SidebarController({
      sidebar: this.getRequiredElement('sidebar'),
      toggleButton: this.getRequiredElement('sidebarToggle'),
      closeButton: this.getRequiredElement('sidebarClose'),
      backdrop: this.getRequiredElement('sidebarBackdrop'),
    });

    this.bindEvents();
    this.render();
  }

  getRequiredElement(id) {
    const element = document.getElementById(id);
    if (!element) throw new Error(`Не найден обязательный элемент интерфейса: #${id}`);
    return element;
  }

  bindEvents() {
    document.addEventListener('click', (event) => this.handleDocumentClick(event));
    this.getRequiredElement('searchForm').addEventListener('submit', (event) => {
      event.preventDefault();
      this.handleSearch();
    });
    this.getRequiredElement('loginButton').addEventListener('click', () => {
      this.toast.show('Личный кабинет появится на следующем этапе разработки.');
    });

    document.addEventListener('keydown', (event) => {
      if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === 'k') {
        event.preventDefault();
        this.searchInput.focus();
      }
    });
  }

  handleDocumentClick(event) {
    const control = event.target.closest(INTERACTIVE_SELECTOR);
    if (!control) return;

    if (this.articleEditor?.isEditing && control.closest('[data-editable-article]')) {
      return;
    }

    if (control.hasAttribute('data-author-view')) {
      const nextMode = control.dataset.authorView;
      if (nextMode === 'compact' || nextMode === 'large') {
        this.state.authorViewMode = nextMode;
        try {
          localStorage.setItem('hla-author-view', nextMode);
        } catch {
          // The current session still updates when persistent storage is unavailable.
        }
        this.render();
      }
      return;
    }

    if (control.hasAttribute('data-author')) {
      event.preventDefault();
      this.authorPopover.open(control.dataset.author, control);
      return;
    }

    if (control.hasAttribute('data-page')) {
      event.preventDefault();
      this.navigate(control.dataset.page);
      return;
    }

    if (control.hasAttribute('data-book')) {
      this.state.currentBook = control.dataset.book;
      this.navigate('book');
      return;
    }

    if (control.hasAttribute('data-chapter')) {
      this.state.currentChapter = Number(control.dataset.chapter);
      this.navigate('chapter');
      return;
    }

    if (control.hasAttribute('data-article')) {
      this.state.currentArticle = control.dataset.article;
      this.navigate('article');
      return;
    }

    if (control.hasAttribute('data-download-pdf')) {
      event.preventDefault();
      this.handleArticlePdfDownload();
      return;
    }

    if (control.hasAttribute('data-toast')) {
      this.toast.show(control.dataset.toast);
    }
  }

  async handleArticlePdfDownload() {
    const article = this.content.querySelector('.article-main');
    const body = article?.querySelector('.article-body');
    const title = this.content.querySelector('.page-intro .page-title')?.textContent?.trim();
    const lead = this.content.querySelector('.page-intro .page-lead')?.textContent?.trim() || '';
    const meta = [...(article?.querySelector('.article-meta')?.children || [])].map((item) => item.textContent.trim()).filter(Boolean).join(' · ');
    if (!body || !title) { this.toast.show('Не удалось подготовить содержимое статьи для PDF.'); return; }
    const button = this.content.querySelector('[data-download-pdf]');
    if (button) { button.disabled = true; button.setAttribute('aria-busy', 'true'); button.dataset.originalLabel = button.innerHTML; button.innerHTML = '<span aria-hidden="true">…</span> Подготовка PDF'; }
    try { await downloadArticlePdf({ title, lead, meta, articleElement: body }); this.toast.show('PDF-файл статьи подготовлен и загружается.'); }
    catch (error) { console.error('Не удалось сформировать PDF статьи:', error); this.toast.show('Не удалось сформировать PDF. Проверьте подключение и повторите попытку.'); }
    finally { if (button) { button.disabled = false; button.removeAttribute('aria-busy'); button.innerHTML = button.dataset.originalLabel || '<span aria-hidden="true">↓</span> Скачать PDF'; delete button.dataset.originalLabel; } }
  }
  navigate(pageId) {
    if (!PAGE_IDS.has(pageId)) return;

    this.authorPopover.close({ restoreFocus: false });
    this.state.currentPage = pageId;
    this.sidebar.closeAfterNavigation();
    this.render();
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  openAuthorProfile(authorId) {
    this.state.selectedAuthor = authorId;
    this.navigate('author');
  }

  render() {
    this.content.innerHTML = renderPage(this.state);
    this.updateBreadcrumbs();
    this.updateNavigation();
    this.articleEditor = null;

    if (this.state.currentPage === 'article') {
      const articleElement = this.content.querySelector('[data-editable-article]');
      const toolbar = this.content.querySelector('#articleEditorToolbar');
      const toggleButton = this.content.querySelector('#articleEditToggle');
      if (articleElement && toolbar && toggleButton) {
        this.articleEditor = new ArticleEditor({ articleElement, toolbar, toggleButton, toast: (message) => this.toast.show(message) });
      }
      this.readerSettings.syncControls();
    }
  }

  updateBreadcrumbs() {
    const chapterTitles = chapterGroups.flatMap((group) => group.chapters);
    const title = this.state.currentPage === 'book'
      ? getBookTitle(this.state.currentBook)
      : this.state.currentPage === 'chapter'
        ? (chapterTitles[this.state.currentChapter] ?? pageTitles.chapter)
        : this.state.currentPage === 'article'
          ? (chapterArticles.find((article) => article.id === this.state.currentArticle)?.title ?? pageTitles.article)
          : pageTitles[this.state.currentPage];

    this.breadcrumbs.replaceChildren();
    const libraryLabel = document.createElement('span');
    libraryLabel.textContent = 'Открытая библиотека';
    const separator = document.createElement('span');
    separator.className = 'crumb-separator';
    separator.setAttribute('aria-hidden', 'true');
    separator.textContent = '/';
    const currentLabel = document.createElement('strong');
    currentLabel.textContent = title;
    this.breadcrumbs.append(libraryLabel, separator, currentLabel);
  }

  updateNavigation() {
    const isLibraryContext = ['library', 'book', 'chapter', 'article'].includes(this.state.currentPage);

    document.querySelectorAll('[data-nav-page]').forEach((item) => {
      const isActive = item.dataset.navPage === this.state.currentPage
        || (isLibraryContext && item.dataset.navPage === 'library');
      item.classList.toggle('is-active', isActive);
      if (isActive) item.setAttribute('aria-current', 'page');
      else item.removeAttribute('aria-current');
    });
  }

  handleSearch() {
    const query = this.searchInput.value.trim().toLocaleLowerCase('ru');
    if (!query) return;

    const matchingBook = books.find((book) => book.title.toLocaleLowerCase('ru').includes(query));
    if (matchingBook) {
      this.state.currentBook = matchingBook.id;
      this.navigate('book');
      return;
    }

    const matchingAuthor = authors.find((author) => (
      author.name.toLocaleLowerCase('ru').includes(query)
      || author.tradition.toLocaleLowerCase('ru').includes(query)
    ));

    if (matchingAuthor) {
      this.navigate('authors');
      this.authorPopover.open(matchingAuthor.id);
      return;
    }

    this.toast.show('В демонстрационном каталоге совпадений не найдено.');
  }
}

new ArchitectureApp();
