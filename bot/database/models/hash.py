from bot.database.models import BaseModel
from sqlalchemy.orm import Mapped, mapped_column

class hash(BaseModel):
    __tablename__ = "hash_table"

    hash_word: Mapped[str] = mapped_column(primary_key=True)
    hashed_key: Mapped[str] = mapped_column()
    
