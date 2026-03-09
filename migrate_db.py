import pymysql
from database import DATABASE_URL

# Parse DATABASE_URL: mysql+pymysql://root:@localhost/triageai
# We need to extract the parts for a direct connection
# Assuming the format is mysql+pymysql://user:password@host/dbname
try:
    # Basic parsing for this specific URL format
    # "mysql+pymysql://root:@localhost/triageai"
    user_part = DATABASE_URL.split("://")[1].split("@")[0]
    user = user_part.split(":")[0]
    password = user_part.split(":")[1] if ":" in user_part else ""
    
    host_db = DATABASE_URL.split("@")[1]
    host = host_db.split("/")[0]
    db_name = host_db.split("/")[1]

    connection = pymysql.connect(
        host=host,
        user=user,
        password=password,
        database=db_name
    )

    try:
        with connection.cursor() as cursor:
            # Check if columns exist first to avoid errors
            cursor.execute("SHOW COLUMNS FROM patients LIKE 'medications'")
            if not cursor.fetchone():
                print("Adding 'medications' column...")
                cursor.execute("ALTER TABLE patients ADD COLUMN medications TEXT DEFAULT NULL")
            
            cursor.execute("SHOW COLUMNS FROM patients LIKE 'allergies'")
            if not cursor.fetchone():
                print("Adding 'allergies' column...")
                cursor.execute("ALTER TABLE patients ADD COLUMN allergies TEXT DEFAULT NULL")
            
            connection.commit()
            print("Migration successful.")
    finally:
        connection.close()

except Exception as e:
    print(f"Migration failed: {e}")
