---
fixture_id: F-03
article_id: TEST-ARTICLE-EXTERNAL-001
revision_id: TEST-REV-EXTERNAL-002
title: "Обучение и самостоятельность"
language: ru
origin: external_author
author_ref: TEST-AUTHOR-001
editorial_status: accepted_after_revision
canonical_editorial_corpus: true
revision_note: "Synthetic editorial revision for ADR-005 tests"
format: markdown
---
# Обучение и самостоятельность

Синтетический текст внешнего автора после редакционной обработки. Фикстура проверяет сохранение атрибуции, редакционной истории и идентичности новой версии.

> Обучение расширяет возможности самостоятельного действия.

## Проверяемые элементы

1. Упорядоченные разделы.

   Дополнительный абзац внутри первого пункта проверяет сохранение вложенной структуры списка.
2. Цитата и её атрибуция.
3. Стабильная ссылка: [@author:test-author-001|Тестовый автор].
4. Условная ссылка: [источник](https://example.invalid/test-source).

Редакционная версия не должна стирать исходное авторство или provenance.
