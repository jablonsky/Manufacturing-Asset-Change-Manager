"""add priority to engineering change request

Revision ID: add_ecr_priority
Revises: add_stage_at_upload
Create Date: 2026-08-21

"""
from alembic import op
import sqlalchemy as sa


revision = 'add_ecr_priority'
down_revision = 'add_stage_at_upload'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        'engineering_change_request',
        sa.Column(
            'priority',
            sa.String(length=20),
            nullable=False,
            server_default='medium'
        )
    )


def downgrade():
    op.drop_column('engineering_change_request', 'priority')