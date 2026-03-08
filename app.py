from flask import *
from flask_sqlalchemy import *
from forms import *
from sqlalchemy.orm import *
from string import *
from random import *


class Base(DeclarativeBase):
    pass


db = SQLAlchemy(model_class=Base)

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:123@localhost/postgres'
app.config['SECRET_KEY'] = ''.join(choices(ascii_letters, k=15))
db.init_app(app)


class Users(db.Model):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True)
    login: Mapped[str] = mapped_column(unique=True)
    age: Mapped[int] = mapped_column(nullable=False)
    about_me: Mapped[str] = mapped_column(nullable=False)


with app.app_context():
    db.create_all()


@app.route('/', methods=['POST', 'GET'])
def index():
    form = AddUserForm()
    if form.validate_on_submit():
        req = db.session.execute(db.select(Users).filter_by(login='kirill')).scalar_one()
        print(req.login)
        if req:
            db.session.add(Users(login=request.form['login'],
                                 age=request.form['age'],
                                 about_me=request.form['about_me']))
            db.session.commit()
        else:
            flash('Логин уже имеется, придумайте другой!')
    return render_template('index.html',
                           form=form,
                           users=db.session.execute(db.select(Users)).scalars())


# from forms import *
# import psycopg2
# from flask import Flask, render_template
#
# app = Flask(__name__)
#
# def get_db_connection():
#     conn = psycopg2.connect(host="localhost",
#                             database="postgres",
#                             user='postgres',
#                             password='123')
#     return conn
#
#
# @app.route('/')
# def index():
#     with get_db_connection() as conn:
#         cur = conn.cursor()
#         cur.execute('SELECT * FROM users;')
#         users = cur.fetchall()
#     return render_template('index.html',
#                            users=users,
#                            form=AddUserForm())


if __name__ == '__main__':
    app.run()

# form = BuyProductForm()
# if request.method == 'POST':
#     db.session.add(Purchasses(id, request.form['products']))
#     db.session.commit()
# return render_template('index.html',
#                        users=db.query.all(),
#                        form=form)
