from flask import Flask, render_template, url_for
app= Flask(__name__)

@app.route("/")
def home():
    return render_template("homepage.html")

@app.route("/eventi")
def eventi():
    scelta_eventi= ["evento1","evento2","evento3"]
    return render_template("eventi.html", eventi = scelta_eventi)

@app.route("/musei")
def musei():
    scelta_musei= ["museo1","museo2","museo3"]
    return render_template("musei.html", musei = scelta_musei)

@app.route("/ristoranti")
def ristoranti():
    scelta_ristoranti= ["ristorante1","ristorante2","ristorante3"]
    return render_template("ristoranti.html", ristoranti = scelta_ristoranti)

@app.route("/alberghi")
def alberghi():
    scelta_alberghi= ["albergo1","albergo2","albergo3"]
    return render_template("alberghi.html", alberghi = scelta_alberghi)

@app.route("/citta")
def selezione_citta():
    scelta_citta= ["roma","milano","napoli"]
    return render_template("selezione_citta.html", citta = scelta_citta)

@app.route("/paesi")
@app.route("/paesi/<paese_scelto>")
def selezione_paesi(paese_scelto=None):
    lista_paesi=["italia","spagna","francia"]
    return render_template("selezione_paesi.html",paesi=lista_paesi,  paese_scelto=paese_scelto)

if __name__ == "__main__":
    app.run(debug=True)