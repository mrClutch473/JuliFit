from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func
from sqlalchemy import ForeignKey

from core.database import Base

class Exercise(Base):
    __tablename__ = "exercises"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column()
    workout_id: Mapped[int] = mapped_column(ForeignKey("workouts.id"))
    status: Mapped[str] = mapped_column()
    sets: Mapped[int] = mapped_column()
    rest_time: Mapped[int] = mapped_column()
    order: Mapped[int] = mapped_column()
    description: Mapped[str] = mapped_column()
    reps: Mapped[int] = mapped_column()
    weight: Mapped[int] = mapped_column(nullable=True)
    code_name: Mapped[str] = mapped_column()