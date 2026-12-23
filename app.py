from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Pravljenje baze i tabele automatski
def init_db():
    conn = sqlite3.connect('baza.db')
    conn.execute('CREATE TABLE IF NOT EXISTS stavke (id INTEGER PRIMARY KEY AUTOINCREMENT, naziv TEXT)')
    conn.close()

init_db()

# READ - Prikaz svih stavki
@app.route('/')
def index():
    conn = sqlite3.connect('baza.db')
    stavke = conn.execute('SELECT * FROM stavke').fetchall()
    conn.close()
    return render_template('index.html', stavke=stavke)

# CREATE - Dodavanje nove stavke
@app.route('/dodaj', methods=['POST'])
def dodaj():
    naziv = request.form['naziv']
    conn = sqlite3.connect('baza.db')
    conn.execute('INSERT INTO stavke (naziv) VALUES (?)', (naziv,))
    conn.commit()
    conn.close()
    return redirect('/')

# UPDATE - Izmena stavke
@app.route('/izmeni/<int:id>', methods=['POST'])
def izmeni(id):
    novi_naziv = request.form['naziv']
    conn = sqlite3.connect('baza.db')
    conn.execute('UPDATE stavke SET naziv = ? WHERE id = ?', (novi_naziv, id))
    conn.commit()
    conn.close()
    return redirect('/')

# DELETE - Brisanje stavke
@app.route('/obrisi/<int:id>')
def obrisi(id):
    conn = sqlite3.connect('baza.db')
    conn.execute('DELETE FROM stavke WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
