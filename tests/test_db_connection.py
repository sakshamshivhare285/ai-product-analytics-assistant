from sqlalchemy import text

from app.db.engine import engine


def test_neon_database_connection():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        assert result.scalar_one() == 1


def test_connection_returns_to_pool():
    with engine.connect() as connection:
        assert connection.closed is False

    assert connection.closed is True

    print(engine.pool.status())


def test_transaction_rollback():
    with engine.connect() as connection:
        transaction = connection.begin()

        connection.execute(
            text("""
                CREATE TEMPORARY TABLE transaction_test (
                    id INTEGER,
                    name TEXT
                )
            """)
        )

        connection.execute(
            text("""
                INSERT INTO transaction_test (id, name)
                VALUES (1, 'Test Report')
            """)
        )

        transaction.rollback()

        result = connection.execute(
            text("""
                SELECT to_regclass('pg_temp.transaction_test')
                       IS NULL
            """)
        )

        assert result.scalar_one() is True


def test_read_database_version():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version()"))

        database_version = result.scalar_one()

        assert "PostgreSQL" in database_version


def test_read_multiple_rows():
    with engine.connect() as connection:
        result = connection.execute(
            text("""
                SELECT
                    current_database() AS database_name,
                    current_user AS database_user
            """)
        )

        rows = result.fetchall()
        print("Rows:", rows)
        print("First row:", rows[0])
        print("Database:", rows[0].database_name)
        print("As dictionary:", dict(rows[0]._mapping))

        assert len(rows) == 1
        assert rows[0].database_name is not None
        assert rows[0].database_user is not None


def test_read_multiple_customer_records():
    with engine.connect() as connection:
        result = connection.execute(
            text("""
                SELECT
                    customer_id,
                    customer_name,
                    country
                FROM (
                    VALUES
                        (101, 'Rahul', 'India'),
                        (102, 'Sarah', 'Denmark'),
                        (103, 'Alex', 'Germany')
                ) AS customers(
                    customer_id,
                    customer_name,
                    country
                )
            """)
        )

        rows = result.fetchall()

        customers = [dict(row._mapping) for row in rows]

        assert len(customers) == 3
        assert customers[0]["customer_name"] == "Rahul"
        assert customers[1]["country"] == "Denmark"
        assert customers[2]["customer_id"] == 103


def test_parameterized_query():
    country = "Denmark"

    with engine.connect() as connection:
        result = connection.execute(
            text("""
                SELECT
                    customer_id,
                    customer_name,
                    country
                FROM (
                    VALUES
                        (101, 'Rahul', 'India'),
                        (102, 'Sarah', 'Denmark'),
                        (103, 'Alex', 'Germany')
                ) AS customers(
                    customer_id,
                    customer_name,
                    country
                )
                WHERE country = :country
            """),
            {"country": country},
        )

        rows = result.fetchall()

        assert len(rows) == 1
        assert rows[0].customer_name == "Sarah"
