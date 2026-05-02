# TODO - Vocabulary Django

## Done

- [x] Create Django project `config`
- [x] Create Django app `vocabulary`
- [x] Add `vocabulary` to `INSTALLED_APPS`
- [x] Configure templates directory
- [x] Configure `DATABASE_URL`
- [x] Configure `TEST_DATABASE_URL`
- [x] Create `Word` model
- [x] Link `Word` to Django user with `ForeignKey`
- [x] Create initial migration
- [x] Run migrations on PostgreSQL
- [x] Register `Word` in Django admin
- [x] Create word list page
- [x] Show only words owned by the logged-in user
- [x] Create `WordForm`
- [x] Create add-word page at `/words/new/`
- [x] Save new words with `word.user = request.user`
- [x] Add "Add word" link on the list page
- [x] Add tests for list and create views
- [x] Add app login page
- [x] Add app logout
- [x] Add signup
- [x] Add search
- [x] Confirm earlier list/create tests pass

## Next

### 1. Edit Word

- [x] Add `word_update` view
- [x] Use `get_object_or_404(Word, pk=pk, user=request.user)`
- [x] Add URL `/words/<int:pk>/edit/`
- [x] Reuse `word_form.html`
- [x] Add Edit link in `word_list.html`
- [x] Add test: owner can edit own word
- [x] Add test: user cannot edit another user's word

### 2. Delete Word

- [x] Add `word_delete` view
- [x] Add URL `/words/<int:pk>/delete/`
- [x] Create `word_confirm_delete.html`
- [x] Add Delete link in `word_list.html`
- [x] Delete with POST only
- [x] Add test: owner can delete own word
- [x] Add test: user cannot delete another user's word

### 3. Base Template

- [x] Create `templates/base.html`
- [x] Make `word_list.html` extend `base.html`
- [x] Make `word_form.html` extend `base.html`
- [x] Add basic navigation

## Later

- [x] Run the full current test suite
- [x] Improve Django admin with `ModelAdmin`
- [x] Set `TIME_ZONE = "Asia/Bangkok"`
- [x] Read `ALLOWED_HOSTS` from `.env`
- [x] Add `.env.example`
- [x] Make sure `.env` is ignored by Git
- [x] Avoid storing real passwords/secrets in README or committed files
