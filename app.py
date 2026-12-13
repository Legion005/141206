from flask import Flask, render_template, redirect

app = Flask(__name__)


@app.route("/")
def home():
    projects = [
        {
            "title": "Website Perusahaan",
            "category": "Web Development",
            "description": "Website modern dan responsif untuk menghadirkan profil bisnis secara profesional.",
            "accent": "blue",
        },
        {
            "title": "Dashboard Analitik",
            "category": "UI / UX",
            "description": "Dashboard interaktif untuk memvisualisasikan data dan memantau performa bisnis.",
            "accent": "orange",
        },
        {
            "title": "Aplikasi E-Commerce",
            "category": "Full Stack",
            "description": "Toko online lengkap dengan katalog produk, keranjang, dan sistem pemesanan.",
            "accent": "purple",
        },
    ]
    skills = ["Python", "Flask", "HTML", "CSS", "JavaScript", "UI / UX"]
    return render_template("index.html", projects=projects, skills=skills)


@app.route("/beranda")
def beranda():
    return redirect("/")


@app.route("/kado")
def gift():
    projects = [
        {
            "title": "Website Perusahaan",
            "category": "Web Development",
            "description": "Website modern dan responsif untuk menghadirkan profil bisnis secara profesional.",
            "accent": "blue",
        },
        {
            "title": "Dashboard Analitik",
            "category": "UI / UX",
            "description": "Dashboard interaktif untuk memvisualisasikan data dan memantau performa bisnis.",
            "accent": "orange",
        },
        {
            "title": "Aplikasi E-Commerce",
            "category": "Full Stack",
            "description": "Toko online lengkap dengan katalog produk, keranjang, dan sistem pemesanan.",
            "accent": "purple",
        },
    ]
    skills = ["Python", "Flask", "HTML", "CSS", "JavaScript", "UI / UX"]
    return render_template("gift.html", projects=projects, skills=skills)


if __name__ == "__main__":
    app.run(debug=True)
