from sqlalchemy import create_engine #create session
from sqlalchemy.orm import sessionmaker,declarative_base #t7el session (tvalidi connexion)
DATABASE_URL = "mysql+pymysql://root@localhost:3306/project"

engine = create_engine(
    DATABASE_URL,
    echo=True   
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()
