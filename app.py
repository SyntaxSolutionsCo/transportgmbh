from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'troja_transport_secret_key'

@app.route('/')
def home():
    return render_template('index.html', title='Startseite')

@app.route('/about')
def about():
    return render_template('about.html', title='Über Uns')

@app.route('/dienstleistungen')
def dienstleistungen():
    return render_template('dienstleistungen.html', title='Dienstleistungen')

@app.route('/galeire')
def galeire():
    return render_template('galeire.html', title='Galerie')

@app.route('/kontakt', methods=['GET', 'POST'])
def kontakt():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        flash(f'Vielen Dank, {name}! Ihre Anfrage wurde erfolgreich gesendet. Wir melden uns in Kürze.', 'success')
        return redirect(url_for('kontakt'))
    return render_template('kontakt.html', title='Kontakt')

if __name__ == '__main__':
    app.run(debug=True)