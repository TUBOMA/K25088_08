import random
from datetime import date, datetime

from flask import Flask, render_template, request

app = Flask(__name__)

FORTUNE_RANKS = [5, 1, 3, 2, 4]
FORTUNE_MESSAGES = {
    1: "今日はひと休み。予定に少し余裕を作りましょう。",
    2: "出かける前に持ち物を確認すると安心です。",
    3: "いつものペースで、一つずつ進めましょう。",
    4: "気になっていたことに取り組むと、良い発見がありそうです。",
    5: "新しいことに挑戦するのにぴったりの日です。",
}


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/janken")
def janken():
    return render_template("janken_form.html")


@app.route("/janken/play", methods=["POST"])
def janken_play():
    name = request.form.get("name") or "名無しさん"
    hand = request.form.get("hand")

    if request.form.get("is_settai") == "on":
        losing_hands = {
            "rock": "scissor",
            "scissor": "paper",
            "paper": "rock",
        }

        if hand not in losing_hands:
            hand = "rock"

        cpu = losing_hands[hand]
    else:
        cpu = random.choice(["rock", "scissor", "paper"])

    is_win = False

    if hand == cpu:
        result_message = "あいこ"
    elif hand == "rock":
        if cpu == "scissor":
            result_message = f"{name}の勝ち"
            is_win = True
        else:
            result_message = f"{name}の負け"
    elif hand == "scissor":
        if cpu == "paper":
            result_message = f"{name}の勝ち"
            is_win = True
        else:
            result_message = f"{name}の負け"
    elif hand == "paper":
        if cpu == "rock":
            result_message = f"{name}の勝ち"
            is_win = True
        else:
            result_message = f"{name}の負け"
    else:
        result_message = "後出しはダメです。"

    return render_template(
        "janken_play.html",
        result_message=result_message,
        is_win=is_win,
        name=name,
        hand=hand,
        cpu=cpu,
    )


@app.route("/uranai")
def uranai():
    return render_template("uranai_form.html")


@app.route("/uranai/play", methods=["POST"])
def uranai_play():
    name = request.form.get("name", "").strip()
    birthday_text = request.form.get("birthday", "")

    try:
        birthday = datetime.strptime(birthday_text, "%Y-%m-%d").date()
    except ValueError:
        birthday = None

    if not name or birthday is None:
        return render_template(
            "uranai_play.html",
            rank=1,
            message="入力不備で占えませんでした",
        )

    today_number = int(date.today().strftime("%Y%m%d"))
    birthday_number = int(birthday.strftime("%Y%m%d"))
    difference = abs(today_number - birthday_number)
    index = (difference * len(name)) % 5
    rank = FORTUNE_RANKS[index]

    return render_template(
        "uranai_play.html",
        rank=rank,
        message=FORTUNE_MESSAGES[rank],
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8888, debug=True)