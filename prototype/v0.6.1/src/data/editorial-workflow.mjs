export const ARTICLE_STATES = Object.freeze({
  DRAFT: 'draft',
  IN_REVIEW: 'in_review',
  CHANGES_REQUESTED: 'changes_requested',
  PUBLISHED: 'published',
});

export const ARTICLE_STATE_LABELS = Object.freeze({
  draft: 'Черновик',
  in_review: 'На проверке',
  changes_requested: 'Нужны правки',
  published: 'Опубликовано',
});

export function slugify(value) {
  return String(value ?? '')
    .trim()
    .toLocaleLowerCase('ru')
    .replace(/ё/g, 'е')
    .replace(/[^a-zа-я0-9]+/gi, '-')
    .replace(/^-+|-+$/g, '')
    .slice(0, 72);
}

export function uniqueSlug(value, articles = [], exceptId = null) {
  const base = slugify(value);
  if (!base) return '';
  const used = new Set(articles.filter((article) => article.id !== exceptId).map((article) => article.slug));
  let candidate = base;
  let suffix = 2;
  while (used.has(candidate)) {
    candidate = `${base}-${suffix}`;
    suffix += 1;
  }
  return candidate;
}

export function createArticle({ id, title, summary = '', body, now = new Date().toISOString() }) {
  const cleanTitle = String(title ?? '').trim();
  const cleanBody = String(body ?? '').trim();
  if (!cleanTitle) throw new Error('Укажите название материала.');
  if (!cleanBody) throw new Error('Добавьте текст материала.');

  const slug = slugify(cleanTitle);
  if (!slug) throw new Error('Не удалось сформировать адрес материала.');

  return {
    id: id ?? `article-${slug}-${Date.parse(now) || Date.now()}`,
    slug,
    title: cleanTitle,
    summary: String(summary ?? '').trim(),
    body: cleanBody,
    status: ARTICLE_STATES.DRAFT,
    createdAt: now,
    updatedAt: now,
    publishedAt: null,
  };
}

export function updateArticle(article, changes, now = new Date().toISOString()) {
  if (![ARTICLE_STATES.DRAFT, ARTICLE_STATES.CHANGES_REQUESTED].includes(article.status)) {
    throw new Error('Материал можно редактировать только в статусе черновика или после возврата на правки.');
  }
  const title = String(changes.title ?? article.title).trim();
  const body = String(changes.body ?? article.body).trim();
  if (!title) throw new Error('Укажите название материала.');
  if (!body) throw new Error('Добавьте текст материала.');
  const slug = slugify(title);
  if (!slug) throw new Error('Не удалось сформировать адрес материала.');

  return {
    ...article,
    title,
    slug,
    summary: String(changes.summary ?? article.summary).trim(),
    body,
    status: ARTICLE_STATES.DRAFT,
    updatedAt: now,
  };
}

export function transitionArticle(article, nextState, now = new Date().toISOString()) {
  const allowed = {
    draft: [ARTICLE_STATES.IN_REVIEW],
    changes_requested: [ARTICLE_STATES.IN_REVIEW],
    in_review: [ARTICLE_STATES.CHANGES_REQUESTED, ARTICLE_STATES.PUBLISHED],
    published: [],
  };
  if (!allowed[article.status]?.includes(nextState)) {
    throw new Error(`Недопустимый переход: ${article.status} → ${nextState}.`);
  }
  if (nextState === ARTICLE_STATES.IN_REVIEW && (!article.title.trim() || !article.body.trim())) {
    throw new Error('Для проверки нужны название и текст материала.');
  }

  return {
    ...article,
    status: nextState,
    updatedAt: now,
    publishedAt: nextState === ARTICLE_STATES.PUBLISHED ? now : article.publishedAt,
  };
}
