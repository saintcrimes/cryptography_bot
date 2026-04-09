from bot.database.models import BaseModel
from sqlalchemy.orm import Mapped, mapped_column


class lang(BaseModel):
    __tablename__ = "language"
    lang: Mapped[str] = mapped_column(primary_key=True)
    