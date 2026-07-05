'''
views for register, log in/out , account (update user)
user's list of Blog posts
'''

from flask import render_template,url_for, flash, redirect, request,Blueprint
from flask_login import login_user, current_user, logout_user, login_required
from puppycompanyblog import db
from puppycompanyblog.models import User, BlogPost
from puppycompanyblog.users.forms import RegistrationForm, LoginForm, UpdateUserForm
from puppycompanyblog.users.picture_handlers import add_profile_pic

#create blueprint and register in __init__
users = Blueprint('users',__name__)

# Register
@users.route('/register',methods=['GET','POST'])
def register():
    form = RegistrationForm() #create obj of form class

    if form.validate_on_submit(): 
        #obj to add to db
        user = User(email= form.email.data,
                username=form.username.data,
                password=form.password.data)
        
        db.session.add(user) #add to db
        db.session.commit()
        flash('Thanks for registration!')
        return redirect(url_for('users.login'))
    
    return render_template('register.html', form=form)

# Login
@users.route('/login',methods=['GET','POST'])
def login():

    form = LoginForm()
    if form.validate_on_submit():

        user = User.query.filter_by(email=form.email.data).first()
        #get the user by its email

        if user.check_password(form.password.data) and user is not None:

            login_user(user) #flask fn
            flash('Login Successful !')

            next=request.args.get('next') #get the next page trying to access from session

            if next==None or not next[0] =='/':
                next=url_for('core.index') #index (home page) is in core
            
            return redirect(next)
        
    return render_template('login.html',form=form)


#Logout
@users.route("/logout")
def logout():
    logout_user() #built in from flask_login
    return redirect(url_for("core.index"))
 #redirect to home page after logout
 #here home page is part of the core folder/blueprint

 # Accounts page (update UserForm)
@users.route('/account',methods=['GET','POST'])
@login_required
def account():

    form = UpdateUserForm()
    if form.validate_on_submit():

        if form.picture.data: #if user has uploaded a pic in the form
            username = current_user.username

            #pass pic and username to the function in picture_handler.py
            pic = add_profile_pic(form.picture.data,username)

            #current_user is in flask-login
            current_user.profile_image = pic #fn rturns name of the pic ie usename.png

        current_user.username=form.username.data
        current_user.email=form.email.data
        db.session.commit()
        flash(' User Account Updated')
        return redirect(url_for('users.account'))
    
    elif request.method=='GET': 
         #not submitting anything, just grabbing the current email info
         form.username.data=current_user.username
         form.email.data=current_user.email

    #set up profile_image variable to display in the form
    #search for it in this path
    profile_image= url_for('static',filename='/profile_pics'+current_user.profile_image)

    return render_template('account.html',profile_image=profile_image,form=form)

@users.route("/<username>")
def user_posts(username):
    page=request.args.get('page',1,type=int)
    #gets the current page number from the url, defualts to page number 1
    user= User.query.filter_by(username=username).first_or_404()
    # either the user exists (first) or wrong name (404)
    blog_posts=BlogPost.query.filter_by(author=user).order_by(BlogPost.date.desc()).paginate(page=page,per_page=5)
    #author was the name of the backreference in the relationship
    return render_template('user_blog_posts.html',blog_posts=blog_posts,user=user)
