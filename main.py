from flask import Flask,render_template
from flask_hot_reload import HotReload

app = Flask(__name__)
hot_reload = HotReload(app)

MOCK_ARTICLES = {
    1: {"title": "我的第一篇博客", 
        "content": "欢迎来到我的博客！这里记录我的学习日常。"},
    2: {"title": "Flask 学习笔记", 
        "content": "Flask 是一个轻量级的 Python Web 框架，非常适合做博客。"},
    3: {"title": "CSS Flex 布局实战", 
        "content": "Flex 布局真的太好用了，再也不怕排版了。"},
    4: {"title": "关于未来的计划", 
        "content": "接下来我要学习数据库，让博客能真正保存文章。"}
}

#主页
@app.route("/")
def index():
    return render_template("index.html")

#文章界面
@app.route("/articles")
def articles():
    return render_template("articles.html", all_articles=MOCK_ARTICLES)

@app.route("/articles/<int:article_id>")
def article_redirect(article_id):
    article = MOCK_ARTICLES.get(article_id, 
    {"title": "文章不存在", "content": "抱歉，你访问的文章找不到了。"})
    return render_template("article.html", article = article)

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
    return render_template("500.html")

if __name__ == "__main__":
    app.run(debug=True)