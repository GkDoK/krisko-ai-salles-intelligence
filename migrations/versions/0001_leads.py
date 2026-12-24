from alembic import op
import sqlalchemy as sa

revision = "0001_leads"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table("leads",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("company", sa.String(200), nullable=False),
        sa.Column("industry", sa.String(120), nullable=False),
        sa.Column("website", sa.String(500), nullable=True),
        sa.Column("notes", sa.Text(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False))

def downgrade():
    op.drop_table("leads")
