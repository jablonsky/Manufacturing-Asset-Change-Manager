import os

# absolute path to the flask 
basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
	# cryptographically sing data (login, flash messages, flask-wtf)
	SECRET_KEY = os.environ.get('SECRET_KEY') or 'temporary-development-key'

	SQLALCHEMY_DATABASE_URI = (os.environ.get('DATABASE_URL') or 'sqlite:///' + os.path.join(basedir, 'database.db'))

	SQLALCHEMY_TRACK_MODIFICATIONS = False


	UPLOAD_FOLDER = os.path.join(basedir, 'upload') #show where it will be uploaded
	MAX_CONTENT_LENGTH = 10 * 1024 * 1024 # 10MB size max