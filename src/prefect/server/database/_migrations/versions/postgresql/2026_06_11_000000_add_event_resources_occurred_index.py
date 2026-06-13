"""Add event_resources occurred index

Revision ID: add_event_resources_occurred_index
Revises: 7218aad17905
Create Date: 2026-06-11

"""

from alembic import op

revision = "add_event_resources_occurred_index"
down_revision = "7218aad17905"
branch_labels = None
depends_on = None


def upgrade():
    with op.get_context().autocommit_block():
        op.execute(
            """
            CREATE INDEX CONCURRENTLY IF NOT EXISTS
            ix_event_resources_occurred
            ON event_resources (occurred)
            """
        )


def downgrade():
    with op.get_context().autocommit_block():
        op.execute(
            """
            DROP INDEX CONCURRENTLY IF EXISTS
            ix_event_resources_occurred
            """
        )