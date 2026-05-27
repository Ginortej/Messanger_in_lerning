from sqlalchemy.orm import Mapped
from Main_API.database import Base
from config import settings

class Admin(Base):
    name: Mapped[str]
    password: Mapped[str]
    tag: Mapped[str]
    token: Mapped[str]
    roule: Mapped[str]
    icons_admin: Mapped[str] = settings.ICONS
