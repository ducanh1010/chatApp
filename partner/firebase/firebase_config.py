import firebase_admin
from firebase_admin import credentials, db, messaging
from decouple import config

class FirebaseApp:
    _app = None

    @classmethod
    def init_app(cls):
        if cls._app:
            return cls._app
        try:
            cls._app = firebase_admin.get_app()
            return cls._app
        except ValueError:
            vault = "credential_firebase"
            v = getattr(vault, "value", {}) if vault else {}

            private_key = v.get("private_key") or config('GCP_PRIVATE_KEY', default=None)
            if private_key:
                private_key = private_key.replace('\\n', '\n')

            project_id = v.get("project_id") or config('GCP_PROJECT_ID', default=None)
            region = config('GCP_FIREBASE_REGION', default='asia-southeast1')

            cred_dict = {
                "type": "service_account",
                "project_id": project_id,
                "private_key_id": v.get("private_key_id") or config('GCP_PRIVATE_KEY_ID', default=None),
                "private_key": private_key,
                "client_email": v.get("client_email") or config('GCP_CLIENT_EMAIL', default=None),
                "client_id": v.get("client_id") or config('GCP_CLIENT_ID', default=None),
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token",
                "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
                "client_x509_cert_url": v.get("client_x509_cert_url") or config('GCP_CLIENT_X509_CERT_URL', default=None),
            }

            cred = credentials.Certificate(cred_dict)
            database_url = f"https://{project_id}-default-rtdb.{region}.firebasedatabase.app"

            cls._app = firebase_admin.initialize_app(cred, {
                "databaseURL": database_url
            })
            return cls._app

    @classmethod
    def db_ref(cls, path: str):
        cls.init_app()
        return db.reference(path)

    @classmethod
    def get_value(cls, path: str):
        try:
            return cls.db_ref(path).get()
        except Exception as e:
            print(f"Error getting value at {path}: {e}")
            return None

    @classmethod
    def set_value(cls, path: str, data):
        try:
            cls.db_ref(path).set(data)
            return True
        except Exception as e:
            print(f"Error setting value at {path}: {e}")
            return False

    @classmethod
    def update_value(cls, path: str, data):
        try:
            cls.db_ref(path).update(data)
            return True
        except Exception as e:
            print(f"Error updating value at {path}: {e}")
            return False

    @classmethod
    def send_message(cls, message):
        cls.init_app()
        try:
            return messaging.send(message)
        except Exception as e:
            print(f"Error sending FCM message: {e}")
            return None
