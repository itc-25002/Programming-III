import random # 乱数生成のためにrandomモジュールをimport

number = random.randint(1, 20) # 引数で与えられた任意の範囲で整数の乱数を生成

for i in range(1,7): #6回ループ
    age = int(input("数を入力してください: "))
    if age < number:
        print("あなたの推定値は小さいです")
    elif age > number:
        print("あなたの推定値は大きいです")
    else:
        break # ループから抜ける

if age == number:
    print(f'当たり!{i}回で当てました!')
elif age != number:
    print(f'残念!正解は{number}でした。')
