from django.http import HttpResponse
from django.db import connection, transaction


def ensure_table_and_seed():
    """Birbaşa SQL ilə cədvəl yaradır və boşdursa ilkin tələbələri əlavə edir."""
    with connection.cursor() as cursor:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS student_accounts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                group_name TEXT NOT NULL,
                balance REAL NOT NULL
            )
        """)
        cursor.execute("SELECT COUNT(*) FROM student_accounts")
        count = cursor.fetchone()[0]
        if count == 0:
            cursor.execute(
                "INSERT INTO student_accounts (full_name, group_name, balance) VALUES (%s, %s, %s)",
                ["Əli Məmmədov", "IT-21", 500.0]
            )
            cursor.execute(
                "INSERT INTO student_accounts (full_name, group_name, balance) VALUES (%s, %s, %s)",
                ["Aysel Həsənova", "IT-22", 150.0]
            )


def close_db_and_get_status():
    """Verilənlər bazası əlaqəsini bağlayır və əvvəlki/sonrakı statusu qaytarır."""
    status_before = "Açıq (Connected)" if connection.connection is not None else "Bağlı (Closed)"
    connection.close()
    status_after = "Açıq (Connected)" if connection.connection is not None else "Bağlı (Closed)"
    return status_before, status_after


def student_list(request):
    ensure_table_and_seed()

    with connection.cursor() as cursor:
        cursor.execute("SELECT id, full_name, group_name, balance FROM student_accounts ORDER BY id")
        students = cursor.fetchall()

    status_before, status_after = close_db_and_get_status()

    rows_html = "".join(
        f"<tr><td>{s[0]}</td><td>{s[1]}</td><td>{s[2]}</td><td>{s[3]:.2f} AZN</td></tr>"
        for s in students
    )

    html = f"""
    <h1>Laboratoriya №3: SQL Sorğuları və Tranzaksiya Nəzarəti</h1>
    <table border="1" cellpadding="8" cellspacing="0">
        <tr><th>ID</th><th>Tələbə</th><th>Qrup</th><th>Balans</th></tr>
        {rows_html}
    </table>

    <h3>Tranzaksiya Testləri (transaction.atomic):</h3>
    <ul>
        <li><a href="/tx-success/">1. Uğurlu Tranzaksiya (Əli Məmmədov: -100 AZN ödəniş və qrup IT-21A)</a></li>
        <li><a href="/tx-rollback/">2. Xətalı Tranzaksiya / Rollback (Aysel Həsənova: -200 AZN ödəniş və qrup IT-22A)</a></li>
        <li><a href="/reset/">3. Məlumatları ilkin vəziyyətə qaytar (Reset)</a></li>
    </ul>

    <h3>Verilənlər Bazası Əlaqə Statusu (connection.close):</h3>
    <p>Sorğu bitdikdə (close-dan əvvəl): <b>{status_before}</b></p>
    <p>connection.close() icra edildikdən sonra: <b>{status_after}</b></p>
    """
    return HttpResponse(html)


def transaction_success_demo(request):
    """Balans kifayət etdiyi üçün hər iki SQL əməliyyatı təsdiqlənir (Commit)."""
    ensure_table_and_seed()
    message = ""

    try:
        with transaction.atomic():
            with connection.cursor() as cursor:
                # 1-ci addım: Balansdan 100 AZN çıxılır
                cursor.execute(
                    "UPDATE student_accounts SET balance = balance - 100 WHERE full_name = %s",
                    ["Əli Məmmədov"]
                )
                # 2-ci addım: Qrup yenilənir
                cursor.execute(
                    "UPDATE student_accounts SET group_name = %s WHERE full_name = %s",
                    ["IT-21A", "Əli Məmmədov"]
                )
                # Balans yoxlanışı
                cursor.execute("SELECT balance FROM student_accounts WHERE full_name = %s", ["Əli Məmmədov"])
                new_balance = cursor.fetchone()[0]
                if new_balance < 0:
                    raise ValueError("Balans mənfi ola bilməz!")
        message = "UĞURLU (COMMIT): Ödəniş çıxıldı və qrup dəyişikliyi bazaya yazıldı."
    except ValueError as err:
        message = f"XƏTA (ROLLBACK): {err}"

    status_before, status_after = close_db_and_get_status()

    html = f"""
    <h2>Tranzaksiya Nəticəsi</h2>
    <p style="color: green;"><b>{message}</b></p>
    <p>DB Statusu: {status_before} &rarr; <b>{status_after}</b></p>
    <a href="/">Cədvələ qayıt</a>
    """
    return HttpResponse(html)


def transaction_rollback_demo(request):
    """2-ci mərhələdə xəta baş verdiyi üçün 1-ci əməliyyat da geri qaytarılır (Rollback)."""
    ensure_table_and_seed()
    message = ""

    try:
        with transaction.atomic():
            with connection.cursor() as cursor:
                # 1-ci addım: Ayselin qrupu dəyişdirilir (hələ commit olunmayıb)
                cursor.execute(
                    "UPDATE student_accounts SET group_name = %s WHERE full_name = %s",
                    ["IT-22A", "Aysel Həsənova"]
                )
                # 2-ci addım: 150 AZN balansdan 200 AZN çıxılmağa cəhd edilir
                cursor.execute(
                    "UPDATE student_accounts SET balance = balance - 200 WHERE full_name = %s",
                    ["Aysel Həsənova"]
                )
                cursor.execute("SELECT balance FROM student_accounts WHERE full_name = %s", ["Aysel Həsənova"])
                new_balance = cursor.fetchone()[0]
                if new_balance < 0:
                    raise ValueError("Balansda kifayət qədər vəsait yoxdur (150 AZN < 200 AZN)!")
        message = "UĞURLU: Əməliyyat tamamlandı."
    except ValueError as err:
        message = f"ROLLBACK İCRA OLUNDU: {err} Nə balans, nə də qrup adı dəyişdirildi."

    status_before, status_after = close_db_and_get_status()

    html = f"""
    <h2>Tranzaksiya Nəticəsi (Rollback Ssenarisi)</h2>
    <p style="color: red;"><b>{message}</b></p>
    <p>DB Statusu: {status_before} &rarr; <b>{status_after}</b></p>
    <a href="/">Cədvələ qayıt və yoxla</a>
    """
    return HttpResponse(html)


def reset_demo(request):
    """Cədvəli təmizləyib ilkin tələbə məlumatlarını bərpa edir."""
    with connection.cursor() as cursor:
        cursor.execute("DROP TABLE IF EXISTS student_accounts")
    ensure_table_and_seed()
    status_before, status_after = close_db_and_get_status()

    html = f"""
    <h2>Məlumatlar sıfırlandı</h2>
    <p>DB Statusu: {status_before} &rarr; <b>{status_after}</b></p>
    <a href="/">Ana səhifəyə qayıt</a>
    """
    return HttpResponse(html)