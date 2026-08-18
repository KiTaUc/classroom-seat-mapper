# Classroom Seat Mapper

**Classroom Seat Mapper** — автономный локальный инструмент для сферы «Школы». Хранит схему рассадки по кодам учеников и свободным местам без публикации данных класса.

## Возможности

Программа хранит записи в обычном JSON-файле, проверяет обязательные поля и допустимые статусы, а затем выводит сводку по статусам. Запуск не требует учётной записи, внешнего API или фоновой передачи данных.

## Быстрый старт

```bash
python src/classroom_seat_mapper.py --store data/records.json add --student-code "P-14" --seat "B3" --zone "ряд 2" --status "assigned"
python src/classroom_seat_mapper.py --store data/records.json report
```

## Проверка

```bash
python -m unittest discover -s tests -v
python -m compileall src
```

## Ограничения

Это рабочий журнал для организационных задач, а не замена профильному программному обеспечению, юридической документации, медицинской системе или системе расчётов.
