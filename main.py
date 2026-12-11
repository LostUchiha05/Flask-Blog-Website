from flask import Flask,render_template,url_for,request,session,abort,redirect,flash
import markdown
import os
import json
from pathlib import Path
from datetime import timedelta
from dotenv import load_dotenv
load_dotenv()
FOLDER_NAME = Path('D:/achu/Main/FlaskBlogPart2/posts/')
app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")
app.permanent_session_lifetime = timedelta(days=1)

def get_data():
    Data = []

    if not FOLDER_NAME.exists():
        return Data

    for item in FOLDER_NAME.iterdir():
        if item.is_file():
            Data.append({
                "filename":item.name,
                "slug":item.stem,
                "title":item.stem.replace("-"," ").replace("_"," "),
                "ext":item.suffix.lower(),
            })
    return Data

@app.route("/")
def homePage():
    posts = get_data()
    return render_template("index2.html",Data=posts)

@app.route("/<filename>")
def view_file(filename):
    extention = {".txt",".md"}
    safename = Path(filename).name
    path = None
    
    for ext in extention:
        candidate = FOLDER_NAME / f"{safename}{ext}"
        if candidate.is_file():
            path = candidate
            break
    
    if path is None:
        abort(404)
        

    with open (path,'r') as file:
        data = file.read()
        if path.suffix.lower() == '.md':
            stringOfMarkdown = markdown.markdown(data,extensions=['markdown.extensions.attr_list','markdown.extensions.codehilite','markdown.extensions.fenced_code'])
        else:
            return render_template('txtread.html', stringOfMarkdown = data,filename = candidate.name)

    return render_template("file.html",stringOfMarkdown = stringOfMarkdown,filename = candidate.name)

@app.route("/login",methods = ["POST","GET"])
def login():
    if request.method == "POST":
        user = request.form["username"]
        password = request.form['password']
        if user == os.getenv("ADMIN_USERNAME") and password == os.getenv('ADMIN_PASSWORD'):
            session.clear()
            session["user"] = user
            flash("Login Successful!")
            session.permanent = True
            return redirect(url_for('user'))
        else:
            return render_template("Login.html")
    else:
        if "user" in session:
            flash("Welcome Back!")
            return redirect(url_for("homePage"))
        return render_template("Login.html")    

@app.route("/user")
def user():
    if "user" in session:
        return redirect(url_for("homePage"))
    else:
        flash("You are not logged in")
        return redirect(url_for("login"))

@app.route("/logout")
def logout():
    if "user" in session:
        user = session["user"]
        session.pop("user",None)
        flash(f"You have been logged out!{user}","info")
        return redirect(url_for("homePage"))


@app.route("/edit/<filename>",methods=["GET","POST"])
def edit_post(filename):
    if "user" not in session:
        flash("Please log in to edit files.", "warning")
        return redirect(url_for("homePage"))
    
    extention = {".txt",".md"}
    safename = Path(filename).name
    path = None
    
    for ext in extention:
        candidate = FOLDER_NAME / f"{safename}{ext}"
        if candidate.is_file():
            path = candidate
            break
    
    if path is None:
        abort(404)

    if request.method == 'POST':
        updated_text = request.form.get('content','').replace('\r\n', '\n')
        with open(path,'w',encoding='utf-8',newline='') as f:
            f.write(updated_text)
        flash(f'"{filename}" has been edited','success')
        return redirect(url_for('edit_post',filename=filename))
    
    with open(path,'r',encoding='utf-8') as f:
        existing_text = f.read()

    return render_template("edit.html",filename=filename,content=existing_text)
    
@app.route('/delete/<filename>')
def delete_post(filename):
    extention = {".txt",".md"}
    safename = Path(filename).name
    path = None

    for ext in extention:
        candidate = FOLDER_NAME / f"{safename}{ext}"
        if candidate.is_file():
            path = candidate

    if os.path.exists(path):
        os.remove(path)

    return redirect(url_for("homePage"))


@app.route('/create_post',methods=['POST','GET'])
def create_post():
    if request.method == 'POST':
        filename = request.form['title'].strip() or 'untited'
        content = request.form['content']
        ext = request.form['ext']
        filename = f"{filename}{ext}"

        file_path = FOLDER_NAME / filename
        f = open(file_path,'x')
        if os.path.exists(file_path):
            with open(file_path,'w',encoding='utf-8') as file:
                file.write(content)
        return redirect(url_for("homePage"))
    
    return render_template("create_post.html")
if __name__ == "__main__":
    app.run(debug=True)
