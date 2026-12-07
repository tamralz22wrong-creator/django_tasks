# Django Tasks — signals, transactions and iterators

A small Django project that shows three Django/Python behaviours you can watch happen on the command line. It was written for the AccuKnox Django trainee assignment.

## What the demo shows

1. **Signals run synchronously, in the caller's thread.** A `post_save` signal on `Student` sleeps for 3 seconds and prints the thread name and `connection.in_atomic_block`. The demo shows `save()` waiting for the signal, the signal running on `MainThread`, and the same signal reporting `in_atomic_block: False` on a plain `save()` and `True` when the save happens inside `transaction.atomic()`.
2. **Rollbacks undo the write, not the signal.** If an exception is raised after the `save()` inside `transaction.atomic()`, the new row is gone but the signal has already run and printed.
3. **A Python iterator.** `Rectangle` implements `__iter__` with `yield` and yields its dimensions one at a time.

## Run it

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install "django>=5.2"

python manage.py migrate
python manage.py run_demo       # runs the signals, rollback and iterator demos
python manage.py test           # sanity check
```

## Layout

```
manage.py
config/        project settings, urls, wsgi/asgi
core/          models, signals, rectangle iterator, run_demo command
```

`Student` lives in `core/models.py`, the signal in `core/signals.py`, and the whole walk-through in `core/management/commands/run_demo.py`.
