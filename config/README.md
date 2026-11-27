# Django Tasks Assignment

This project demonstrates Django Signals, database transactions, and Python iterators.

## 1. Django Signals

A post_save signal is connected to the Student model.

The signal demonstrates:

- *Synchronous execution:* Using time.sleep(3) to show that save() waits for the signal to finish.
- *Same thread:* Using threading.current_thread().name to show that the signal runs in the same thread as the caller.
- *Transaction behavior:* Using connection.in_atomic_block to check whether the signal executes inside a transaction.

### Rollback Test

When an exception occurs inside transaction.atomic(), database changes are rolled back, even though the post_save signal has already executed.

## 2. Rectangle Iterator

The Rectangle class implements _iter_() using yield.

Example:

python
rectangle = Rectangle(5, 3)

for item in rectangle:
    print(item)


Output:

python
{'length': 5}
{'width': 3}


## 3. Technologies

- Python
- Django
- SQLite

## 4. How to Run

Install Django:

bash
pip install django


Run migrations:

bash
python manage.py migrate


Start the project:

bash
python manage.py runserver