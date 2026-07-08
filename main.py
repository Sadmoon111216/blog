from flask import Flask,render_template

app = Flask(__name__)

#主页
@app.route("/")
def index():
    return render_template("index.html")

#文章界面
@app.route("/articles")
def articles():
    return render_template("articles.html")

#管理员界面
@app.route("/admin")
def admin():
    return render_template("admin.html")

#错误界面
@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html")

@app.errorhandler(500)
def internal_server_error(e):
    return render_template("505.html")

if __name__ == "__main__":
    app.run(debug=True)