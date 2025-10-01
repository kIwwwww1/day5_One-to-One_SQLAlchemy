

## 🚀 SQLAlchemy One-to-One Example (Employee ↔ Passport)

Этот проект демонстрирует, как настроить связь **один-к-одному (One-to-One)** в SQLAlchemy при работе с PostgreSQL.
Пример построен на модели сотрудников и их паспортов.

---

## 📌 Структура базы данных

### Таблица **Employee**

* `id` — уникальный идентификатор (PK)
* `name` — имя сотрудника
* `position` — должность
* `passport` — связь с таблицей `Passport`

### Таблица **Passport**

* `id` — уникальный идентификатор (PK)
* `number` — номер паспорта (**уникальный**)
* `employee_id` — внешний ключ (FK) на `employees.id`, также уникальный (**обеспечивает One-to-One**)
* `employee` — связь с таблицей `Employee`

---

## 📊 ER-диаграмма

```
Employee (1) ───── (1) Passport
    id PK              id PK
    name               number UNIQUE
    position           employee_id FK UNIQUE → employees.id
```

---

## ⚙️ Установка и запуск

1. Установите зависимости:

   ```bash
   pip install sqlalchemy psycopg2
   ```

2. Настройте подключение к PostgreSQL в коде:

   ```python
   engine = create_engine('postgresql://postgres:12345@localhost:5432/postgres')
   ```

   Где:

   * `postgres` — имя пользователя
   * `12345` — пароль
   * `localhost:5432` — адрес и порт PostgreSQL
   * `postgres` — имя базы данных

3. Создайте таблицы:

   ```bash
   python your_script.py
   ```

---

## 🛠 Основные функции

### 1. `create_employees()`

Создаёт список сотрудников и добавляет их в базу.
У некоторых сотрудников сразу есть паспорт, у некоторых — нет.

```python
create_employees()
# Пример вывода:
# Сотрудники добавлены
```

---

### 2. `get_name_for_passport()`

Получает паспорт сотрудника по его `id`.

```python
Введите id сотрудника: 1
Паспорт сотрудника Danil: 61253
```

---

### 3. `get_eml_on_passp()`

Получает сотрудника по номеру паспорта.

```python
Введите Паспорт сотрудника: 820521
Паспорт: 820521 == Сотрудник Vica
```

---

## 📌 Особенности реализации

* Связь **One-to-One** обеспечивается параметрами:

  ```python
  passport = relationship("Passport", back_populates="employee", uselist=False)
  employee_id = Column(Integer, ForeignKey("employees.id"), unique=True)
  ```
* `uselist=False` гарантирует, что к одному сотруднику будет привязан только один объект паспорта.
* `unique=True` в `employee_id` не позволит записать два паспорта на одного сотрудника.

---

## ✅ Пример использования

```python
if __name__ == "__main__":
    create_employees()
    get_name_for_passport()
    get_eml_on_passp()
```
