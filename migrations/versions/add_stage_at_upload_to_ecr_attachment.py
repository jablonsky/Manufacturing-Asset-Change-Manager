"""add stage at upload to ecr attachment

Revision ID: add_stage_at_upload
Revises: cf229c4d7388
Create Date: 2026-08-21

"""
from alembic import op
import sqlalchemy as sa


revision = 'add_stage_at_upload'
down_revision = 'cf229c4d7388'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        'ecr_attachment',
        sa.Column(
            'stage_at_upload',
            sa.String(length=80),
            nullable=False,
            server_default='unknown'
        )
    )


def downgrade():
    op.drop_column('ecr_attachment', 'stage_at_upload')