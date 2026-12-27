from alembic import op
import sqlalchemy as sa

revision = "0002_analyses"
down_revision = "0001_leads"
branch_labels = None
depends_on = None

def upgrade():
    op.create_table("lead_analyses",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("lead_id", sa.Uuid(), sa.ForeignKey("leads.id", ondelete="CASCADE"), nullable=False),
        sa.Column("result", sa.JSON(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False))
    op.create_index("ix_lead_analyses_lead_id", "lead_analyses", ["lead_id"])

def downgrade():
    op.drop_table("lead_analyses")
