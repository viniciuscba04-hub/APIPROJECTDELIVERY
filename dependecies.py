from models import db
from sqlalchemy.orm import sessionmaker

def gerar_sessao():
    try:
        Session = sessionmaker(bind=db)
        session = Session()
        yield session
    finally:
        session.close()