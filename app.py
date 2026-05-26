from flask import Flask, render_template

app = Flask(__name__)

PSI_DATA = [
    {"ime": "Bobi", "pol": "Mužjak", "starost": "2 godine", "slika": "https://images.unsplash.com/photo-1537151608828-ea2b11777ee8"},
    {"ime": "Luna", "pol": "Ženka", "starost": "1 godina", "slika": "https://images.unsplash.com/photo-1583511655857-d19b40a7a54e"},
    {"ime": "Maza", "pol": "Ženka", "starost": "4 godine", "slika": "https://images.unsplash.com/photo-1517849845537-4d257902454a"},
    {"ime": "Džeki", "pol": "Mužjak", "starost": "6 meseci", "slika": "https://images.unsplash.com/photo-1548199973-03cce0bbc87b"},
    {"ime": "Rex", "pol": "Mužjak", "starost": "5 godina", "slika": "https://images.unsplash.com/photo-1552053831-71594a27632d"}
]

@app.route('/')
def home(): return render_template('index.html')

@app.route('/about')
def about(): return render_template('about.html')

@app.route('/udomi')
def udomi(): return render_template('udomi.html')

@app.route('/galerija')
def galerija(): return render_template('galerija.html', psi=PSI_DATA)

if __name__ == '__main__':
    app.run(debug=True)