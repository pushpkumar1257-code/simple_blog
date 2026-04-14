# Project Title: Simple Blog
# Name: Pushp
# Date: 14 April 2026

from flask import Flask, render_template, request, redirect

app = Flask(__name__)

posts = []

@app.route('/')
def home():
    return render_template('index.html', posts=posts)

@app.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']
        posts.append({'title': title, 'content': content})
        return redirect('/')
    return render_template('create.html')

@app.route('/edit/<int:index>', methods=['GET', 'POST'])
def edit(index):
    if request.method == 'POST':
        posts[index]['title'] = request.form['title']
        posts[index]['content'] = request.form['content']
        return redirect('/')
    return render_template('edit.html', post=posts[index], index=index)

@app.route('/delete/<int:index>')
def delete(index):
    posts.pop(index)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)