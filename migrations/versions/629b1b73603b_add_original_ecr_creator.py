"""add original ecr creator

Revision ID: 629b1b73603b
Revises: add_ecr_priority
Create Date: 2026-08-22 14:19:47.055386

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '629b1b73603b'
down_revision = 'add_ecr_priority'
branch_labels = None
depends_on = None



def upgrade():
    with op.batch_alter_table('engineering_change_request', schema=None) as batch_op:
        batch_op.add_column(
            sa.Column(
                'created_by_user_id',
                sa.Integer(),
                nullable=False,
                server_default='1'
            )
        )
        batch_op.create_foreign_key(
            'fk_ecr_created_by_user_id_user',
            'user',
            ['created_by_user_id'],
            ['id']
        )

    op.execute(
        'UPDATE engineering_change_request '
        'SET created_by_user_id = user_id'
    )


def downgrade():
    with op.batch_alter_table('engineering_change_request', schema=None) as batch_op:
        batch_op.drop_constraint(
            'fk_ecr_created_by_user_id_user',
            type_='foreignkey'
        )
        batch_op.drop_column('created_by_user_id')

    # ### end Alembic commands ###
