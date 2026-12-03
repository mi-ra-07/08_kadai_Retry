from flask import Flask, request, render_template
import random # ランダムデータ作成のためのライブラリ
from datetime import datetime

app = Flask(__name__)

# 1. プロジェクトのトップ（じゃんけんアプリや、課題のアプリへのリンクを配置するだけ）
@app.route('/')
def index():
    return render_template('index.html')


# 2. じゃんけんアプリの入力フォーム
@app.route('/janken')
def janken():
    # じゃんけんの入力画面のテンプレートを呼び出し
    return render_template('janken_form.html')


# 3. じゃんけんデータ送信先とじゃんけん結果表示画面
@app.route('/janken/play', methods=["POST"])
def janken_play():

    
    # <input type="text" id="your_name" name="name">
    name = request.form.get("name")
    if not name:
        name = "名無しさん"
    
    # <input type="radio" id="hand_rock" value="rock" name="hand">
    # <input type="radio" id="hand_scissor" value="scissor" name="hand">
    # <input type="radio" id="hand_paper" value="paper" name="hand">
    hand = request.form.get("hand", None)

    # リストの中からランダムに選ぶ
    cpu = random.choice(["rock", "scissor", "paper"])

    is_settai = bool(request.form.get('is_settai'))

    is_win = False

    if is_settai:
        if hand  is None:
            hand = "rock"

        # CPUが必ず負けるように
        if hand == "rock":
            cpu = "scissor"
        elif hand == "scissor":
            cpu = "paper"
        elif hand == "paper":
            cpu = "rock"
        elif hand == "paper":
            cpu = "rock"
    else:
        pass
    
    # じゃんけん処理
    if hand == cpu:
        result_message = "あいこ"
    else:
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        else:
            result_message = "後出しはダメです。"

    # 渡したいデータを先に定義しておいてもいいし、テンプレートを先に作っておいても良い
    return render_template('janken_play.html',
                           result_message=result_message,
                           name=name,
                           hand=hand,
                           cpu=cpu,
                           is_win=is_win)

@app.route('/uranai')
def uranai():
    # 占いの入力画面のテンプレートを呼び出し
    return render_template('uranai_form.html')

@app.route('/uranai/play', methods=["POST"])
def uranai_play():

    uranai_result = 0;
    today_int = int(datetime.now().strftime("%Y%m%d"))

    result_table = [5, 1, 3, 2, 4]

    #<input type="date" id="birthday" name="birthday">
    try:
        birth_str = request.form.get("birthday",None)
        birth_date = datetime.strptime(birth_str, "%Y-%m-%d")
        birth_int = int(birth_date.strftime("%Y%m%d"))
    except (ValueError, TypeError):
        uranai_result = 1

    #<input type="text" id="your_name" name="name">
    name = request.form.get("name", " ").strip()
    if not name:
        uranai_result = 1

    if uranai_result == 1:
        result_message = "入力不備で占えませんでした"
        luck = ""
    else:
        absol = abs(today_int - birth_int)
        result_num = (absol * len(name)) % 5
        uranai_result = result_table[result_num]
        result_message, luck = get_message(uranai_result)

    return render_template('uranai_play.html',
                           result_message=result_message,
                           birth_str=birth_str,
                           name=name,
                           uranai_result=uranai_result,
                           luck=luck)

def get_message(score):
    if score == 1:
        luck = "凶"
        message = "嫌なことが起きるかも..." 
        return luck,message
    elif score == 2:
        luck = "末吉"
        message = "疲れる1日になるかも..."
        return luck,message
    elif score == 3:
        luck = "小吉"
        message = "平和な日になりそう"
        return luck,message
    elif score == 4:
        luck = "中吉"
        message = "何かいいことがありそう!"
        return luck,message
    elif score == 5:
        luck = "大吉"
        message = "今日は何をしてもうまくいきそう！"
        return luck,message
    else:
        return "占えませんでした"
                           

if __name__ == '__main__':
    # portは適宜書き換えてください
    app.run(host="0.0.0.0", port=8888, debug=True)