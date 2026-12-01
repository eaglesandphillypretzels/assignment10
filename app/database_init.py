from app.database import engine
from app.database import Base
from app.models.user import User # noqa: F401 
# Added so the table is registered even when init_db runs on its own

def init_db():
    Base.metadata.create_all(bind=engine)

def drop_db():
    Base.metadata.drop_all(bind=engine)

if __name__ == "__main__":
    init_db() # pragma: no cover