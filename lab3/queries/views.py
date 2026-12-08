from django.db import connection, transaction
from django.http import HttpResponse


def sql_management_view(request):
    logs = []

    # 1. Birbaşa SQL sorğuları: cədvəl yaratma, əlavə etmə və oxuma
    with connection.cursor() as cursor:
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS student_balance (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                balance INTEGER NOT NULL
            )
            """
        )
        cursor.execute("DELETE FROM student_balance")
        cursor.execute(
            "INSERT INTO student_balance (full_name, balance) VALUES (%s, %s)",
            ["Fidan Qafarova", 200],
        )
        cursor.execute("SELECT id, full_name, balance FROM student_balance")
        initial_rows = cursor.fetchall()
        logs.append(f"1) İlkin baza qeydləri: {initial_rows}")

    # 2. Atomic tranzaksiya və xəta zamanı rollback
    try:
        with transaction.atomic():
            with connection.cursor() as cursor:
                cursor.execute(
                    "UPDATE student_balance SET balance = balance - %s WHERE full_name = %s",
                    [70, "Fidan Qafarova"],
                )
                # Əməliyyatın ortasında xəta yaradırıq ki, geri qaytarılsın
                raise RuntimeError("Ödəniş təsdiqlənmədi — əməliyyat geri qaytarılır!")
    except RuntimeError as err:
        logs.append(f"2) Xəta baş verdi və rollback işlədi: {err}")

    with connection.cursor() as cursor:
        cursor.execute("SELECT id, full_name, balance FROM student_balance")
        after_rollback_rows = cursor.fetchall()
        logs.append(f"3) Rollback-dən sonra baza (balans dəyişməməlidir): {after_rollback_rows}")

    # 3. Verilənlər bazası əlaqəsinin bağlanması və statusunun yoxlanması
    connection.close()
    is_closed = connection.connection is None
    logs.append(f"4) Əlaqə bağlandı (connection.connection is None): {is_closed}")

    return HttpResponse("<br>".join(logs))