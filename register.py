from flask import Flask , render_template ,request ,flash ,redirect , url_for, session

app = Flask(__name__)
app.secret_key = "something"
users=[]

@app.route("/")
def home():
    return render_template("register.html")

@app.route("/register", methods=["POST","GET"])
def register():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        username = request.form.get("username")
        password = request.form.get("password")
        c_password = request.form.get("c_password")

        if password != c_password :
            flash("Password Doesn't Match!")
            return redirect(url_for("home"))
        
        for e in users:
            if e["email"] == email:
               flash("Email already Exist!")
               return redirect(url_for("home"))
            
        user = {
            "name": name,
            "email": email,
            "username": username,
            "password": password
                }
        
        session["name"] = name
        session["email"] = email
        session["username"] = username
        
        users.append(user)

        flash("Registeration successfull")
        return redirect(url_for("dashboard"))
    
    return render_template("register.html")

@app.route("/login" , methods=["POST","GET"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        for i in users:
            if i["email"] == email and i["password"] == password:
               session["name"] = i["name"]
               session["email"] = i["email"]
               session["username"] = i["username"]
               return redirect(url_for("dashboard"))

    return render_template("login.html")    

@app.route("/dashboard")
def dashboard():
    if "email" not in session:
        return redirect(url_for("login"))  
    
    return render_template(
        "dashboard.html",
        name=session.get("name"),
        email=session.get("email"),
        username=session.get("username")

        )

@app.route("/logout")
def logout():
    session.clear()
    flash("Logged out successfully")
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)