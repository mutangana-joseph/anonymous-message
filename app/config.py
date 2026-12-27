from dotenv import load_dotenv
import os
load_dotenv()

ORACLE_USER=os.getenv("ORACLE_USER")
ORACLE_DSN=os.getenv("ORACLE_DSN")
ORACLE_PASSWORD=os.getenv("ORACLE_PASSWORD")