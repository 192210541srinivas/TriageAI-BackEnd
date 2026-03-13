from database import engine
from sqlalchemy import text

def check_schema():
    with engine.connect() as conn:
        print("Columns in 'patients' table:")
        result = conn.execute(text("DESCRIBE patients"))
        for row in result:
            print(row)

if __name__ == "__main__":
    check_schema()
