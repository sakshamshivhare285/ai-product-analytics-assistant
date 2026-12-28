import pytest
from sqlalchemy import insert
from sqlalchemy.exc import IntegrityError

from app.db.engine import engine
from app.db.tables import saved_reports


def test_insert_saved_report_generates_id_and_timestamps():
    with engine.connect() as connection:
        transaction = connection.begin()

        try:
            result = connection.execute(
                insert(saved_reports)
                .values(
                    report_name="Monthly Subscription Conversion",
                    metric_name="conversion_rate",
                    created_by=101,
                )
                .returning(
                    saved_reports.c.report_id,
                    saved_reports.c.report_name,
                    saved_reports.c.created_at,
                    saved_reports.c.updated_at,
                )
            )

            report = result.mappings().one()

            assert report["report_id"] is not None
            assert report["report_name"] == ("Monthly Subscription Conversion")
            assert report["created_at"] is not None
            assert report["updated_at"] is not None

        finally:
            transaction.rollback()


@pytest.mark.parametrize(
    "report_name",
    ["", "   "],
)
def test_insert_rejects_blank_report_name(report_name):
    with engine.connect() as connection:
        transaction = connection.begin()

        try:
            with pytest.raises(IntegrityError):
                connection.execute(
                    insert(saved_reports).values(
                        report_name=report_name,
                        metric_name="conversion_rate",
                        created_by=101,
                    )
                )
        finally:
            transaction.rollback()


@pytest.mark.parametrize(
    "metric_name",
    ["", "   "],
)
def test_insert_rejects_blank_metric_name(metric_name):
    with engine.connect() as connection:
        transaction = connection.begin()

        try:
            with pytest.raises(IntegrityError):
                connection.execute(
                    insert(saved_reports).values(
                        report_name="Monthly Conversion",
                        metric_name=metric_name,
                        created_by=101,
                    )
                )
        finally:
            transaction.rollback()


@pytest.mark.parametrize(
    "overrides",
    [
        {"report_id": None},
        {"report_name": None},
        {"metric_name": None},
        {"created_by": None},
        {"created_at": None},
        {"updated_at": None},
    ],
)
def test_insert_rejects_null_required_fields(overrides):
    values = {
        "report_name": "Monthly Conversion",
        "metric_name": "conversion_rate",
        "created_by": 101,
    }

    values.update(overrides)

    with engine.connect() as connection:
        transaction = connection.begin()

        try:
            with pytest.raises(IntegrityError):
                connection.execute(insert(saved_reports).values(**values))
        finally:
            transaction.rollback()
