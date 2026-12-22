import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker



# Locate the .env file in the project root
env_path = Path(__file__).resolve().parents[3] / ".env"

# Load environment variables
load_dotenv(env_path)

# Read the PostgreSQL password
db_password = os.getenv("POSTGRES_PASSWORD")

if not db_password:
    raise RuntimeError("POSTGRES_PASSWORD is not configured")

# Build the database connection URL
DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username="deployhub",
    password=db_password,
    host=os.getenv("DB_HOST", "127.0.0.1"),
    port=5432,
    database="deployhub_db",
)

# Create SQLAlchemy engine
#this is used to handle the connection to the database and manage the connection pool.
engine = create_engine(  #connection manager 
    DATABASE_URL,
    pool_pre_ping=True,
)

# Create session factory that will be used to create new database sessions.
SessionLocal = sessionmaker(
    bind=engine, #Whenever a session needs to perform database operations, use this engine to obtain a connection."
    autoflush=False,
    expire_on_commit=False,
)
# autoflush=False → "Don't send automatically."
# SQLAlchemy won't automatically send pending changes before certain queries. commit() will still flush them.

# - expire_on_commit=False → "Don't reload automatically."
# SQLAlchemy keeps already-loaded Python object values after committing
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()

# Session → Engine → Database connection → PostgreSQL
#         engine → Manages connections to PostgreSQL.



# SessionLocal → Factory that creates database sessions.



# db → An individual session used to manage database operations.


#User → FastAPI → Pydantic → SQLAlchemy → Psycopg → PostgreSQL




### 1. `autoflush=False` — Control when changes are sent

# Use: Prevent SQLAlchemy from automatically sending pending INSERT/UPDATE/DELETE operations before certain queries.

# Example:

# ```
# db.add(new_application)# With autoflush=False, this SELECT won't# automatically send the pending INSERT first.db.scalars(select(Application)).all()db.commit()  # Saves the application
# ```

# Why is it useful?

# It gives developers more control over when pending changes are sent to PostgreSQL.

# Remember: "I control when SQL is flushed."

# ### 2. `expire_on_commit=False` — Keep loaded values available

# Use: Prevent SQLAlchemy from automatically marking loaded object attributes for reloading after a commit.

# Example:

# ```
# db.add(new_application)db.commit()print(new_application.name)
# ```

# With `expire_on_commit=False`, SQLAlchemy can use the already-loaded name without querying PostgreSQL again.

# Why is it useful?

# In FastAPI, we often save a record and immediately return its information.

# Avoiding unnecessary reloads can make that simpler.

# Remember: "Keep my loaded values after commit."

# ### Final comparison

# | Setting                  | Main use                                           |
# | ------------------------ | -------------------------------------------------- |
# | `autoflush=False`        | Control automatic database writes before queries   |
# | `expire_on_commit=False` | Avoid automatic attribute reloads after committing |

# Important: Neither setting is mandatory. SQLAlchemy's defaults are `autoflush=True` and `expire_on_commit=True`.

# For our DeployHub project, we've explicitly disabled both to control when SQLAlchemy flushes changes and when it expires object attributes.

# autoflush=True means SQLAlchemy automatically sends pending database changes before certain queries, so those queries can see the changes within the same transaction.