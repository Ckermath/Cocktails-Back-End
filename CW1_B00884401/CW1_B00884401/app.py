from flask import Flask
from blueprints.cocktails.cocktails.cocktails import cocktails_bp
from blueprints.cocktails.auth.auth import auth_bp
from blueprints.cocktails.favourites.favourites import favourites_bp
from blueprints.cocktails.reviews.reviews import reviews_bp

app = Flask (__name__)
app.register_blueprint(cocktails_bp)
app.register_blueprint(reviews_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(favourites_bp)

if __name__ == "__main__":
    app.run(debug = True)