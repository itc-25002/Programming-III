import random

win = 0
lose = 0
draw = 0

end = False

while True:
    print("勝ち:", win)
    print("負け:", lose)
    print("あいこ:", draw)

    while True:
        you = input("パー,チョキ,グーのどれかを入力してください。qを入力すると終了します: ")
        if you == "q":
            end = True
            break
        elif you == "パー" or you == "チョキ" or you == "グー":
            break
        else:
            print("パー,チョキ,グー,qのどれかを入力してください。: ")

    if end:
        break
    print(f'あなたの手：{you}')
    com = random.choice(("パー", "チョキ", "グー"))
    print(f'私の手：{com}')

    if you == com:
        print("あいこです！")
        draw += 1
    elif (you == "パー" and com == "チョキ") or (you == "グー" and com == "パー") or (you == "チョキ" and com == "グー"):
        print("残念、あなたの負けです。")
        lose += 1
    else:
        print("おめでとう！あなたの勝ちです。")
        win += 1
