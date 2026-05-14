from flask import Flask, render_template, request

app = Flask(__name__)

def check_phishing(url):
    score = 0git 

    # Rule 1: HTTPS check
    if not url.startswith("https"):
        score += 1

    # Rule 2: URL length
    if len(url) > 25:
        score += 1

    # Rule 3: Special symbol (@)
    if "@" in url:
        score += 1

    # Rule 4: IP address detection
    import re
    if re.search(r"\d+\.\d+\.\d+\.\d+", url):
        score += 1

    # Rule 5: Suspicious keywords
    keywords = ["login", "verify", "bank", "secure"]
    for word in keywords:
        if word in url.lower():
            score += 1

    # Final classification
    if score >= 3:
        return "Phishing Website", "danger"
    elif score == 2:
        return "Suspicious Website", "warning"
    else:
        return "Safe Website", "safe"


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    color = None

    if request.method == "POST":
        url = request.form["url"]
        result, color = check_phishing(url)

    return render_template("index.html", result=result, color=color)


if __name__ == "__main__":
    app.run(debug=False)