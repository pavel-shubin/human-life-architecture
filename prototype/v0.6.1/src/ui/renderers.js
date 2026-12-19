import { article02Html } from '../data/article-01-02.js';
import {
  authors,
  books,
  chapterArticles,
  chapterGroups,
  knowledgeConcepts,
  learningRoutes,
} from '../data/content.js';

const escapeHtml = (value) => String(value).replace(/[&<>"']/g, (character) => ({
  '&': '&amp;',
  '<': '&lt;',
  '>': '&gt;',
  '"': '&quot;',
  "'": '&#39;',
}[character]));

const bookById = (bookId) => books.find((book) => book.id === bookId) ?? books[0];

function pageHeader(kicker, title, lead) {
  return `
    <header class="page-intro">
      <span class="page-kicker">${escapeHtml(kicker)}</span>
      <h1 class="page-title">${escapeHtml(title)}</h1>
      <p class="page-lead">${escapeHtml(lead)}</p>
    </header>
  `;
}

function renderHierarchyBreadcrumbs(items, ariaLabel) {
  return `
    <nav class="reader-top-navigation hierarchy-breadcrumb-navigation" aria-label="${escapeHtml(ariaLabel)}">
      <ol class="reader-breadcrumbs">
        ${items.map((item, index) => `
          <li${index === items.length - 1 ? ' aria-current="page"' : ''}>
            ${item.action
              ? `<button ${item.action.attribute}="${escapeHtml(item.action.value)}" type="button">${escapeHtml(item.label)}</button>`
              : escapeHtml(item.label)}
          </li>
        `).join('')}
      </ol>
    </nav>
  `;
}

function bookCard(book, index = 0, showStructure = false) {
  return `
    <button class="book-card book-tone-${(index % 4) + 1}" data-book="${book.id}" type="button">
      <span class="book-card-top">
        <span class="book-no">КНИГА ${book.id}</span>
        <span class="book-symbol" aria-hidden="true">${book.symbol}</span>
      </span>
      <span class="book-title">${escapeHtml(book.title)}</span>
      <span class="book-desc">${escapeHtml(book.description)}</span>
      ${showStructure ? `<span class="book-card-meta"><span>${book.parts} частей</span><span class="book-meta-separator" aria-hidden="true">·</span><span>${book.chapters} глав</span></span>` : ''}
      <span class="book-card-arrow" aria-hidden="true">↗</span>
    </button>
  `;
}

function renderHomePage() {
  return `
    <section class="hero">
      <div class="hero-atmosphere" aria-hidden="true"></div>
      <div class="hero-art">
        <div class="hero-art-orbit hero-art-orbit-one" aria-hidden="true"></div>
        <div class="hero-art-orbit hero-art-orbit-two" aria-hidden="true"></div>
        <button class="hero-art-card hero-art-link" data-book="01" type="button" aria-label="Открыть содержание книги 01 «Философия человеческой жизни»">
          <span class="art-card-index">КНИГА · 01</span>
          <span class="art-card-glyph" aria-hidden="true">А</span>
          <span class="art-card-caption">ЧЕЛОВЕК<br>ЖИЗНЬ · ОБЩЕСТВО</span>
          <span class="hero-art-hint">Содержание книги <span aria-hidden="true">↗</span></span>
        </button>
      </div>
      <section class="home-articles" aria-labelledby="homeArticlesTitle">
          <div class="home-articles-heading">
            <span class="page-kicker" id="homeArticlesTitle">ДОСТУПНЫЕ СТАТЬИ</span>
            <span class="home-articles-caption">Книга 01 · Глава 01</span>
          </div>
          <div class="home-articles-grid">
            ${chapterArticles.filter((article) => ['01-01', '01-02'].includes(article.id)).map((article) => `
              <button class="home-article-card" data-article="${article.id}" type="button">
                <span class="home-article-index">СТАТЬЯ ${article.id}</span>
                <strong>${escapeHtml(article.title)}</strong>
                <span class="home-article-description">${escapeHtml(article.description)}</span>
                <span class="home-article-open">Открыть статью <span aria-hidden="true">↗</span></span>
              </button>
            `).join('')}
          </div>
      </section>
      <div class="hero-copy">
        <span class="hero-kicker"><span class="status-dot"></span> ОТКРЫТАЯ СИСТЕМА ЗНАНИЙ</span>
        <h1>Человек.<br><em>Знание. Развитие.</em></h1>
        <p>Открытая библиотека, которая помогает лучше понимать человека, осмыслять собственную жизнь и видеть связи между личным и общим.</p>
        <div class="hero-actions">
          <button class="primary-button" data-page="library" type="button">Перейти к книгам <span aria-hidden="true">→</span></button>
        </div>
      </div>
      <div class="hero-bottomline"><span>Понимать человека</span><span>Осмыслять жизнь</span><span>Создавать будущее</span></div>
    </section>

    <section class="content-section">
      <div class="section-head">
        <div>
          <span class="page-kicker">СОДЕРЖАНИЕ УЧЕНИЯ</span>
          <h2>Двенадцать книг. Единая система.</h2>
          <p class="section-subtitle">От вопросов о человеке и его жизни — к устройству общества и будущему человечества.</p>
        </div>
        <button class="section-link" data-page="library" type="button">Все книги <span aria-hidden="true">→</span></button>
      </div>
      <div class="book-grid home-book-grid">${books.slice(0, 4).map((book, index) => bookCard(book, index, false)).join('')}</div>
    </section>

    <section class="principles-panel">
      <div class="principle">
        <span class="principle-icon" aria-hidden="true">01</span>
        <div><strong>Единая структура</strong><p>Книги, главы и статьи собраны в последовательную систему знаний.</p></div>
      </div>
      <div class="principle">
        <span class="principle-icon" aria-hidden="true">02</span>
        <div><strong>Связи и понятия</strong><p>Переходите от одной идеи к другой и исследуйте их взаимосвязи.</p></div>
      </div>
      <div class="principle">
        <span class="principle-icon" aria-hidden="true">03</span>
        <div><strong>Проверяемые основания</strong><p>Значимые утверждения сопровождаются источниками и аргументами.</p></div>
      </div>
    </section>

    <section class="bottom-invitation">
      <div><span class="page-kicker">ОТКРЫТАЯ БИБЛИОТЕКА</span><h2>Знание обретает смысл,<br>когда помогает лучше понимать жизнь.</h2></div>
      <button class="secondary-button" data-page="about" type="button">О принципах проекта <span aria-hidden="true">→</span></button>
    </section>
  `;
}

function renderLibraryPage() {
  return `
    ${pageHeader('ОТКРЫТАЯ БИБЛИОТЕКА', 'Двенадцать книг о человеческой жизни', 'Целостная система знаний: от природы человека и формирования личности до общественного устройства и будущего человечества.')}
    <div class="library-toolbar">
      <span class="library-count"><span class="status-dot"></span> 12 книг в генеральной структуре</span>
      <span>Открытый доступ <span class="toolbar-separator">·</span> Русский язык</span>
    </div>
    <div class="book-grid library-book-grid">${books.map((book, index) => bookCard(book, index, true)).join('')}</div>
  `;
}

function renderBookPage(state) {
  const book = bookById(state.currentBook);
  const isFirstBook = book.id === '01';
  const outline = isFirstBook
    ? chapterGroups.map((group, groupIndex) => `
      <section class="part-block">
        <div class="part-heading">
          <span class="part-number">ЧАСТЬ ${String(groupIndex + 1).padStart(2, '0')}</span>
          <h3>${escapeHtml(group.title)}</h3>
        </div>
        <div class="chapter-list">
          ${group.chapters.map((chapter, chapterIndex) => {
            const globalIndex = groupIndex * 4 + chapterIndex;
            return `
              <button class="chapter-row" data-chapter="${globalIndex}" type="button">
                <span class="chapter-number">${String(globalIndex + 1).padStart(2, '0')}</span>
                <span class="chapter-row-content">
                  <span class="chapter-name">${escapeHtml(chapter)}</span>
                  <span class="chapter-count">${globalIndex === 0 ? '4 статьи' : 'Материалы главы'}</span>
                </span>
                <span class="row-arrow" aria-hidden="true">↗</span>
              </button>
            `;
          }).join('')}
        </div>
      </section>
    `).join('')
    : `
      <div class="development-note">
        <span class="development-note-mark">В РАЗРАБОТКЕ</span>
        <strong>Структура книги определена на генеральном уровне.</strong>
        <p>Подробные главы и статьи будут добавляться по мере исследования и редакционной подготовки материалов.</p>
      </div>
    `;

  return `
    ${renderHierarchyBreadcrumbs([
      { label: 'Библиотека', action: { attribute: 'data-page', value: 'library' } },
      { label: `Книга ${book.id}` },
    ], 'Навигация по библиотеке')}
    ${pageHeader(`КНИГА ${book.id}`, book.title, book.description)}
    <section class="book-overview">
      <div class="book-overview-copy">
        <span class="page-kicker">О КНИГЕ</span>
        <p>${escapeHtml(book.scope)} ${isFirstBook ? 'Книга знакомит с различными философскими и культурными традициями и формирует понятийную основу всей системы знаний проекта.' : 'Материалы этой книги будут связаны с общим словарём понятий, источниками и другими книгами проекта.'}</p>
        <div class="book-meta">
          <span><strong>${book.parts}</strong> частей</span>
          <span><strong>${book.chapters}</strong> глав</span>
          <span>Открытый доступ</span>
        </div>
      </div>
      <div class="book-cover book-cover-${book.id.slice(-1)}" aria-label="Обложка книги ${escapeHtml(book.title)}">
        <span class="cover-index">КНИГА · ${book.id}</span>
        <span class="cover-ornament" aria-hidden="true">${book.symbol}</span>
        <span class="cover-title">${escapeHtml(book.title)}</span>
        <span class="cover-rule"></span>
        <span class="cover-subtitle">ЧЕЛОВЕК · ЖИЗНЬ · ОБЩЕСТВО</span>
      </div>
    </section>
    <section class="outline-section">
      <div class="section-head section-head-compact">
        <div><span class="page-kicker">ОГЛАВЛЕНИЕ</span><h2>Содержание книги</h2></div>
        <span class="section-subtitle">Части и главы</span>
      </div>
      ${outline}
    </section>
  `;
}


function renderArticleTopNavigation(articleId) {
  const readableArticles = chapterArticles.filter((article) => ['01-01', '01-02'].includes(article.id));
  const currentIndex = readableArticles.findIndex((article) => article.id === articleId);
  const previous = currentIndex > 0 ? readableArticles[currentIndex - 1] : null;
  const next = currentIndex >= 0 ? readableArticles[currentIndex + 1] : null;
  const articleNumber = articleId.replace('-', '.');
  return '<nav class="reader-top-navigation" aria-label="Навигация по статье">' +
    '<ol class="reader-breadcrumbs"><li><button data-book="01" type="button">Книга 01</button></li>' +
    '<li><button data-chapter="0" type="button">Глава 01</button></li>' +
    '<li aria-current="page">Статья ' + articleNumber + '</li></ol>' +
    '<div class="reader-top-actions"><button class="reader-chapter-return" data-chapter="0" type="button">← К содержанию главы</button>' +
    '<div class="reader-top-pager">' +
    (previous ? '<button class="reader-top-pager-link" data-article="' + previous.id + '" type="button">← ' + previous.id.replace('-', '.') + '</button>' : '<span class="reader-top-pager-link is-disabled" aria-disabled="true">← Предыдущая</span>') +
    (next ? '<button class="reader-top-pager-link" data-article="' + next.id + '" type="button">' + next.id.replace('-', '.') + ' →</button>' : '<span class="reader-top-pager-link is-disabled" aria-disabled="true">Следующая →</span>') +
    '</div></div></nav>';
}
function renderArticlePagination(articleId) {
  const readableArticles = chapterArticles.filter((article) => ['01-01', '01-02'].includes(article.id));
  const currentIndex = readableArticles.findIndex((article) => article.id === articleId);
  const previous = currentIndex > 0 ? readableArticles[currentIndex - 1] : null;
  const next = currentIndex >= 0 ? readableArticles[currentIndex + 1] : null;
  return `
    <nav class="reader-pagination" aria-label="Переход между статьями">
      <div class="reader-pagination-context">
        <span>КНИГА 01 · ЧАСТЬ I · ГЛАВА 01</span>
        <button class="reader-chapter-return" data-chapter="0" type="button">← К содержанию главы</button>
      </div>
      <div class="reader-pagination-links">
        ${previous
          ? `<button class="reader-pagination-card is-previous" data-article="${previous.id}" type="button"><span>← Предыдущая статья</span><strong>${previous.id.replace('-', '.') } · ${escapeHtml(previous.title)}</strong></button>`
          : `<span class="reader-pagination-card is-disabled"><span>← Предыдущая статья</span><strong>Это первая доступная статья</strong></span>`}
        ${next
          ? `<button class="reader-pagination-card is-next" data-article="${next.id}" type="button"><span>Следующая статья →</span><strong>${next.id.replace('-', '.') } · ${escapeHtml(next.title)}</strong></button>`
          : `<span class="reader-pagination-card is-disabled"><span>Следующая статья →</span><strong>Следующая статья готовится</strong></span>`}
      </div>
    </nav>
  `;
}

function renderChapterPagination(chapterIndex) {
  const chapters = chapterGroups.flatMap((group) => group.chapters);
  const previous = chapterIndex > 0 ? { index: chapterIndex - 1, title: chapters[chapterIndex - 1] } : null;
  const next = chapterIndex < chapters.length - 1 ? { index: chapterIndex + 1, title: chapters[chapterIndex + 1] } : null;
  return `
    <nav class="reader-pagination chapter-pagination" aria-label="Переход между главами">
      <div class="reader-pagination-context">
        <span>КНИГА 01 · ОГЛАВЛЕНИЕ</span>
        <button class="reader-chapter-return" data-book="01" type="button">← К содержанию книги</button>
      </div>
      <div class="reader-pagination-links">
        ${previous
          ? `<button class="reader-pagination-card is-previous" data-chapter="${previous.index}" type="button"><span>← Предыдущая глава</span><strong>Глава ${String(previous.index + 1).padStart(2, '0')} · ${escapeHtml(previous.title)}</strong></button>`
          : `<span class="reader-pagination-card is-disabled"><span>← Предыдущая глава</span><strong>Это первая глава книги</strong></span>`}
        ${next
          ? `<button class="reader-pagination-card is-next" data-chapter="${next.index}" type="button"><span>Следующая глава →</span><strong>Глава ${String(next.index + 1).padStart(2, '0')} · ${escapeHtml(next.title)}</strong></button>`
          : `<span class="reader-pagination-card is-disabled"><span>Следующая глава →</span><strong>Это последняя глава книги</strong></span>`}
      </div>
    </nav>
  `;
}

function renderChapterPage(state) {
  const chapters = chapterGroups.flatMap((group) => group.chapters);
  const chapterIndex = Math.max(0, Math.min(Number(state.currentChapter) || 0, chapters.length - 1));
  const groupIndex = Math.floor(chapterIndex / 4);
  const chapterTitle = chapters[chapterIndex];
  const isFirstChapter = chapterIndex === 0;
  const chapterIntro = isFirstChapter
    ? 'Глава рассматривает человека как биологическое, психическое, социальное и культурное существо. Разные области знания раскрывают отдельные стороны человеческой жизни, но ни одна из них не исчерпывает её полностью.'
    : 'Материалы этой главы будут добавляться по мере исследования и редакционной подготовки. Вы можете перейти к соседним главам или вернуться к оглавлению книги.';

  return `
    ${renderHierarchyBreadcrumbs([
      { label: `Книга ${state.currentBook}`, action: { attribute: 'data-book', value: state.currentBook } },
      { label: `Глава ${String(chapterIndex + 1).padStart(2, '0')}` },
    ], 'Навигация по главе')}
    ${pageHeader(`КНИГА ${state.currentBook} · ЧАСТЬ ${String(groupIndex + 1).padStart(2, '0')} · ГЛАВА ${String(chapterIndex + 1).padStart(2, '0')}`, chapterTitle, chapterIntro)}
    <div class="reading-layout">
      <div class="reading-main">
        ${isFirstChapter ? `
          <div class="chapter-article-list">
            ${chapterArticles.map((article, index) => {
              const isReadable = ['01-01', '01-02'].includes(article.id);
              return `
                <button class="chapter-article-row${isReadable ? '' : ' is-unavailable'}" data-article="${article.id}" type="button" ${isReadable ? '' : 'disabled aria-disabled="true"'}>
                  <span class="chapter-article-number">${String(index + 1).padStart(2, '0')}</span>
                  <span class="chapter-article-copy">
                    <strong>${escapeHtml(article.title)}</strong>
                    <span>${escapeHtml(article.description)}</span>
                    <small>${escapeHtml(article.status)}</small>
                  </span>
                  <span class="row-arrow" aria-hidden="true">↗</span>
                </button>
              `;
            }).join('')}
          </div>
        ` : `
          <div class="development-note">
            <span class="development-note-mark">В РАЗРАБОТКЕ</span>
            <strong>Материалы главы пока готовятся.</strong>
            <p>Структура книги уже позволяет перемещаться между главами. Статьи будут открываться по мере их подготовки.</p>
          </div>
        `}
        ${renderChapterPagination(chapterIndex)}
      </div>
      <aside class="reading-aside">
        <div class="aside-card">
          <span class="aside-title">ЧАСТЬ ${String(groupIndex + 1).padStart(2, '0')}</span>
          <p class="chapter-part-title">${escapeHtml(chapterGroups[groupIndex].title)}</p>
          ${chapterGroups[groupIndex].chapters.map((title, index) => {
            const itemIndex = groupIndex * 4 + index;
            return `<button class="aside-link${itemIndex === chapterIndex ? ' is-current' : ''}" data-chapter="${itemIndex}" type="button">${String(itemIndex + 1).padStart(2, '0')} · ${escapeHtml(title)}</button>`;
          }).join('')}
        </div>
      </aside>
    </div>
  `;
}

function renderArticle02Page() {
  return `
    ${renderArticleTopNavigation('01-02')}
    ${pageHeader('КНИГА 01 · ЧАСТЬ I · ГЛАВА 01 · СТАТЬЯ 1.2', 'Человек в системе научного и философского знания', 'Как разные науки и философские подходы исследуют человека, что каждый из них объясняет и где проходят его границы.')}
    <div class="reading-layout article-reading-layout">
      <article class="reading-main article-main">
        <div class="article-meta"><span>Междисциплинарный обзор</span><span>Экспериментальная редакция 0.2.0</span><span>Время чтения: около 18 минут</span></div>
        <div class="article-tools" aria-label="Инструменты чтения"><div class="article-tools-main">
          <button class="utility-button" id="readerSettingsToggle" type="button" aria-expanded="false" aria-controls="readerSettingsPanel"><span aria-hidden="true">Аа</span> Настройки чтения</button>
          <button class="utility-button" id="readerFocusToggle" type="button" aria-pressed="false"><span aria-hidden="true">◉</span> Сосредоточиться</button>
          <button class="utility-button pdf-download-button" type="button" data-download-pdf><span aria-hidden="true">↓</span> Скачать PDF</button>
        </div>
        <section class="reader-settings-panel" id="readerSettingsPanel" aria-label="Настройки чтения" hidden>
          <div class="settings-panel-heading"><strong>Настройки чтения</strong><span>Изменения сохраняются в этом браузере</span></div>
          <label class="reader-setting" for="readerFontSize"><span><strong>Размер текста</strong><output id="readerFontSizeValue">19 px</output></span><input id="readerFontSize" type="range" min="16" max="28" step="1" value="19"></label>
          <label class="reader-setting" for="readerWidth"><span><strong>Ширина текстового блока</strong><output id="readerWidthValue">Обычная</output></span><select id="readerWidth"><option value="680">Компактная</option><option value="780" selected>Обычная</option><option value="920">Широкая</option><option value="1040">Очень широкая</option><option value="1120">Максимальная</option></select></label>
          <label class="reader-setting" for="readerWarmth"><span><strong>Теплота всего фона</strong><output id="readerWarmthValue">0%</output></span><input id="readerWarmth" type="range" min="0" max="100" step="5" value="0"><small class="reader-setting-hint">Меняется оттенок всей страницы.</small></label>
          <div class="settings-panel-footer"><span>Можно вернуть исходное оформление в любой момент.</span><button class="text-button" id="readerReset" type="button">Сбросить настройки</button></div>
        </section></div>
        <div class="draft-status"><strong>Экспериментальная редакция · В разработке</strong><p>Статья открыта для чтения. Она проходит научную и редакционную проверку; формулировки и библиография могут уточняться.</p></div>
        <div class="article-body">${article02Html}</div>
        <div class="article-callout"><span class="callout-label">СВЯЗАННЫЕ МАТЕРИАЛЫ</span><p><button class="text-button" data-article="01-01" type="button">01.1 · Понятие человека</button> <span class="toolbar-separator">·</span> <span>01.3 · Основные подходы к пониманию человека — готовится</span></p></div>
      ${renderArticlePagination('01-02')}
      </article>
      <aside class="reading-aside article-aside"><div class="aside-card sticky-card">
        <span class="aside-title">СОДЕРЖАНИЕ</span>
        <a class="aside-link" href="#почему-одного-способа-познания-недостаточно">Почему одного способа познания недостаточно</a><a class="aside-link" href="#естественные-науки-человек-как-часть-живой-природы">Естественные науки</a><a class="aside-link" href="#психология-психика-поведение-и-развитие">Психология</a><a class="aside-link" href="#социальные-науки-человек-в-отношениях-и-институтах">Социальные науки</a><a class="aside-link" href="#гуманитарные-науки-история-язык-и-человеческие-смыслы">Гуманитарные науки</a><a class="aside-link" href="#философия-основания-понятия-и-ценности">Философия</a><a class="aside-link" href="#как-разные-дисциплины-исследуют-одну-жизненную-ситуацию">Одна жизненная ситуация</a><a class="aside-link" href="#многодисциплинарность-междисциплинарность-и-трансдисциплинарность">Интеграция знаний</a><a class="aside-link" href="#как-различать-факты-объяснения-и-оценки">Факты, объяснения и оценки</a><a class="aside-link" href="#можно-ли-создать-целостное-знание-о-человеке">Целостное знание</a><a class="aside-link" href="#conclusion">Заключение</a><a class="aside-link" href="#sources">Источники и литература</a>
        <div class="aside-divider"></div><span class="aside-title">СТАТУС МАТЕРИАЛА</span><span class="tag">В разработке</span>
      </div></aside>
    </div>
  `;
}

function renderArticlePage(state) {
  if (state.currentArticle === '01-02') return renderArticle02Page();
  return `
    ${renderArticleTopNavigation('01-01')}
    ${pageHeader('КНИГА 01 · ГЛАВА 01 · СТАТЬЯ 01', 'Понятие человека', 'Чтобы понять человека, важно увидеть его с разных сторон: как живое существо, личность, участника культуры и субъекта собственной жизни.')}
    <div class="reading-layout article-reading-layout">
      <article class="reading-main article-main">
        <div class="article-meta">
          <span>Философско-антропологическая статья</span>
          <span>Расширенная редакция 0.3</span>
          <span>Время чтения: около 20–25 минут</span>
        </div>
        <div class="article-tools" aria-label="Инструменты чтения и редактирования">
          <div class="article-tools-main">
            <button class="utility-button" id="readerSettingsToggle" type="button" aria-expanded="false" aria-controls="readerSettingsPanel"><span aria-hidden="true">Аа</span> Настройки чтения</button>
            <button class="utility-button" id="readerFocusToggle" type="button" aria-pressed="false"><span aria-hidden="true">◉</span> Сосредоточиться</button>
          <button class="utility-button pdf-download-button" type="button" data-download-pdf><span aria-hidden="true">↓</span> Скачать PDF</button>
            <button class="utility-button editor-open-button" id="articleEditToggle" type="button"><span aria-hidden="true">✎</span> Редактировать</button>
          </div>
          <section class="reader-settings-panel" id="readerSettingsPanel" aria-label="Настройки чтения" hidden>
            <div class="settings-panel-heading"><strong>Настройки чтения</strong><span>Изменения сохраняются в этом браузере</span></div>
            <label class="reader-setting" for="readerFontSize">
              <span><strong>Размер текста</strong><output id="readerFontSizeValue">19 px</output></span>
              <input id="readerFontSize" type="range" min="16" max="28" step="1" value="19">
            </label>
            <label class="reader-setting" for="readerWidth">
              <span><strong>Ширина текстового блока</strong><output id="readerWidthValue">Обычная</output></span>
              <select id="readerWidth">
                <option value="680">Компактная</option>
                <option value="780" selected>Обычная</option>
                <option value="920">Широкая</option>
                <option value="1040">Очень широкая</option>
                <option value="1120">Максимальная</option>
              </select>
            </label>
            <label class="reader-setting" for="readerWarmth">
              <span><strong>Теплота всего фона</strong><output id="readerWarmthValue">0%</output></span>
              <input id="readerWarmth" type="range" min="0" max="100" step="5" value="0">
              <small class="reader-setting-hint">Меняется оттенок всей страницы: фона, меню, панелей и области чтения.</small>
            </label>
            <div class="settings-panel-footer">
              <span>Можно вернуть исходное оформление в любой момент.</span>
              <button class="text-button" id="readerReset" type="button">Сбросить настройки</button>
            </div>
          </section>
          <section class="article-editor-toolbar" id="articleEditorToolbar" aria-label="Редактор статьи" hidden>
            <div class="editor-toolbar-title"><strong>Редактирование статьи</strong><span id="articleEditorStatus">Изменения пока не сохранены</span></div>
            <div class="editor-toolbar-actions">
              <button type="button" data-editor-command="bold" title="Жирный (⌘/Ctrl+B)"><strong>Ж</strong></button>
              <button type="button" data-editor-command="italic" title="Курсив (⌘/Ctrl+I)"><em>К</em></button>
              <button type="button" data-editor-command="formatBlock" data-editor-value="H2" title="Заголовок раздела">H2</button>
              <button type="button" data-editor-command="formatBlock" data-editor-value="P" title="Обычный абзац">Абзац</button>
              <button type="button" data-editor-command="formatBlock" data-editor-value="BLOCKQUOTE" title="Цитата">Цитата</button>
              <button type="button" data-editor-command="undo" title="Отменить">↶</button>
              <button type="button" data-editor-command="redo" title="Повторить">↷</button>
              <span class="editor-toolbar-separator"></span>
              <button type="button" class="editor-save-button" id="articleEditorSave">Сохранить</button>
              <button type="button" id="articleEditorExport">Скачать .md</button>
              <button type="button" id="articleEditorCancel">Отменить правки</button>
              <button type="button" id="articleEditorReset">Вернуть исходный текст</button>
            </div>
            <p class="editor-local-note">Демонстрационный редактор: черновик хранится только в этом браузере. Для публикации на общей платформе позже подключим редакционную систему.</p>
          </section>
        </div>
        <div class="article-body" data-editable-article="article-01-01-01">
          <p class="article-lead-paragraph">Кажется, на вопрос «что такое человек?» ответить легко. Перед нами живое существо: оно дышит, чувствует, думает, общается с другими и старается понять окружающий мир. Но стоит поискать точное определение, и простого ответа уже не хватает.</p>
          <p>Человека изучают разные науки и философские направления. Биология исследует его происхождение и устройство организма. Психология обращается к мышлению, чувствам и поведению. Антропология и история показывают, как человек жил в разных культурах и как менялись его представления о мире. Социология изучает отношения и общественные институты. Философия задаёт вопросы о свободе, достоинстве, сознании, смысле жизни и месте человека в мире.</p>
          <p>Каждый подход помогает увидеть что-то важное. Но ни один из них не охватывает человеческую жизнь целиком. Чтобы приблизиться к пониманию человека, стоит рассмотреть эти взгляды вместе — не смешивая их, а замечая, на какие вопросы отвечает каждый из них и где проходят границы его объяснения.</p>
          <p>Эта статья начинает такое рассмотрение. Мы обратимся к разным эпохам и культурным традициям, познакомимся с основными понятиями и попробуем сформулировать рабочее определение человека. Оно не будет последним словом в философском споре. Его задача — дать общую опору для дальнейшего изучения.</p>

          <h2 id="human-being">1. Человек как живое существо</h2>
          <p>С точки зрения биологии человек — представитель вида <em>Homo sapiens</em>. Его организм сформировался в ходе эволюции и подчиняется общим закономерностям живой природы. Человек дышит, питается, растёт, стареет, реагирует на изменения среды и зависит от состояния своего организма. Его жизнь связана с наследственностью, работой нервной системы, гормональными процессами и условиями окружающего мира.</p>
          <p>Это не второстепенная сторона человеческого существования. Мы не можем мыслить, чувствовать и действовать вне тела. Недостаток сна влияет на внимание, болезнь меняет привычный образ жизни, физическая усталость ограничивает возможности, а состояние здоровья нередко определяет то, какие цели человек может осуществить.</p>
          <p>Эволюционная биология помогает понять происхождение нашего вида, общие черты с другими животными и особенности человеческого развития. В книге «Происхождение человека и половой отбор» <button class="author-link" data-author="darwin" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Чарльз Дарвин</button> рассматривал человека как часть живой природы, имеющую общую эволюционную историю с другими видами. Современные исследования продолжают эту работу, изучая происхождение человеческих способностей, социального поведения и сотрудничества.</p>
          <p>Но биологическое описание не отвечает на все вопросы. Оно помогает понять, как устроен организм и как возник наш вид, однако само по себе не объясняет, почему люди создают языки, сочиняют музыку, воспитывают детей, спорят о справедливости, строят города и передают знания следующим поколениям.</p>
          <p>Человек не отделён от природы, но и не сводится к ней. Его жизнь складывается во взаимодействии организма, среды, общения, деятельности и накопленного опыта.</p>

          <h2 id="person-words">2. Человек, индивид, личность и индивидуальность</h2>
          <p>В обычной речи эти слова нередко употребляются как близкие по смыслу. В философии и науках о человеке между ними проводят различия. Они нужны не ради терминологической сложности, а для того, чтобы точнее обозначать разные стороны человеческой жизни.</p>
          <h3 id="individual">Индивид</h3>
          <p><strong>Индивид</strong> — отдельный представитель человеческого вида. Когда мы говорим о человеке как об индивиде, мы имеем в виду конкретное живое существо со своими телесными и наследственными особенностями. В этом значении каждый человек является индивидом с самого начала своей жизни.</p>
          <h3 id="personality">Личность</h3>
          <p><strong>Личность</strong> — понятие более сложное. В разных психологических и философских теориях оно имеет неодинаковый смысл. В самом общем приближении личностью называют человека как участника общественной и культурной жизни: того, кто вступает в отношения с другими, осваивает язык и нормы, формирует мотивы и убеждения, ставит цели, принимает решения и отвечает за поступки.</p>
          <p>Личность не появляется в готовом виде при рождении. Она складывается в течение жизни. На её развитие влияют природные особенности, воспитание, обучение, общение, труд, культурная среда, жизненные обстоятельства и собственная активность человека. При этом человек не просто копирует окружающих. Он осваивает опыт, переосмысливает его и постепенно вырабатывает собственное отношение к миру.</p>
          <p>Не существует одного определения личности, которое одинаково использовали бы все философы и психологи. Одни авторы изучали её развитие, другие — внутреннюю организацию мотивов, третьи — свободу и нравственное достоинство. Поэтому полезно рассмотреть несколько влиятельных подходов.</p>
          <h3 id="personality-views">Как разные авторы понимали личность</h3>
          <div class="personality-view-list">
            <section class="personality-view">
              <h4><button class="author-link" data-author="vygotsky" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Лев Выготский</button> — развитие личности в культуре</h4>
              <p>В культурно-историческом подходе <button class="author-link" data-author="vygotsky" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Лев Выготский</button> показал, что развитие высших психических функций человека связано с общением, языком и освоением культурных средств. То, что сначала возникает во взаимодействии ребёнка с другими людьми, постепенно становится частью его собственной внутренней деятельности. Этот подход помогает понять, как человек учится управлять вниманием, памятью, речью и поведением. При этом не следует приписывать Выготскому одно завершённое определение личности: его вклад заключается прежде всего в исследовании культурно-исторических условий психического развития.</p>
              <small class="personality-source-note">Для изучения: «Мышление и речь»; «История развития высших психических функций»; обзор культурно-исторической психологии в <a href="https://www.cambridge.org/core/books/cambridge-handbook-of-culturalhistorical-psychology/introducing-vygotskys-culturalhistorical-psychology/D642043115FA145B9B2090E140706423" target="_blank" rel="noopener noreferrer">Cambridge University Press</a>.</small>
            </section>
            <section class="personality-view">
              <h4><button class="author-link" data-author="rubinstein" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Сергей Рубинштейн</button> — личность как субъект жизни</h4>
              <p><button class="author-link" data-author="rubinstein" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Сергей Рубинштейн</button> рассматривал человека в единстве сознания, деятельности и мира. Личность не только испытывает влияние обстоятельств, но и сама действует, строит отношения с действительностью и отвечает на происходящее. В работе «Человек и мир» особое место занимает человек как субъект жизни — не пассивный участник событий, а тот, кто способен осмысливать их, занимать собственную позицию и влиять на ход своей жизни.</p>
              <small class="personality-source-note">Для изучения: «Основы общей психологии»; «Человек и мир».</small>
            </section>
            <section class="personality-view">
              <h4><button class="author-link" data-author="leontiev" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Алексей Леонтьев</button> — личность и система мотивов</h4>
              <p><button class="author-link" data-author="leontiev" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Алексей Леонтьев</button> связывал становление личности с развитием деятельности и её мотивов. Важна не сумма отдельных черт, а складывающаяся в жизни система отношений и иерархия мотивов. Поступки человека становятся понятнее, когда мы видим, ради чего он действует, какие цели считает важными и какое место разные побуждения занимают в его жизни. Это деятельностная теория, сложившаяся в определённом историческом и философском контексте; её понятия необходимо изучать внимательно, не превращая в универсальную схему для любого случая.</p>
              <small class="personality-source-note">Для изучения: «Деятельность. Сознание. Личность»; «Проблемы развития психики»; <a href="https://www.lchc.ucsd.edu/MCA/Paper/leontev/index.html" target="_blank" rel="noopener noreferrer">текст книги на площадке Laboratory of Comparative Human Cognition</a>.</small>
            </section>
            <section class="personality-view">
              <h4><button class="author-link" data-author="ananyev" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Борис Ананьев</button> — человек как предмет комплексного познания</h4>
              <p><button class="author-link" data-author="ananyev" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Борис Ананьев</button> предложил рассматривать человека сразу в нескольких взаимосвязанных качествах: как индивида, личность, субъекта деятельности и индивидуальность. Такой подход помогает не смешивать биологические особенности, общественное положение, активность и неповторимые свойства конкретного человека. Он особенно близок задаче этой книги: увидеть человека целостно, не сводя его к одному измерению.</p>
              <small class="personality-source-note">Для изучения: «Человек как предмет познания».</small>
            </section>
            <section class="personality-view">
              <h4><button class="author-link" data-author="kant" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Иммануил Кант</button> — личность, автономия и достоинство</h4>
              <p><button class="author-link" data-author="kant" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Иммануил Кант</button> рассматривал личность прежде всего в нравственном и практическом измерении. Человек как разумное существо способен руководствоваться принципами и признавать моральный закон. Отсюда вытекает требование относиться к человеку как к цели самой по себе, а не только как к средству. Это не психологическое описание черт личности, а философское обоснование автономии и достоинства.</p>
              <small class="personality-source-note">Для изучения: «Основоположение к метафизике нравов»; академический обзор <a href="https://plato.stanford.edu/entries/kant-moral/" target="_blank" rel="noopener noreferrer">Stanford Encyclopedia of Philosophy</a>.</small>
            </section>
            <section class="personality-view">
              <h4><button class="author-link" data-author="berdyaev" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Николай Бердяев</button> — личность, свобода и творчество</h4>
              <p><button class="author-link" data-author="berdyaev" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Николай Бердяев</button> различал индивидуальность и личность. Индивидуальность он связывал с природной и социальной неповторимостью человека, а личность понимал как духовную, свободную и творческую реальность. Личность, в его мысли, нельзя свести к принадлежности к обществу или биологическому виду. Этот взгляд основан на религиозной философии Бердяева и не является общепринятым научным определением, но важен для разговора о свободе и достоинстве.</p>
              <small class="personality-source-note">Для изучения: «О назначении человека»; «Смысл творчества».</small>
            </section>
            <section class="personality-view">
              <h4><button class="author-link" data-author="gyekye" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Кваме Гьекье</button> и <button class="author-link" data-author="wiredu" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Кваси Виреду</button> — личность и община</h4>
              <p>В философии акан, которую исследовали <button class="author-link" data-author="wiredu" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Кваси Виреду</button> и <button class="author-link" data-author="gyekye" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Кваме Гьекье</button>, личность рассматривается в тесной связи с общиной и нравственными отношениями. При этом сами философы не предлагают одного и того же ответа. Виреду и Гьекье по-разному оценивают роль врождённых качеств, общественного признания, личной свободы и ответственности. Их дискуссия показывает, что в разных культурах вопрос о личности может быть устроен иначе, чем в привычной европейской традиции.</p>
              <small class="personality-source-note">Для изучения: «Person and Community: Ghanaian Philosophical Studies»; академический обзор <a href="https://plato.stanford.edu/entries/akan-person/" target="_blank" rel="noopener noreferrer">Akan Philosophy of the Person</a>.</small>
            </section>
          </div>
          <p class="editorial-note"><strong>Важно различать.</strong> Эти подходы отвечают на разные вопросы. Выготский исследовал культурное развитие психических функций; Рубинштейн — человека как субъекта жизни и деятельности; Леонтьев — связь деятельности, мотивов и личности; Ананьев — комплексное строение человекознания. Кант говорит о нравственном статусе разумного существа, Бердяев — о духовной свободе, а философы акан — о связи личности и общины. Их нельзя механически объединить в одну теорию.</p>
          <h3 id="individuality">Индивидуальность</h3>
          <p><strong>Индивидуальность</strong> — неповторимое своеобразие человека. Даже люди, выросшие в одной семье или учившиеся в одной школе, не становятся одинаковыми. У каждого складывается своё сочетание телесных особенностей, способностей, интересов, переживаний, привычек, воспоминаний и жизненных решений.</p>
          <p>Индивидуальность не означает, что человек полностью независим от общества. Напротив, она формируется в отношениях с другими людьми, но не исчерпывается ими. Человек может разделять культурные нормы и одновременно по-своему понимать их, принимать или оспаривать.</p>
          <h3 id="subject">Субъект</h3>
          <p>Понятие <strong>субъекта</strong> подчёркивает способность человека воспринимать и осмыслять происходящее, ставить цели, принимать решения и действовать. Человек не только испытывает влияние окружающего мира. Он может вступать с ним во взаимодействие, создавать новое, менять обстоятельства и отвечать за свои поступки.</p>
          <p>Субъектность не означает полной независимости. Человек ограничен телом, временем, доступными ресурсами, обществом и обстоятельствами, которые не выбирал. Но даже в этих пределах у него остаётся определённое пространство понимания, выбора и действия.</p>
          <h3 id="personhood">Личность, персона и личная идентичность: почему важно не смешивать понятия</h3>
          <p>В философской литературе на английском языке часто используется слово <em>person</em>, которое переводят как «лицо», «личность» или «персона». В философии оно может обозначать существо, обладающее определённым моральным, правовым или метафизическим статусом. Это не всегда совпадает с психологическим понятием личности.</p>
          <p>Есть и другой вопрос — личная идентичность: что делает человека тем же самым человеком на протяжении жизни, несмотря на изменения тела, памяти, характера и взглядов? Этот вопрос отличается от вопроса о том, какие качества составляют характер или социальный образ человека. В современной философии личной идентичности обсуждаются телесная непрерывность, память, сознание, психологическая связь и другие критерии. <a href="https://plato.stanford.edu/entries/identity-personal/" target="_blank" rel="noopener noreferrer">Обзор проблемы личной идентичности</a> показывает, что под одним названием скрывается несколько разных вопросов.</p>
          <p>В этой статье мы будем использовать слово «личность» преимущественно в психологическом и философско-антропологическом смысле, а понятия «моральный статус», «правосубъектность» и «личная идентичность» будем оговаривать отдельно.</p>

          <h2 id="traditions">3. Разные традиции — разные вопросы о человеке</h2>
          <p>История философии не развивалась по одной прямой линии. Размышления о человеке возникали в разных обществах, языках и религиозных традициях. Они отвечали на разные жизненные вопросы: что такое душа, как стать достойным человеком, что значит исполнять свой долг, как устроено сознание, в чём заключается свобода и как жить рядом с другими.</p>
          <p>Ниже мы рассмотрим несколько влиятельных направлений. Это не полный обзор мировой философии и не попытка свести каждую культуру к нескольким именам. Задача — показать разнообразие вопросов и подходов, с которыми предстоит работать дальше.</p>
          <h3 id="greek-tradition">Античная Греция: разум, душа и общественная жизнь</h3>
          <p>В древнегреческой мысли важное место занимали вопросы о душе, разуме, добродетели и справедливой жизни. <button class="author-link" data-author="plato" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Платон</button> рассматривал душу, познание и внутренний порядок человека. В его диалогах человек предстаёт существом, которое способно искать истину, спорить с собственными убеждениями и воспитывать в себе стремление к справедливости.</p>
          <p><button class="author-link" data-author="aristotle" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Аристотель</button> исследовал душу как начало жизни и способности живого существа, а человека — как существо, способное к разумной деятельности и совместной жизни. В «Никомаховой этике» он связывал человеческое благо с деятельностью в соответствии с добродетелью, а в «Политике» подчёркивал, что человеческая жизнь разворачивается в сообществе. Его известное определение человека как «политического животного» следует понимать в контексте античного представления о полисе, а не как утверждение о том, что всякий человек обязан заниматься современной политикой.</p>
          <p>Стоики — <button class="author-link" data-author="epictetus" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Эпиктет</button> и <button class="author-link" data-author="marcus-aurelius" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Марк Аврелий</button> — обращали внимание на способность человека работать со своими суждениями, различать зависящее и не зависящее от него и сохранять нравственную позицию в сложных обстоятельствах. Эпикур, в свою очередь, размышлял о страхе смерти, удовольствии и спокойствии. Эти школы по-разному отвечали на вопрос о хорошей жизни, но каждая связывала человеческое благополучие с определённым способом мышления и действия.</p>
          <h3 id="indian-tradition">Индийская мысль: самость, действие и освобождение</h3>
          <p>В индийских философских традициях вопрос о человеке часто связывался с проблемами сознания, самости, долга и освобождения. В некоторых Упанишадах обсуждается понятие <em>атмана</em> — внутреннего основания или истинного «Я». В традициях веданты соотношение атмана и Брахмана получало разные толкования.</p>
          <p>В «Бхагавад-гите» важное место занимают долг (<em>дхарма</em>), действие, знание и отношение к плодам поступков. Разговор Кришны и Арджуны раскрывает нравственную и духовную проблему: как действовать, когда долг, привязанности и сомнения вступают в противоречие. Текст предлагает несколько путей духовного совершенствования, но его толкования различаются в разных школах индуистской мысли.</p>
          <p>Буддийская философия предлагает иной взгляд. В учении об <em>анатмане</em> отвергается представление о неизменном, независимом и постоянном «Я», которое существовало бы отдельно от телесных и психических процессов. Человеческое существование рассматривается через взаимосвязанные и изменяющиеся составляющие опыта. <button class="author-link" data-author="nagarjuna" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Нагарджуна</button> развивал анализ зависимости явлений и критиковал представление об их самостоятельной неизменной сущности.</p>
          <p>Поэтому нельзя говорить об одной «индийской концепции человека». Учения Упанишад, различных школ веданты и буддийских направлений расходятся в понимании самости, сознания и освобождения. Для добросовестного сравнения нужно сохранять эти различия, а не переводить все понятия на язык современной психологии.</p>
          <h3 id="chinese-tradition">Китайская мысль: воспитание, отношения и нравственное становление</h3>
          <p>В классической китайской философии большое внимание уделялось тому, как человек становится достойным участником семьи и общества. <button class="author-link" data-author="confucius" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Конфуций</button> связывал нравственное развитие с обучением, уважением, ответственностью и практикой правильных отношений. Он не отделял личное совершенствование от того, как человек ведёт себя с родителями, друзьями, правителями и другими членами общества.</p>
          <p><button class="author-link" data-author="mencius" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Мэн-цзы</button> защищал мысль о природных предпосылках нравственного развития. Он обращал внимание на такие человеческие склонности, как сострадание, чувство стыда, уважение и способность различать правильное и неправильное. Эти начальные побуждения, по его мысли, могут развиваться благодаря воспитанию и практике.</p>
          <p><button class="author-link" data-author="xunzi" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Сюнь-цзы</button> спорил с Мэн-цзы и подчёркивал, что природные желания сами по себе не обеспечивают нравственной жизни. Человеку необходимы обучение, сознательные усилия, общественные нормы и ритуал. Их спор не сводится к вопросу, «добрый» или «злой» человек от рождения. Он затрагивает более глубокую проблему: какие природные склонности есть у людей и какую роль в нравственном становлении играют воспитание и общественные институты.</p>
          <p>Даосская традиция, представленная текстами «Дао дэ цзин» и «Чжуан-цзы», предлагает другой акцент: она размышляет о естественности, свободе от чрезмерного принуждения и ограниченности искусственных правил. В целом китайская мысль позволяет увидеть человека не только как отдельное сознание, но и как участника отношений, которые требуют постоянного нравственного внимания.</p>
          <h3 id="islamic-tradition">Исламская философия: разум, душа и самопознание</h3>
          <p>В средневековом исламском мире развивалась богатая философская традиция, которая осмысляла наследие Платона и Аристотеля, сопоставляла его с богословием и создавала собственные концепции познания и человеческого совершенствования.</p>
          <p><button class="author-link" data-author="alfarabi" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Аль-Фараби</button> рассматривал разум, счастье и добродетельную жизнь, связывая человеческое совершенствование с образованием и устройством общества. В трактате о добродетельном городе он обсуждал, каким образом совместная жизнь может помогать людям достигать общего блага.</p>
          <p><button class="author-link" data-author="ibn-sina" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Ибн Сина</button> исследовал способности души, восприятие и разум. С его именем связан известный мысленный эксперимент «парящий человек»: человеку предлагают представить, что он существует без чувственного контакта с окружающим миром. Этот образ используется для обсуждения непосредственного самосознания и отношения души к телу. Современные исследователи подчёркивают, что эксперимент связан с конкретной метафизической системой Ибн Сины и не является простым психологическим доказательством существования души.</p>
          <p><button class="author-link" data-author="ibn-rushd" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Ибн Рушд</button> развивал философское наследие Аристотеля, в том числе его рассуждения о душе и разуме. <button class="author-link" data-author="ibn-arabi" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Ибн Араби</button> исследовал духовное познание и место человека в суфийской картине мира. Эти авторы принадлежат к различным интеллектуальным направлениям; их нельзя объединять в одну доктрину только на основании религиозной принадлежности.</p>
          <h3 id="african-tradition">Африканская философия: личность, община и ответственность</h3>
          <p>В ряде африканских философских традиций особое внимание уделяется тому, как человек связан с общиной. Эта связь может рассматриваться через язык, воспитание, взаимную помощь, общественное признание и ответственность перед другими.</p>
          <p>В философии народа акан вопрос о личности исследовали <button class="author-link" data-author="wiredu" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Кваси Виреду</button> и <button class="author-link" data-author="gyekye" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Кваме Гьекье</button>. Они по-разному объясняли, как соотносятся врождённые качества, общественное признание, нравственное развитие и личная автономия. <button class="author-link" data-author="menkiti" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Ифеаньи Менкити</button> подчёркивал первостепенную роль общины в становлении личности. Гьекье возражал против такой сильной версии коммунитаризма и защищал более умеренное понимание, при котором общественная укоренённость не отменяет самостоятельности человека.</p>
          <p>Эта дискуссия важна для нашего исследования не как доказательство того, что все африканские общества понимают личность одинаково. Напротив, она показывает внутреннее разнообразие африканской философии и помогает точнее поставить вопрос: насколько личность формируется через общество и какие права и свободы должны сохраняться за отдельным человеком?</p>
          <p>Сходные вопросы обсуждаются в работах Джона Мбити и современных исследователей концепции <em>ubuntu</em>, но и здесь необходимо избегать обобщений. Африканские культуры и философские направления не составляют единой системы взглядов.</p>
          <h3 id="european-tradition">Европейская философия: сознание, свобода и достоинство</h3>
          <p>В европейской философии Нового времени особое значение приобрели вопросы сознания, самосознания и личной идентичности. <button class="author-link" data-author="descartes" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Рене Декарт</button> искал основания достоверного знания и обращался к мышлению как к исходной точке философского исследования. <button class="author-link" data-author="locke" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Джон Локк</button> связал вопрос о личности с сознанием и памятью. <button class="author-link" data-author="hume" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Дэвид Юм</button> поставил под сомнение представление о неизменной самости, которую можно было бы обнаружить за потоком впечатлений.</p>
          <p><button class="author-link" data-author="kant" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Иммануил Кант</button> рассматривал человека как разумное существо, способное к автономному нравственному действию. Его идея достоинства имеет особое значение: человека нельзя оценивать лишь по его полезности, общественному положению или способности служить чужим целям.</p>
          <p>В XIX и XX веках философская антропология попыталась объединить знания о человеке, полученные разными дисциплинами. <button class="author-link" data-author="scheler" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Макс Шелер</button> исследовал положение человека среди живых существ и роль духовного измерения. <button class="author-link" data-author="plesner" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Гельмут Плеснер</button> рассматривал человека как телесное существо, способное занимать рефлексивную позицию по отношению к самому себе. <button class="author-link" data-author="cassirer" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Эрнст Кассирер</button> обращал внимание на язык, миф, искусство и науку как символические формы, через которые человек осмысляет мир.</p>
          <p><button class="author-link" data-author="merleau-ponty" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Морис Мерло-Понти</button> подчёркивал значение телесности и восприятия. <button class="author-link" data-author="buber" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Мартин Бубер</button> исследовал диалог и встречу с другим человеком. <button class="author-link" data-author="arendt" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Ханна Арендт</button> анализировала деятельность и общий мир, который люди создают совместно. <button class="author-link" data-author="beauvoir" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Симона де Бовуар</button> рассматривала свободу в конкретных обстоятельствах и показывала, как социальные условия могут ограничивать человеческие возможности.</p>
          <p>В более поздней философии <button class="author-link" data-author="ricoeur" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Поль Рикёр</button> исследовал самость, повествовательную идентичность и ответственность, а <button class="author-link" data-author="taylor" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Чарльз Тейлор</button> — исторические и культурные основания современного самопонимания. Эти направления помогают увидеть, что вопрос о человеке включает не только устройство сознания, но и телесность, язык, историю, отношения и способность отвечать за собственные действия.</p>
          <h3 id="russian-tradition">Русская философия и отечественная психология</h3>
          <p>Русская философская традиция уделяла большое внимание внутреннему миру человека, свободе, нравственности и духовному поиску. <button class="author-link" data-author="solovyov" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Владимир Соловьёв</button> исследовал добро, нравственное совершенствование и идею всеединства. <button class="author-link" data-author="berdyaev" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Николай Бердяев</button> размышлял о свободе, творчестве и неповторимости личности. <button class="author-link" data-author="frank" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Семён Франк</button> обращался к внутреннему опыту и пределам рационального познания, а <button class="author-link" data-author="florensky" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Павел Флоренский</button> исследовал связь истины, символа и духовной жизни.</p>
          <p>В отечественной психологии особое место занимают <button class="author-link" data-author="vygotsky" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Лев Выготский</button>, <button class="author-link" data-author="rubinstein" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Сергей Рубинштейн</button>, <button class="author-link" data-author="leontiev" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Алексей Леонтьев</button> и <button class="author-link" data-author="ananyev" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Борис Ананьев</button>. Их подходы различаются, но каждый из них помогает рассматривать человека в развитии, деятельности и отношениях с миром.</p>
          <p><button class="author-link" data-author="bakhtin" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Михаил Бахтин</button> исследовал диалогическую природу человеческого опыта и ответственность поступка. Его мысль особенно важна для понимания того, что человек формируется не только в размышлении о себе, но и в обращении к другому, в ответе и встрече.</p>
          <p>Советская психология развивалась в определённом научном и идеологическом контексте. Её сильные теоретические идеи нужно изучать вместе с историей их формирования, различиями между школами и современными дискуссиями. Нельзя автоматически принимать все положения этой традиции, но столь же неверно отвергать их только из-за происхождения.</p>

          <h2 id="culture">4. Человек как существо, живущее в культуре</h2>
          <p>Человек рождается в мире, который уже создан предыдущими поколениями. До него существуют язык, семейные отношения, обычаи, знания, способы труда, правила совместной жизни и произведения искусства. В течение жизни он осваивает этот мир и постепенно вносит в него собственный вклад.</p>
          <p>Культура — это не только музеи, книги и произведения искусства. Она включает язык, символы, знания, нормы, навыки и формы совместной деятельности. Благодаря культуре люди передают опыт, который невозможно полностью заново открыть за одну жизнь.</p>
          <p>Работы Выготского помогают понять, как культурные средства участвуют в развитии мышления и саморегуляции. Кассирер показывает символическое измерение человеческой жизни. Современные исследования культурной эволюции — например, работы <button class="author-link" data-author="tomasello" aria-haspopup="dialog" aria-controls="authorPopover" type="button">Майкла Томаселло</button> — изучают совместное внимание, обучение и сотрудничество как условия накопления коллективного опыта.</p>
          <p>Культура не просто окружает человека. Она становится частью его способов воспринимать мир, объяснять происходящее и взаимодействовать с другими. При этом люди не только наследуют культуру: они спорят с традициями, изменяют нормы, создают новые формы искусства и знания.</p>

          <h2 id="activity">5. Человек как деятельное существо</h2>
          <p>Человек не только наблюдает за миром. Он действует в нём. Мы строим жилища, выращиваем пищу, заботимся о близких, исследуем природу, создаём произведения искусства, воспитываем детей, организуем сообщества и разрабатываем технологии.</p>
          <p>Деятельность связывает внутренний мир человека с окружающей действительностью. В ней проявляются цели, мотивы, знания и отношения. Через деятельность человек не только меняет мир, но и сам приобретает опыт, развивает способности и пересматривает представления о себе.</p>
          <p>Для Рубинштейна человек раскрывается в единстве сознания и деятельности. Леонтьев исследовал структуру деятельности, мотивы и их роль в становлении личности. Эти подходы не сводят человека к пассивной реакции на внешние стимулы: они обращают внимание на то, как человек вступает в реальные отношения с миром и преобразует их.</p>
          <p>Но деятельность не следует понимать только как труд или производство. К ней относятся познание, игра, общение, творчество, обучение, забота и другие формы человеческой активности. Некоторые из них направлены на практический результат, другие ценны сами по себе.</p>

          <h2 id="relationships">6. Человек как существо, живущее среди других</h2>
          <p>Ни один человек не начинает жизнь самостоятельно. Каждый появляется на свет в определённой среде, зависит от заботы других людей, постепенно осваивает язык и учится взаимодействовать с окружающими. Отношения сопровождают нас на протяжении всей жизни.</p>
          <p>Через отношения человек получает поддержку, учится понимать других, формирует представления о справедливости и ответственности. Он может сохранять самостоятельность, но эта самостоятельность развивается не в изоляции, а среди людей.</p>
          <p>В книге «Я и Ты» Мартин Бубер исследовал различие между отношением к другому как к объекту и встречей с ним как с самостоятельным «Ты». В философии Арендт человек появляется в общем мире через речь и действие. В конфуцианской мысли нравственное становление также неотделимо от отношений и практики уважения.</p>
          <p>Признание социальной природы человека не означает, что общество должно полностью определять его судьбу. Человеку необходимы отношения и одновременно возможность сохранять личные убеждения, свободу и собственное пространство. Вопрос о том, как сочетать принадлежность и самостоятельность, станет одной из сквозных тем следующих книг.</p>

          <h2 id="self-awareness">7. Самосознание и способность размышлять о себе</h2>
          <p>Человек способен не только переживать события, но и спрашивать себя, почему он поступил именно так, что для него важно, каким человеком он хочет стать и за что готов отвечать. Эту способность принято называть рефлексией — осмыслением собственных мыслей, чувств, поступков и жизненных решений.</p>
          <p>Самосознание помогает человеку замечать противоречия, пересматривать убеждения и учиться на опыте. Оно не гарантирует правильных выводов: человек может ошибаться, оправдывать себя и неверно понимать собственные мотивы. Но возможность посмотреть на себя со стороны создаёт пространство для изменения.</p>
          <p>В разных традициях самопознание понимается по-разному. Для Августина оно связано с внутренним опытом и памятью; для Декарта — с исследованием сознания и достоверности; в некоторых индийских школах — с поиском истинного основания «Я»; в буддийской философии — с анализом изменчивых процессов опыта и критикой представления о постоянной самости. Эти подходы нельзя свести к одному психологическому упражнению: они исходят из разных представлений о человеке и мире.</p>

          <h2 id="limits">8. Можно ли дать единое определение человека?</h2>
          <p>После знакомства с разными подходами возникает закономерный вопрос: возможно ли всё-таки сформулировать единое определение человека?</p>
          <p>В современной философии нет полного согласия даже относительно того, обозначает ли выражение «человеческая природа» один устойчивый набор свойств. Одни исследователи подчёркивают общие биологические и поведенческие особенности человеческого вида. Другие обращают внимание на историческую и культурную изменчивость человеческой жизни. Третьи считают, что вопрос о природе человека нельзя отделить от того, с какой целью мы его задаём: для научного объяснения, философского размышления или нравственной оценки.</p>
          <p>Это различие важно. Из того, что определённое поведение встречается в человеческих обществах, ещё не следует, что оно правильно. И наоборот: нравственный идеал не означает, что он автоматически описывает фактическое поведение людей. Нельзя выводить моральные правила непосредственно из биологических характеристик человека.</p>
          <p>Поэтому в рамках этой книги не следует искать одну короткую формулу, которая будто бы объяснит всё. Нам нужно рабочее определение, достаточно широкое для целостного рассмотрения и достаточно осторожное, чтобы не закрывать научные и философские вопросы.</p>

          <h2 id="definitions">9. Рабочие определения</h2>
          <div class="definition-block"><span class="definition-label">РАБОЧЕЕ ОПРЕДЕЛЕНИЕ ЧЕЛОВЕКА</span><p>Человек — живое, телесное и социальное существо вида <em>Homo sapiens</em>, которое развивается во взаимодействии с другими людьми и окружающей средой, осваивает и создаёт культуру, способно познавать мир, учиться, действовать и осмыслять собственную жизнь.</p></div>
          <div class="definition-block personality-definition-block"><span class="definition-label">РАБОЧЕЕ ОПРЕДЕЛЕНИЕ ЛИЧНОСТИ</span><p>Личность — человек как развивающийся субъект отношений и деятельности: он осваивает и переосмысливает культурный опыт, формирует мотивы, ценности и убеждения, ставит цели, действует, взаимодействует с другими и осознаёт собственную позицию в мире.</p></div>
          <p>Оба определения являются рабочими. Они объединяют биологическую, социальную, культурную и деятельностную стороны человеческой жизни, но не претендуют на окончательное решение споров о душе, самости, свободе или моральном статусе человека.</p>
          <p>В дальнейшем мы будем уточнять значения этих понятий в зависимости от предмета исследования. Например, в психологии личность рассматривается через развитие и организацию психической жизни; в философии права — через достоинство и статус; в социальной философии — через отношения, общность и ответственность. Такое различение поможет избежать путаницы.</p>

          <h2 id="dignity">10. Человеческое достоинство и границы определения</h2>
          <p>Говоря о человеке, важно помнить о его достоинстве. Ценность человеческой жизни не должна зависеть от образования, богатства, общественного положения, физической силы или способности приносить пользу.</p>
          <p>Ребёнок ещё не обладает опытом взрослого человека. Тот, кто переживает болезнь или ограничение возможностей, может нуждаться в постоянной помощи. Пожилой человек может утратить некоторые способности, которыми обладал прежде. Но ни одно из этих обстоятельств не делает его менее достойным уважения.</p>
          <p>Человеческое достоинство — не измеряемая величина и не награда за достижения. Это нравственный и правовой принцип, который требует относиться к человеку не только как к средству, ресурсу или носителю полезных функций, но как к самостоятельному субъекту, чьи интересы и права необходимо учитывать.</p>
          <p>Вопросы достоинства, свободы, ответственности и справедливости мы подробно рассмотрим в следующих главах. Здесь важно обозначить исходную позицию: никакое рабочее определение человека не должно превращаться в инструмент исключения тех, кто не соответствует идеалу силы, разума, самостоятельности или продуктивности.</p>

          <h2 id="conclusion">Заключение</h2>
          <p>Вопрос о том, что такое человек, не имеет простого ответа. Биология показывает его место среди живых существ. Психология изучает психическую жизнь и развитие. Социальные науки рассматривают отношения, институты и культуру. Философия обращается к вопросам свободы, достоинства, познания и смысла.</p>
          <p>Разные интеллектуальные традиции обращают внимание на разные стороны человеческого существования. Античные мыслители размышляли о разуме и добродетели. Индийские школы исследовали самость, действие и освобождение. Китайская философия уделяла внимание воспитанию и отношениям. Исламские философы изучали душу и разум. Африканские мыслители обсуждали связь личности и общины. Европейская и русская философия, а также отечественная психология развивали представления о сознании, свободе, деятельности, культуре и достоинстве.</p>
          <p>Ни одна из этих традиций не должна становиться единственным источником понимания человека. Их нужно изучать в собственном историческом контексте, сопоставлять друг с другом и проверять там, где речь идёт о научных фактах.</p>
          <p>Человек принадлежит природе, живёт среди других людей, наследует культуру и способен менять мир вокруг себя. Он зависит от обстоятельств, но может размышлять о них, выбирать и действовать. Понимание человеческой жизни начинается с признания этой сложности.</p>
          <p><strong>Чем внимательнее мы изучаем человека, тем яснее видим, насколько важно рассматривать его целостно — с уважением к его природе, свободе, достоинству и неповторимости.</strong></p>
        </div>
        <section class="article-sources" id="sources">
          <div class="section-head section-head-compact"><div><span class="page-kicker">БИБЛИОГРАФИЯ</span><h2>Источники и литература</h2></div></div>
          <p>Ниже собраны первоисточники и исследовательские работы, которые помогают раскрыть тему человека в разных традициях. Это не окончательный перечень всех публикаций по теме, а расширяемая рабочая библиография. Для научной редакции необходимо сверить конкретные издания, переводы и страницы, на которые опираются отдельные положения.</p>
          <h3>Античная философия</h3>
          <ol class="source-list">
            <li>Платон. «Апология Сократа»; «Федон»; «Государство»; «Федр».</li>
            <li>Аристотель. «О душе»; «Никомахова этика»; «Политика».</li>
            <li>Эпикур. «Письмо к Менекею»; «Главные мысли».</li>
            <li>Эпиктет. «Энхиридион» («Руководство»).</li>
            <li>Марк Аврелий. «Размышления».</li>
            <li>Плотин. «Эннеады».</li>
          </ol>
          <h3>Индийские философские и духовные традиции</h3>
          <ol class="source-list">
            <li>«Брихадараньяка-упанишада».</li>
            <li>«Чхандогья-упанишада».</li>
            <li>«Катха-упанишада».</li>
            <li>«Бхагавад-гита».</li>
            <li>Палийский канон: «Дигха-никая», «Мадджхима-никая», «Самъютта-никая».</li>
            <li>Нагарджуна. «Муламадхьямака-карика» («Коренные строфы о Срединном пути»).</li>
            <li>Васубандху. «Абхидхармакоша» и комментарий к ней.</li>
            <li>Шанкара. Комментарии к Упанишадам и «Брахма-сутрам».</li>
          </ol>
          <h3>Китайская философия</h3>
          <ol class="source-list">
            <li>Конфуций. «Лунь юй» («Беседы и суждения»).</li>
            <li>Мэн-цзы. «Мэн-цзы».</li>
            <li>Сюнь-цзы. «Сюнь-цзы», в особенности глава «Человеческая природа дурна».</li>
            <li>Лао-цзы. «Дао дэ цзин».</li>
            <li>Чжуан-цзы. «Чжуан-цзы».</li>
          </ol>
          <h3>Исламская философия</h3>
          <ol class="source-list">
            <li>Аль-Фараби. «Трактат о взглядах жителей добродетельного города»; «О достижении счастья».</li>
            <li>Ибн Сина. «Книга исцеления», разделы о душе; «Указания и наставления».</li>
            <li>Ибн Рушд. Большие комментарии к трактату Аристотеля «О душе».</li>
            <li>Аль-Газали. «Возрождение религиозных наук».</li>
            <li>Ибн Араби. «Геммы мудрости»; «Мекканские откровения».</li>
          </ol>
          <h3>Африканская философия</h3>
          <ol class="source-list">
            <li>Мбити Дж. «African Religions and Philosophy».</li>
            <li>Мэнкити И. «Person and Community in African Traditional Thought».</li>
            <li>Виреду К. «Cultural Universals and Particulars»; «The African Concept of Personhood».</li>
            <li>Гьекье К. «An Essay on African Philosophical Thought»; «Tradition and Modernity».</li>
            <li>Wiredu K., Gyekye K. (eds.). «Person and Community: Ghanaian Philosophical Studies».</li>
            <li>Metz T. «An African Theory of Moral Status: A Relational Alternative to Individualism and Holism».</li>
          </ol>
          <h3>Европейская философия и философская антропология</h3>
          <ol class="source-list">
            <li>Августин. «Исповедь».</li>
            <li>Фома Аквинский. «Сумма теологии», вопросы о душе, разуме и воле.</li>
            <li>Декарт Р. «Размышления о первой философии»; «Рассуждение о методе».</li>
            <li>Локк Дж. «Опыт о человеческом разумении».</li>
            <li>Юм Д. «Трактат о человеческой природе»; «Исследование о человеческом познании».</li>
            <li>Кант И. «Антропология с прагматической точки зрения»; «Основоположение к метафизике нравов».</li>
            <li>Дарвин Ч. «Происхождение человека и половой отбор».</li>
            <li>Шелер М. «Положение человека в космосе».</li>
            <li>Плеснер Г. «Ступени органического и человек».</li>
            <li>Кассирер Э. «Опыт о человеке»; «Философия символических форм».</li>
            <li>Бубер М. «Я и Ты».</li>
            <li>Мерло-Понти М. «Феноменология восприятия».</li>
            <li>Арендт Х. «Vita activa, или О деятельной жизни».</li>
            <li>Бовуар С. де. «Этика неоднозначности»; «Второй пол».</li>
            <li>Рикёр П. «Я-сам как другой».</li>
            <li>Тейлор Ч. «Истоки самости».</li>
          </ol>
          <h3>Русская философия и отечественная психология</h3>
          <ol class="source-list">
            <li>Соловьёв В. С. «Оправдание добра»; «Чтения о Богочеловечестве».</li>
            <li>Бердяев Н. А. «О назначении человека»; «Смысл творчества».</li>
            <li>Франк С. Л. «Душа человека»; «Непостижимое».</li>
            <li>Флоренский П. А. «Столп и утверждение истины».</li>
            <li>Бахтин М. М. «К философии поступка».</li>
            <li>Выготский Л. С. «Мышление и речь»; «История развития высших психических функций».</li>
            <li>Рубинштейн С. Л. «Основы общей психологии»; «Человек и мир».</li>
            <li>Леонтьев А. Н. «Деятельность. Сознание. Личность»; «Проблемы развития психики».</li>
            <li>Ананьев Б. Г. «Человек как предмет познания».</li>
          </ol>
          <h3>Современные научные и междисциплинарные исследования</h3>
          <ol class="source-list">
            <li>Бронфенбреннер У. «Экология человеческого развития».</li>
            <li>Томаселло М. «A Natural History of Human Thinking»; «Becoming Human».</li>
            <li>Henrich J. «The Secret of Our Success».</li>
            <li>Boyd R., Richerson P. «Not by Genes Alone».</li>
            <li>Дамасио А. «Self Comes to Mind».</li>
            <li>Сапольски Р. «Behave».</li>
          </ol>
          <h3>Современные академические обзоры</h3>
          <ol class="source-list">
            <li><a href="https://plato.stanford.edu/entries/human-nature/" target="_blank" rel="noopener noreferrer">Stanford Encyclopedia of Philosophy. Human Nature.</a></li>
            <li><a href="https://plato.stanford.edu/entries/identity-personal/" target="_blank" rel="noopener noreferrer">Stanford Encyclopedia of Philosophy. Personal Identity.</a></li>
            <li><a href="https://plato.stanford.edu/entries/mind-indian-buddhism/" target="_blank" rel="noopener noreferrer">Stanford Encyclopedia of Philosophy. Mind in Indian Buddhist Philosophy.</a></li>
            <li><a href="https://plato.stanford.edu/entries/ethics-chinese/" target="_blank" rel="noopener noreferrer">Stanford Encyclopedia of Philosophy. Chinese Ethics.</a></li>
            <li><a href="https://plato.stanford.edu/entries/mencius/" target="_blank" rel="noopener noreferrer">Stanford Encyclopedia of Philosophy. Mencius.</a></li>
            <li><a href="https://plato.stanford.edu/entries/xunzi/" target="_blank" rel="noopener noreferrer">Stanford Encyclopedia of Philosophy. Xunzi.</a></li>
            <li><a href="https://plato.stanford.edu/entries/akan-person/" target="_blank" rel="noopener noreferrer">Stanford Encyclopedia of Philosophy. Akan Philosophy of the Person.</a></li>
            <li><a href="https://plato.stanford.edu/entries/ibn-sina/" target="_blank" rel="noopener noreferrer">Stanford Encyclopedia of Philosophy. Ibn Sina.</a></li>
            <li><a href="https://academic.oup.com/reference/62336/reference-article-abstract/554150354" target="_blank" rel="noopener noreferrer">Oxford Research Encyclopedia of Psychology. Vygotsky and His Cultural-Historical Approach to Development.</a></li>
            <li><a href="https://www.cambridge.org/core/books/cambridge-handbook-of-culturalhistorical-psychology/introducing-vygotskys-culturalhistorical-psychology/D642043115FA145B9B2090E140706423" target="_blank" rel="noopener noreferrer">Cambridge Handbook of Cultural-Historical Psychology. Introducing Vygotsky’s Cultural-Historical Psychology.</a></li>
            <li><a href="https://journals.sagepub.com/doi/10.1177/0959354319828208" target="_blank" rel="noopener noreferrer">Chaiklin S. The meaning and origin of the activity concept in Soviet psychology—with primary focus on A. N. Leontiev’s approach.</a></li>
            <li><a href="https://academic.oup.com/book/46717/chapter-abstract/411423194" target="_blank" rel="noopener noreferrer">Adamson P. Ibn Sīnā (Avicenna): A Very Short Introduction, chapter “The human person”.</a></li>
          </ol>
          <p class="source-note">Библиография расширяемая. Перед публикацией редакция проверит использованные издания, переводчиков, выходные данные и конкретные страницы. Перечень произведений не означает, что все они поддерживают рабочее определение статьи: часть источников предлагает конкурирующие и несовместимые концепции, которые необходимо представлять раздельно.</p>
        </section>
      ${renderArticlePagination('01-01')}
      </article>
      <aside class="reading-aside article-aside">
        <div class="aside-card sticky-card">
          <span class="aside-title">СОДЕРЖАНИЕ</span>
          <a class="aside-link" href="#human-being">Человек как живое существо</a>
          <a class="aside-link" href="#person-words">Индивид, личность и индивидуальность</a>
          <a class="aside-link" href="#personality-views">Подходы к пониманию личности</a>
          <a class="aside-link" href="#personhood">Личность и личная идентичность</a>
          <a class="aside-link" href="#traditions">Философские традиции</a>
          <a class="aside-link" href="#culture">Человек и культура</a>
          <a class="aside-link" href="#activity">Человек и деятельность</a>
          <a class="aside-link" href="#relationships">Человек и отношения</a>
          <a class="aside-link" href="#self-awareness">Самосознание</a>
          <a class="aside-link" href="#limits">Границы определения</a>
          <a class="aside-link" href="#definitions">Рабочие определения</a>
          <a class="aside-link" href="#dignity">Человеческое достоинство</a>
          <a class="aside-link" href="#conclusion">Заключение</a>
          <div class="aside-divider"></div>
          <span class="aside-title">СВЯЗАННЫЕ ПОНЯТИЯ</span>
          <div class="tag-row"><span class="tag">Человек</span><span class="tag">Личность</span><span class="tag">Культура</span><span class="tag">Субъект</span></div>
        </div>
      </aside>
    </div>
  `;
}

function renderAuthorsPage(state) {
  const compact = state.authorViewMode === 'compact';
  const birthYear = (author) => {
    if (author.id === 'laozi') return -600;
    if (author.id === 'nagarjuna') return 150;
    const bce = author.years.match(/(\d+)\s*до н\. э\./);
    if (bce) return -Number(bce[1]);
    const match = author.years.match(/(\d{2,4})/);
    return match ? Number(match[1]) : 9999;
  };
  const chronologicalPeriods = [
    { id: 'ancient', title: 'Античность', test: (year) => year < 500 },
    { id: 'medieval', title: 'Средние века', test: (year) => year >= 500 && year < 1500 },
    { id: 'early-modern', title: 'Раннее Новое время', test: (year) => year >= 1500 && year < 1800 },
    { id: 'modern', title: 'XIX век', test: (year) => year >= 1800 && year < 1900 },
    { id: 'contemporary', title: 'XX–XXI века', test: (year) => year >= 1900 },
  ];
  const authorPeriods = chronologicalPeriods.map((period) => ({
    ...period,
    authors: authors
      .filter((author) => period.test(birthYear(author)))
      .sort((a, b) => Number(!a.portrait?.src) - Number(!b.portrait?.src) || birthYear(a) - birthYear(b)),
  })).filter((period) => period.authors.length);
  return `
    ${pageHeader('БИБЛИОТЕКА АВТОРОВ', 'Авторы и мыслители', 'Полный справочник мыслителей, философов, психологов и исследователей, представленных в HLA.')}
    <div class="library-toolbar author-library-toolbar">
      <span class="library-count"><span class="status-dot"></span> ${authors.length} авторов в справочнике</span>
      <div class="author-view-switch" role="group" aria-label="Режим отображения каталога авторов">
        <button class="author-view-button${compact ? '' : ' is-active'}" data-author-view="large" type="button" aria-pressed="${compact ? 'false' : 'true'}" title="Крупные карточки"><span aria-hidden="true">▦</span><span>Крупно</span></button>
        <button class="author-view-button${compact ? ' is-active' : ''}" data-author-view="compact" type="button" aria-pressed="${compact ? 'true' : 'false'}" title="Компактные миниатюры"><span aria-hidden="true">▤</span><span>Миниатюры</span></button>
      </div>
    </div>
    ${authorPeriods.map((period) => `
      <section class="author-period" aria-labelledby="author-period-${period.id}">
        <div class="author-period-heading">
          <h2 id="author-period-${period.id}">${escapeHtml(period.title)}</h2>
          <span>${period.authors.length} авторов</span>
        </div>
        <div class="author-grid${compact ? ' author-grid-compact' : ' author-grid-large'}">
          ${period.authors.map((author, index) => `
            <button class="author-card author-tone-${(index % 4) + 1}" data-author="${author.id}" aria-haspopup="dialog" aria-controls="authorPopover" type="button">
              ${author.portrait?.src ? `<span class="author-portrait has-portrait"><img src="${escapeHtml(author.portrait.src)}" alt="${escapeHtml(author.name)} — ${escapeHtml(author.portrait.label || "портрет")}" loading="lazy" decoding="async" referrerpolicy="no-referrer"></span>` : `<span class="author-portrait author-portrait-placeholder" aria-hidden="true"><span class="author-placeholder-figure"></span></span>`}
              <span class="author-card-copy">
                <strong>${escapeHtml(author.name)}</strong>
                <span class="author-years">${escapeHtml(author.years)} · ${escapeHtml(author.field)}</span>
                ${author.portrait?.label ? `<span class="author-image-historical">${escapeHtml(author.portrait.label)}</span>` : ""}
                ${author.portrait?.attribution ? `<span class="author-image-attribution">${escapeHtml(author.portrait.attribution)} · ${escapeHtml(author.portrait.license)}</span>` : ""}
                <span class="author-description">${escapeHtml(author.description)}</span>
                <span class="author-card-link">Открыть карточку <span aria-hidden="true">↗</span></span>
              </span>
            </button>
          `).join('')}
        </div>
      </section>
    `).join('')}
  `;
}

function renderAuthorPage(state) {
  const author = authors.find((item) => item.id === state.selectedAuthor) ?? authors[0];
  return `
    ${pageHeader('СПРАВОЧНИК АВТОРОВ', author.name, `${author.years} · ${author.field} · ${author.tradition}`)}
    <button class="back-link" data-page="authors" type="button">← К справочнику авторов</button>
    <div class="author-profile">
      <div class="author-profile-mark${author.portrait?.src ? ' has-portrait' : ' author-portrait-placeholder'}">${author.portrait?.src ? '<img src="' + escapeHtml(author.portrait.src) + '" alt="' + escapeHtml(author.name) + ' — ' + escapeHtml(author.portrait.label || 'портрет') + '" referrerpolicy="no-referrer">' : '<span class="author-placeholder-figure" aria-hidden="true"></span>'}</div>
      <div class="author-profile-main">
        <span class="page-kicker">ИНТЕЛЛЕКТУАЛЬНАЯ БИОГРАФИЯ</span>
        <p class="author-profile-bio">${escapeHtml(author.biography)}</p>
        ${author.portrait?.attribution ? `<p class="author-image-credit">Изображение: ${escapeHtml(author.portrait.attribution)} · <a href="${escapeHtml(author.portrait.source)}" target="_blank" rel="noopener noreferrer">Источник</a> · <a href="${escapeHtml(author.portrait.licenseUrl)}" target="_blank" rel="noopener noreferrer">${escapeHtml(author.portrait.license)}</a></p>` : ""}
        <h2>Основные идеи</h2>
        <ul>${author.ideas.map((idea) => `<li>${escapeHtml(idea)}</li>`).join('')}</ul>
        <h2>Основные произведения</h2>
        <ul>${author.works.map((work) => `<li>${escapeHtml(work)}</li>`).join('')}</ul>
        <div class="article-callout"><span class="callout-label">СВЯЗЬ С КНИГАМИ ПРОЕКТА</span><p>${escapeHtml(author.relatedBooks)}. В рабочей платформе здесь будут отображаться статьи и главы, в которых рассматриваются идеи автора.</p></div>
      </div>
    </div>
  `;
}

function renderKnowledgePage() {
  return `
    ${pageHeader('КАРТА ЗНАНИЙ', 'Как связаны идеи', 'Понятия не существуют изолированно. Карта помогает увидеть связи между человеком, личностью, культурой, свободой и обществом.')}
    <div class="knowledge-intro"><span class="knowledge-intro-mark">А</span><p>Ниже — пример центральных понятий первой книги. На платформе каждое понятие будет иметь собственную страницу, определения, источники и связанные материалы.</p></div>
    <div class="map-grid">${knowledgeConcepts.map(([title, description], index) => `
      <button class="map-node" data-toast="Карточка понятия «${escapeHtml(title)}» будет добавлена в следующей версии." type="button">
        <span class="map-node-index">${String(index + 1).padStart(2, '0')}</span>
        <strong>${escapeHtml(title)}</strong>
        <p>${escapeHtml(description)}</p>
        <span class="section-link">Связанные материалы <span aria-hidden="true">↗</span></span>
      </button>
    `).join('')}</div>
  `;
}

function renderEducationPage() {
  return `
    ${pageHeader('ОБРАЗОВАНИЕ', 'Маршруты изучения', 'Последовательные программы помогают изучать отдельные темы или пройти путь от основ понимания человека к устройству общества.')}
    <div class="route-list">
      ${learningRoutes.map(([title, description], index) => `
        <button class="route-item" data-toast="Маршрут «${escapeHtml(title)}» будет наполнен после подготовки материалов." type="button">
          <span class="route-num">${String(index + 1).padStart(2, '0')}</span>
          <span class="route-copy"><strong>${escapeHtml(title)}</strong><p>${escapeHtml(description)}</p></span>
          <span class="route-arrow" aria-hidden="true">↗</span>
        </button>
      `).join('')}
    </div>
  `;
}

function renderResearchPage() {
  const researchAreas = [
    ['Первоисточники', 'Оригинальные философские, научные и исторические тексты.'],
    ['Научные исследования', 'Академические статьи, монографии и систематические обзоры.'],
    ['Утверждения', 'Отдельные положения, которые можно проверять и обсуждать.'],
    ['Доказательства и аргументы', 'Основания для эмпирических, философских и нормативных выводов.'],
    ['Методология', 'Как проект различает типы знания и способы обоснования.'],
    ['Дискуссии', 'Разные позиции, аргументы и нерешённые вопросы.'],
  ];

  return `
    ${pageHeader('ИССЛЕДОВАНИЯ', 'Источники и основания', 'Проект стремится показывать не только выводы, но и то, на чём они основаны: исследования, первоисточники, аргументы и ограничения.')}
    <div class="map-grid">${researchAreas.map(([title, description], index) => `
      <div class="map-node">
        <span class="map-node-index">${String(index + 1).padStart(2, '0')}</span>
        <strong>${escapeHtml(title)}</strong>
        <p>${escapeHtml(description)}</p>
      </div>
    `).join('')}</div>
  `;
}

function renderAboutPage() {
  return `
    ${pageHeader('О ПРОЕКТЕ', 'Архитектура человеческой жизни', 'Открытая система знаний о человеке, его жизни, отношениях, обществе и будущем человечества.')}
    <div class="reading-main about-main">
      <div class="article-body">
        <p>«Архитектура человеческой жизни» создаётся как долгосрочная интеллектуальная инфраструктура. Её задача — собирать, систематизировать и связывать знания, которые помогают человеку и обществу лучше понимать человеческую жизнь.</p>
        <h2>Наши принципы</h2>
        <p>Открытость, системность, доказательность, уважение к читателю, прозрачность редакционных решений и готовность пересматривать опубликованные положения.</p>
        <h2>Как устроено учение</h2>
        <p>Система включает двенадцать книг. Каждая рассматривает отдельный уровень человеческой жизни — от природы человека до глобального будущего.</p>
        <h2>Участие сообщества</h2>
        <p>Чтение материалов открыто. Авторы, специалисты и читатели смогут предлагать изменения и участвовать в обсуждении. Публикация будет проходить редакционную проверку.</p>
      </div>
    </div>
  `;
}

const pageRenderers = {
  home: renderHomePage,
  library: renderLibraryPage,
  book: renderBookPage,
  chapter: renderChapterPage,
  article: renderArticlePage,
  authors: renderAuthorsPage,
  author: renderAuthorPage,
  knowledge: renderKnowledgePage,
  education: renderEducationPage,
  research: renderResearchPage,
  about: renderAboutPage,
};

export function renderPage(state) {
  const renderer = pageRenderers[state.currentPage] ?? pageRenderers.home;
  return renderer(state);
}

export function getBookTitle(bookId) {
  return bookById(bookId).title;
}

export function getPageTitle(pageId) {
  return ({
    home: 'Главная',
    library: 'Библиотека',
    book: getBookTitle('01'),
    chapter: 'Человек как предмет познания',
    article: 'Понятие человека',
    authors: 'Авторы',
    author: 'Профиль автора',
    knowledge: 'Карта знаний',
    education: 'Образование',
    research: 'Исследования',
    about: 'О проекте',
  })[pageId] ?? 'Архитектура человеческой жизни';
}
