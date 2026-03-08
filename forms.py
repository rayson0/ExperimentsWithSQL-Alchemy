from flask_wtf import *
from wtforms.validators import *
from wtforms import *


class AddUserForm(FlaskForm):
    login = StringField('login', validators=[DataRequired()])
    age =  IntegerField('age', validators=[DataRequired()])
    about_me = TextAreaField('about_me', validators=[DataRequired(), Length(min=3)])
    submit = SubmitField('Зарегистрироваться')


class BuyProductForm(FlaskForm):
    products = SelectField('products', choices=[('Шоколад', 'Шоколад'),
                                                ('Печенье', 'Печенье'),
                                                ('Мармелад', 'Мармелад')],
                           validators=[DataRequired()])
    submit = SubmitField('Оплатить')
