import random 
import sys # プログラムを途中で終了させる組み込み関数

score = 5
count = 11
win_count = 0

while True:
    number = random.randint(1, 10) 

    for i in range(1, count): #10回ループ
        age = int(input("数を入力してください(0を入力すると終了します): "))
        if age == 0:
            print(f'現在のスコア：{score}')
            sys.exit() # 0入力で終了させる
        elif age < number:
            print("あなたの推定値は小さいです")
        elif age > number:
            print("あなたの推定値は大きいです")
        else:
            break # ループから抜ける

    if age == number:
        print(f'当たり!{i}回で当てました!スコアを10点加点します。')
        score += 10
        count -= 1
        win_count += 1
    elif age != number:
        print(f'残念!正解は{number}でした。スコアを1点減点します。')
        score -= 1
        win_count = 0

    print(f'現在のスコア：{score}')

    if win_count == 10:
        print("パーフェクト達成！")
        score += 100
        print(f'現在のスコア：{score}')
        sys.exit()
