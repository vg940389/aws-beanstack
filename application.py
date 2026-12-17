from flask import Flask

# Elastic Beanstalk looks for a WSGI callable named `application` by default.
application = Flask(__name__)

# TODO: replace with the greeting string from the task brief (the brief's text was blank).
GREETING = "Hello from Flask on Elastic Beanstalk!"


@application.route("/")
def index():
    return GREETING


if __name__ == "__main__":
    application.run(host="0.0.0.0", port=5000)
