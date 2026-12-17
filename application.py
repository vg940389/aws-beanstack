from flask import Flask

# Elastic Beanstalk looks for a WSGI callable named `application` by default.
application = Flask(__name__)

GREETING = "Hello from 74cudwfj Elastic Beanstalk CI-CD verification-202612171012502996"


@application.route("/")
def index():
    return GREETING


if __name__ == "__main__":
    application.run(host="0.0.0.0", port=5000)
