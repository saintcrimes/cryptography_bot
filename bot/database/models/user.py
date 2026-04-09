from bot.database.models import BaseModel
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import BigInteger

class user(BaseModel):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    tg_id: Mapped[int] = mapped_column(BigInteger, unique=True)
    username: Mapped[str] = mapped_column()
    fullname: Mapped[str] = mapped_column()

    