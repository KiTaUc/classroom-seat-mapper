# Classroom Seat Mapper

Создаёт локальную схему рассадки: назначает места по внутренним кодам и генерирует HTML-сетку для печати.

```bash
python src/classroom_seat_mapper.py --store data/seats.json assign --seat B3 --student-code P-14
python src/classroom_seat_mapper.py --store data/seats.json render output/classroom.html --rows 5 --cols 4
```
