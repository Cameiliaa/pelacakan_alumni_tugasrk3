from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('alumni.db')
    conn.row_factory = sqlite3.Row
    return conn


@app.route('/')
def index():
    conn = get_db_connection()
    alumni = conn.execute('SELECT * FROM alumni').fetchall()
    conn.close()

    return render_template('index.html', alumni_list=alumni)


@app.route('/tambah', methods=('GET','POST'))
def tambah():

    if request.method == 'POST':

        nama = request.form['nama']
        prodi = request.form['prodi']
        tahun = request.form['tahun']

        conn = get_db_connection()
        conn.execute(
            'INSERT INTO alumni (nama,prodi,tahun,status) VALUES (?,?,?,?)',
            (nama,prodi,tahun,'Belum Dilacak')
        )
        conn.commit()
        conn.close()

        return redirect('/')

    return render_template('tambah_alumni.html')


@app.route('/lacak/<int:id>')
def lacak(id):

    conn = get_db_connection()

    conn.execute(
        "UPDATE alumni SET status='Sudah Dilacak' WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/')


@app.route('/verifikasi/<int:id>')
def verifikasi(id):

    conn = get_db_connection()

    conn.execute(
        "UPDATE alumni SET status='Terverifikasi' WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)