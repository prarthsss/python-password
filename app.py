from flask import Flask, render_template, request, jsonify
import secrets
import string

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json(silent=True) or {}

    try:
        length = int(data.get("length", 12))
    except (TypeError, ValueError):
        return jsonify({"error": "Enter a valid password length."}), 400

    if not 4 <= length <= 64:
        return jsonify({"error": "Password length must be between 4 and 64."}), 400

    use_letters = bool(data.get("letters", True))
    use_numbers = bool(data.get("numbers", True))
    use_symbols = bool(data.get("symbols", False))

    if not (use_letters or use_numbers or use_symbols):
        return jsonify({"error": "Select at least one character type."}), 400

    pools = []
    if use_letters:
        pools.append(string.ascii_letters)
    if use_numbers:
        pools.append(string.digits)
    if use_symbols:
        pools.append("!@#$%^&*()-_=+[]{};:,.?")

    # Include at least one character from each selected group.
    password_chars = [secrets.choice(pool) for pool in pools]
    all_chars = "".join(pools)
    password_chars.extend(
        secrets.choice(all_chars) for _ in range(length - len(password_chars))
    )
    secrets.SystemRandom().shuffle(password_chars)

    return jsonify({"password": "".join(password_chars)})


if __name__ == "__main__":
    app.run(debug=True)
