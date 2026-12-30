import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.automap import automap_base

DATABASE_URL = (
    "postgresql+psycopg2://postgres@localhost:5432/SQL_homework"
)


@pytest.fixture(scope="session")
def engine():
    engine = create_engine(DATABASE_URL)
    yield engine
    engine.dispose()


@pytest.fixture(scope="session")
def base(engine):
    Base = automap_base()
    Base.prepare(autoload_with=engine)
    return Base


@pytest.fixture
def session(engine):
    Session = sessionmaker(bind=engine)
    session = Session()
    yield session
    session.close()
