import test from 'node:test';
import assert from 'node:assert/strict';
import {
  ARTICLE_STATES,
  createArticle,
  slugify,
  transitionArticle,
  uniqueSlug,
  updateArticle,
} from '../src/data/editorial-workflow.mjs';

const now = '2026-12-19T12:00:00.000Z';

test('slugify creates a stable Russian-language slug', () => {
  assert.equal(slugify('Человек и человеческая жизнь'), 'человек-и-человеческая-жизнь');
});

test('a material starts as a draft and requires title and body', () => {
  const article = createArticle({ id: 'a1', title: 'Первая статья', body: 'Текст', now });
  assert.equal(article.status, ARTICLE_STATES.DRAFT);
  assert.throws(() => createArticle({ title: 'Без текста', body: ' ' }), /текст/i);
});

test('draft can be submitted for review', () => {
  const draft = createArticle({ id: 'a1', title: 'Первая статья', body: 'Текст', now });
  const review = transitionArticle(draft, ARTICLE_STATES.IN_REVIEW, now);
  assert.equal(review.status, ARTICLE_STATES.IN_REVIEW);
});

test('review can be returned for changes and then resubmitted', () => {
  const draft = createArticle({ id: 'a1', title: 'Первая статья', body: 'Текст', now });
  const review = transitionArticle(draft, ARTICLE_STATES.IN_REVIEW, now);
  const returned = transitionArticle(review, ARTICLE_STATES.CHANGES_REQUESTED, now);
  const revised = updateArticle(returned, { body: 'Исправленный текст' }, now);
  assert.equal(revised.status, ARTICLE_STATES.DRAFT);
  assert.equal(revised.body, 'Исправленный текст');
  assert.equal(transitionArticle(revised, ARTICLE_STATES.IN_REVIEW, now).status, ARTICLE_STATES.IN_REVIEW);
});

test('approved material is published and receives publication date', () => {
  const draft = createArticle({ id: 'a1', title: 'Первая статья', body: 'Текст', now });
  const review = transitionArticle(draft, ARTICLE_STATES.IN_REVIEW, now);
  const published = transitionArticle(review, ARTICLE_STATES.PUBLISHED, now);
  assert.equal(published.status, ARTICLE_STATES.PUBLISHED);
  assert.equal(published.publishedAt, now);
});

test('invalid workflow transitions are rejected', () => {
  const draft = createArticle({ id: 'a1', title: 'Первая статья', body: 'Текст', now });
  assert.throws(() => transitionArticle(draft, ARTICLE_STATES.PUBLISHED, now), /Недопустимый переход/);
  const published = transitionArticle(
    transitionArticle(draft, ARTICLE_STATES.IN_REVIEW, now),
    ARTICLE_STATES.PUBLISHED,
    now,
  );
  assert.throws(() => updateArticle(published, { title: 'Нельзя менять' }, now), /только в статусе/);
});

test('duplicate article titles receive unique public slugs', () => {
  const existing = [{ id: 'a1', slug: 'одна-статья' }];
  assert.equal(uniqueSlug('Одна статья', existing), 'одна-статья-2');
  assert.equal(uniqueSlug('Одна статья', existing, 'a1'), 'одна-статья');
});
