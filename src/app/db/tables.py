from sqlalchemy import (
    BigInteger,
    CheckConstraint,
    Column,
    DateTime,
    Identity,
    MetaData,
    String,
    Table,
    func,
)

# Central registry for database table definitions
metadata = MetaData()


saved_reports = Table(
    "saved_reports",
    metadata,
    Column(
        "report_id",
        BigInteger,
        Identity(),
        primary_key=True,
    ),
    Column(
        "report_name",
        String(150),
        nullable=False,
    ),
    Column(
        "metric_name",
        String(100),
        nullable=False,
    ),
    Column(
        "created_by",
        BigInteger,
        nullable=False,
    ),
    Column(
        "created_at",
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    ),
    Column(
        "updated_at",
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    ),
    CheckConstraint(
        "length(trim(report_name)) > 0",
        name="ck_saved_reports_name_not_blank",
    ),
    CheckConstraint(
        "length(trim(metric_name)) > 0",
        name="ck_saved_reports_metric_not_blank",
    ),
)
