"""Rename the application schema while retaining its tables, keys and grants."""

from alembic import op

revision = "0015_nvt_schema"
down_revision = "0014_erp_core"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("ALTER SCHEMA eke_dev RENAME TO nvt_dev")


def downgrade() -> None:
    op.execute("ALTER SCHEMA nvt_dev RENAME TO eke_dev")
