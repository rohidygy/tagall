import os

from dotenv import load_dotenv

load_dotenv()


API_ID = int(os.getenv("API_ID", "25194940"))
API_HASH = os.getenv("API_HASH", "ed16f15b65c372cc60159afb62963824")
TOKEN = os.getenv("TOKEN", "9221736073:AAFbXwKs9dwXqd_CbGjEPM1WCkta0_sCG_A")
