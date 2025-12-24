from flask import Flask, render_template, request, redirect, url_for, flash
from program import Kitap, Kutuphane

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Flash mesajları için gerekli
kutuphane = Kutuphane()

@app.route('/')
def index():
    return render_template('index.html', kitaplar=kutuphane.kitaplar)

@app.route('/ekle', methods=['POST'])
def ekle():
    isim = request.form.get('isim')
    yazar = request.form.get('yazar')
    yil = request.form.get('yil')
    kitap = Kitap(isim, yazar, yil)
    kutuphane.kitap_ekle(kitap)
    return redirect(url_for('index'))

@app.route('/sil', methods=['POST'])
def sil():
    isim = request.form.get('isim')
    if kutuphane.kitap_sil(isim):
        flash(f"'{isim}' kitabı başarıyla silindi.", 'success')
    else:
        flash(f"'{isim}' adında bir kitap bulunamadı.", 'error')
    return redirect(url_for('index'))

@app.route('/ara_isim', methods=['POST'])
def ara_isim():
    isim = request.form.get('isim')
    sonuclar = kutuphane.isme_gore_ara(isim)
    return render_template('index.html', kitaplar=kutuphane.kitaplar, arama_sonuclari=sonuclar)

@app.route('/ara_yazar', methods=['POST'])
def ara_yazar():
    yazar = request.form.get('yazar')
    sonuclar = kutuphane.yazara_gore_ara(yazar)
    return render_template('index.html', kitaplar=kutuphane.kitaplar, arama_sonuclari=sonuclar)

if __name__ == '__main__':
    app.run(debug=True)
