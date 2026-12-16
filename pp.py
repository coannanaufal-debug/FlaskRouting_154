from flask import Flask, render_template, redirect, url_for, request

app = Flask(__name__)


@app.route('/')
def index():
    """Menampilkan halaman form login dari templates/html.html."""
    return render_template('html.html')


@app.route('/success/<name>')
def success(name):
    return 'welcome %s' % name


@app.route('/login', methods=['POST', 'GET'])
def login():
    if request.method == 'POST':
        # Data dikirim dari form HTML (templates/html.html)
        user = request.form['nm']
    else:
        # Data dikirim lewat query string: /login?nm=Nama
        user = request.args.get('nm')

    if not user:
        # GET /login tanpa parameter tidak di-redirect ke /success/None,
        # tetapi menampilkan kembali halaman form.
        return render_template('html.html', error='Nama tidak boleh kosong.')

    return redirect(url_for('success', name=user))


if __name__ == '__main__':
    app.run(debug=True)
