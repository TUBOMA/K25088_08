import random

from flask import Flask, render_template, request

app = Flask(__name__)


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
        # プレイヤーの手に対してCPUが負ける手
        losing_hands = {
            "rock": "scissor",
            "scissor": "paper",
            "paper": "rock",
        }

        # 接待モードで手が未選択の場合はグーとして扱う
        if hand not in losing_hands:
            hand = "rock"

        cpu = losing_hands[hand]
    else:
        cpu = random.choice(["rock", "scissor", "paper"])

    # プレイヤーが勝った場合だけ True にする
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
    return render_template(
        "uranai_form.html",
        submitted=True,
        name=request.form.get("name", ""),
        birthday=request.form.get("birthday", ""),
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8888, debug=True)