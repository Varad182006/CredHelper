"""Initial database schema

Revision ID: 001_initial
Revises:
Create Date: 2024-01-01 00:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '001_initial'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Create users table
    op.create_table(
        'users',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('username', sa.String(length=50), nullable=False),
        sa.Column('email', sa.String(length=100), nullable=False),
        sa.Column('hashed_password', sa.String(length=255), nullable=False),
        sa.Column('is_active', sa.Boolean(), nullable=True, default=True),
        sa.Column('is_admin', sa.Boolean(), nullable=True, default=False),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.Column('updated_at', sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_users_email'), 'users', ['email'], unique=True)
    op.create_index(op.f('ix_users_id'), 'users', ['id'], unique=False)
    op.create_index(op.f('ix_users_username'), 'users', ['username'], unique=True)

    # Create credit_cards table
    op.create_table(
        'credit_cards',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(length=100), nullable=False),
        sa.Column('bank', sa.String(length=50), nullable=False),
        sa.Column('card_type', sa.String(length=50), nullable=True),
        sa.Column('food_reward_rate', sa.Float(), nullable=True, default=1.0),
        sa.Column('travel_reward_rate', sa.Float(), nullable=True, default=1.0),
        sa.Column('shopping_reward_rate', sa.Float(), nullable=True, default=1.0),
        sa.Column('other_reward_rate', sa.Float(), nullable=True, default=0.5),
        sa.Column('annual_fee', sa.Float(), nullable=True, default=0.0),
        sa.Column('joining_fee', sa.Float(), nullable=True, default=0.0),
        sa.Column('fee_waiver_condition', sa.String(length=255), nullable=True),
        sa.Column('welcome_bonus', sa.Integer(), nullable=True, default=0),
        sa.Column('monthly_cap', sa.Integer(), nullable=True, default=0),
        sa.Column('is_active', sa.Boolean(), nullable=True, default=True),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.Column('updated_at', sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_credit_cards_id'), 'credit_cards', ['id'], unique=False)

    # Create user_recommendations table
    op.create_table(
        'user_recommendations',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('user_id', sa.Integer(), nullable=False),
        sa.Column('monthly_food', sa.Float(), nullable=True),
        sa.Column('monthly_travel', sa.Float(), nullable=True),
        sa.Column('monthly_shopping', sa.Float(), nullable=True),
        sa.Column('recommended_card_id', sa.Integer(), nullable=True),
        sa.Column('recommended_points', sa.Float(), nullable=True),
        sa.Column('recommendation_type', sa.String(length=50), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.ForeignKeyConstraint(['recommended_card_id'], ['credit_cards.id'], ),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_user_recommendations_id'), 'user_recommendations', ['id'], unique=False)


def downgrade() -> None:
    op.drop_index(op.f('ix_user_recommendations_id'), table_name='user_recommendations')
    op.drop_table('user_recommendations')
    op.drop_index(op.f('ix_credit_cards_id'), table_name='credit_cards')
    op.drop_table('credit_cards')
    op.drop_index(op.f('ix_users_username'), table_name='users')
    op.drop_index(op.f('ix_users_id'), table_name='users')
    op.drop_index(op.f('ix_users_email'), table_name='users')
    op.drop_table('users')
