
from __future__ import annotations

from alembic import op
import sqlalchemy as sa

revision = "0001_create_tables"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "order_lines",
        sa.Column("id", sa.Integer, primary_key=True, autoincrement=True),
        sa.Column("order_id", sa.String(255), nullable=False),
        sa.Column("sku", sa.String(255), nullable=False),
        sa.Column("qty", sa.Integer, nullable=False),
    )
    op.create_table(
        "batches",
        sa.Column("id", sa.Integer, primary_key=True, autoincrement=True),
        sa.Column("reference", sa.String(255), nullable=False, unique=True),
        sa.Column("sku", sa.String(255), nullable=False),
        sa.Column("_purchased_quantity", sa.Integer, nullable=False),
        sa.Column("eta", sa.Date, nullable=True),
    )
    op.create_table(
        "allocations",
        sa.Column("id", sa.Integer, primary_key=True, autoincrement=True),
        sa.Column("orderline_id", sa.Integer, sa.ForeignKey("order_lines.id")),
        sa.Column("batch_id", sa.Integer, sa.ForeignKey("batches.id")),
    )


def downgrade() -> None:
    op.drop_table("allocations")
    op.drop_table("batches")
    op.drop_table("order_lines")
